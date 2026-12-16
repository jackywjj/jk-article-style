/* Shared browser measurements for the comparison page and rendered layout check. */
(() => {
  const textBlock = 'p,h1,h2,h3,th,td,section';
  const number = value => Number.parseFloat(value);
  const spacingScale = [4, 8, 12, 16, 20, 24, 32, 40, 48];
  const metric = /\d+(?:[,，]\d{3})*(?:\.\d+)?\s*(?:[%％‰℃]|[kMGTP]?B(?:\/s)?\b|[kMG]?Hz\b|(?:ms|kg|km|cm|mm|px|kWh|m|s)\b|(?:万|亿)?元|个百分点|小时|分钟|毫秒|秒|天|人次|人|次|件|份|本|吨|千克|公里|千米|平方米)/gu;

  function textRuns(root) {
    const blocks = new Map();
    const walker = root.ownerDocument.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    while (walker.nextNode()) {
      const node = walker.currentNode;
      if (!node.data.trim()) continue;
      const block = node.parentElement.closest(textBlock) || root;
      if (!blocks.has(block)) blocks.set(block, []);
      blocks.get(block).push(node);
    }
    return blocks;
  }

  function lineRects(node, range, height) {
    range.selectNodeContents(node);
    return [...range.getClientRects()].filter(rect => rect.width > 0 && rect.height > 0)
      .map(rect => rect.bottom - (rect.height - height) / 2);
  }

  function titleLines(title) {
    const lines = [];
    const range = title.ownerDocument.createRange();
    for (const nodes of textRuns(title).values()) {
      for (const node of nodes) {
        let start = 0;
        for (const character of node.data) {
          range.setStart(node, start);
          start += character.length;
          range.setEnd(node, start);
          const rect = range.getClientRects()[0];
          if (!rect || !rect.width || !rect.height) continue;
          // A smaller chapter number can share a baseline with a larger title.
          let line = lines.find(item => {
            const overlap = Math.min(item.bottom, rect.bottom) - Math.max(item.top, rect.top);
            return overlap >= Math.min(item.bottom - item.top, rect.height) / 2;
          });
          if (!line) lines.push(line = {top: rect.top, bottom: rect.bottom, text: ''});
          line.text += character;
        }
      }
    }
    return lines.sort((a, b) => a.top - b.top).map(line => line.text.trim()).filter(Boolean);
  }

  function rgb(value) {
    const match = value.match(/^rgba?\(\s*(\d+(?:\.\d+)?)[, ]+\s*(\d+(?:\.\d+)?)[, ]+\s*(\d+(?:\.\d+)?)(?:[, /]+(\d*\.?\d+))?\s*\)$/);
    return match ? [Number(match[1]), Number(match[2]), Number(match[3]), Number(match[4] ?? 1)] : null;
  }

  function blend(front, back) {
    return front.slice(0, 3).map((value, index) => value * front[3] + back[index] * (1 - front[3]));
  }

  function surface(element) {
    const layers = [];
    let opaque = false;
    for (let node = element; node; node = node.parentElement) {
      const style = getComputedStyle(node);
      // Group opacity and filters can change even an opaque child's contrast.
      if (number(style.opacity) < 1 || style.filter !== 'none' || style.mixBlendMode !== 'normal') return {};
      if (opaque) continue;
      if (style.backgroundImage !== 'none') {
        return {gradient: /gradient\(/i.test(style.backgroundImage)};
      }
      const color = rgb(style.backgroundColor);
      if (!color) return {};
      if (color[3]) layers.push(color);
      opaque = color[3] >= 1;
    }
    return {color: layers.reduceRight((background, foreground) => blend(foreground, background), [255, 255, 255])};
  }

  function contrast(first, second) {
    function luminance(color) {
      return color.reduce((sum, channel, index) => {
        const value = channel / 255;
        const linear = value <= .04045 ? value / 12.92 : ((value + .055) / 1.055) ** 2.4;
        return sum + linear * [.2126, .7152, .0722][index];
      }, 0);
    }
    const [low, high] = [luminance(first), luminance(second)].sort((a, b) => a - b);
    return (high + .05) / (low + .05);
  }

  function visibleBox(element) {
    const box = element.getBoundingClientRect();
    return box.width && box.height && getComputedStyle(element).visibility === 'visible';
  }

  function contentLeft(element) {
    const image = element.matches('img') ? element : element.querySelector('img');
    if (image && !element.textContent.trim()) return image.getBoundingClientRect().left;
    const range = element.ownerDocument.createRange();
    range.selectNodeContents(element);
    return [...range.getClientRects()].find(rect => rect.width && rect.height)?.left;
  }

  function checkAlignment(first, next, add) {
    const offset = contentLeft(next) - contentLeft(first);
    if (Math.abs(offset) > 1) {
      add('WARNING', 'alignment', `与同组首项的左边线相差 ${Math.abs(offset).toFixed(1)}px，核对对齐方式。`, next);
    }
  }

  function checkVisualGroups(root, add) {
    const groups = new Map();
    for (const node of root.querySelectorAll('[data-jk-align]')) {
      const group = node.dataset.jkAlign.trim();
      if (!group || !visibleBox(node)) continue;
      if (groups.has(group)) checkAlignment(groups.get(group), node, add);
      else groups.set(group, node);
    }

    const anchors = [...root.querySelectorAll('[data-jk-role="anchor"]')].filter(visibleBox);
    const viewport = root.ownerDocument.defaultView.innerHeight;
    for (let index = 1; index < anchors.length; index++) {
      const top = anchors[index].getBoundingClientRect().top;
      const previous = anchors[index - 1].getBoundingClientRect().top;
      if (Math.abs(top - previous) < viewport) {
        add('WARNING', 'anchor-density', `相邻强锚点可在同一屏出现（视口高 ${viewport}px），核对视觉优先级。`, anchors[index]);
      }
    }
    const heavy = '[data-jk-role="heavy-card"]';
    for (const card of root.querySelectorAll(heavy)) {
      const next = card.nextElementSibling;
      if (next?.matches(heavy) && visibleBox(card) && visibleBox(next)) {
        add('WARNING', 'heavy-cards', '连续重色容器，核对是否需要减轻其中一处或留出过渡。', next);
      }
    }
  }

  // Measure matching text runs only. Spans may split a value and its unit.
  function splitMetric(nodes, range) {
    const text = nodes.map(node => node.data).join('');
    for (const match of text.matchAll(metric)) {
      let offset = 0;
      let top = -Infinity;
      let bottom = Infinity;
      for (const node of nodes) {
        const start = Math.max(0, match.index - offset);
        const end = Math.min(node.length, match.index + match[0].length - offset);
        offset += node.length;
        if (end <= 0) break;
        if (start >= end) continue;
        range.setStart(node, start);
        range.setEnd(node, end);
        for (const rect of range.getClientRects()) {
          if (!rect.width || !rect.height) continue;
          top = Math.max(top, rect.top);
          bottom = Math.min(bottom, rect.bottom);
          if (top >= bottom) return match[0];
        }
      }
    }
  }

  function inspect(root, {paragraphSelector = '[data-jk-role="body-paragraph"]', paragraphGap = null} = {}) {
    const findings = [];
    const sample = node => (node.nodeType === Node.TEXT_NODE ? node.data : node.textContent).trim().slice(0, 34);
    const add = (level, code, message, node) => findings.push({level, code, message, text: sample(node)});
    const range = root.ownerDocument.createRange();
    let lowestContrast = Infinity;
    for (const [block, nodes] of textRuns(root)) {
      const visible = nodes.map(node => {
        const style = getComputedStyle(node.parentElement);
        const size = number(style.fontSize);
        const rects = lineRects(node, range, size);
        return {node, style, size, rects};
      }).filter(run => run.rects.length && run.style.visibility === 'visible');
      const anchors = visible.flatMap(run => run.rects);
      const fontSize = number(getComputedStyle(block).fontSize);
      const explicitBreak = [...block.querySelectorAll('br')].some(br => br.closest(textBlock) === block &&
        visible.some(run => br.compareDocumentPosition(run.node) & Node.DOCUMENT_POSITION_PRECEDING) &&
        visible.some(run => br.compareDocumentPosition(run.node) & Node.DOCUMENT_POSITION_FOLLOWING));
      const multiLine = explicitBreak || visible.some(run => run.rects.length > 1) ||
        anchors.length > 1 && Math.max(...anchors) - Math.min(...anchors) > Math.max(1, fontSize * .35);
      if (multiLine && (number(getComputedStyle(block).lineHeight) < fontSize ||
          visible.some(run => number(run.style.lineHeight) < run.size))) {
        add('ERROR', 'line-height', '多行文字的计算行高小于字号。', block);
      }
      if (visible.some(run => run.node.parentElement.closest('td,th,[data-jk-role="metric"]'))) {
        const value = splitMetric(visible.map(run => run.node), range);
        if (value) add('WARNING', 'metric-wrap', `数值与单位「${value}」跨行，请核对。`, block);
      }

      const checked = new Set();
      for (const {node, style, size} of visible) {
        const background = surface(node.parentElement);
        if (!background.color) {
          const code = background.gradient ? 'text-gradient' : 'unmeasured-surface';
          if (!checked.has(code)) {
            add('WARNING', code, background.gradient ? '文字背景有渐变，需查看深色模式纯色降级。' : '背景含图像或透明效果，需人工核对对比度。', node);
            checked.add(code);
          }
          continue;
        }
        const foreground = rgb(style.color);
        if (!foreground) {
          if (!checked.has('foreground')) add('WARNING', 'unmeasured-color', '文字颜色需人工核对对比度。', node);
          checked.add('foreground');
          continue;
        }
        const ratio = contrast(blend(foreground, background.color), background.color);
        lowestContrast = Math.min(lowestContrast, ratio);
        const minimum = size >= 24 || size >= 18.667 && number(style.fontWeight) >= 700 ? 3 : 4.5;
        if (ratio < minimum) {
          const message = `实际前景和底色 ${ratio.toFixed(2)}∶1，低于 ${minimum}∶1。`;
          if (!checked.has(message)) add('ERROR', 'contrast', message, node);
          checked.add(message);
        }
      }
    }

    const titles = [...root.querySelectorAll('h1,h2,h3,[data-jk-role="title"]')].map(node => {
      const lines = titleLines(node);
      const tailLength = (lines.at(-1) || '').match(/[\p{Letter}\p{Number}]/gu)?.length || 0;
      if (lines.length > 1 && tailLength <= 2) {
        add('WARNING', 'title-tail', '标题末行只有一至两个文字或数字，核对是否需要调整断点。', node);
      }
      return lines;
    });

    checkVisualGroups(root, add);
    const paragraphs = new Set([...root.querySelectorAll(paragraphSelector)].filter(visibleBox));
    const gaps = [];
    for (const paragraph of paragraphs) {
      const next = paragraph.nextElementSibling;
      if (!paragraphs.has(next)) continue;
      if (!paragraph.dataset.jkAlign || !next.dataset.jkAlign) checkAlignment(paragraph, next, add);
      const gap = next.getBoundingClientRect().top - paragraph.getBoundingClientRect().bottom;
      if (paragraphGap == null && !spacingScale.some(size => Math.abs(size - gap) <= 1)) {
        add('WARNING', 'spacing-scale', `正文段距 ${gap.toFixed(1)}px 偏离推荐间距，核对主题原配。`, paragraph);
      }
      gaps.push({paragraph, gap});
    }
    const baseline = paragraphGap ?? gaps[0]?.gap;
    for (const {paragraph, gap} of gaps) {
      if (Math.abs(gap - baseline) > 1) {
        add('WARNING', 'paragraph-gap', `连续正文段距 ${gap.toFixed(1)}px，与 ${baseline.toFixed(1)}px 基准不一致。`, paragraph);
      }
    }
    return {findings, titles, gaps: gaps.map(({gap}) => gap),
      lowestContrast: Number.isFinite(lowestContrast) ? lowestContrast : null};
  }

  window.articleLayout = {inspect};
})();
