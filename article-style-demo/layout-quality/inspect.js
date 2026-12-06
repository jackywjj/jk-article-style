/* Shared browser measurements for the comparison page and rendered layout check. */
(() => {
  const textBlock = 'p,h1,h2,h3,th,td,section';
  const number = value => Number.parseFloat(value);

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
          let line = lines.find(item => Math.abs(item.top - rect.top) <= 1);
          if (!line) lines.push(line = {top: rect.top, text: ''});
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
    for (let node = element; node; node = node.parentElement) {
      const style = getComputedStyle(node);
      if (style.backgroundImage !== 'none') {
        return {gradient: /gradient\(/i.test(style.backgroundImage)};
      }
      if (number(style.opacity) < 1) return {};
      const color = rgb(style.backgroundColor);
      if (!color) return {};
      if (color[3]) layers.push(color);
      if (color[3] >= 1) break;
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
        if (!foreground) continue;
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

    const paragraphs = new Set(root.querySelectorAll(paragraphSelector));
    const gaps = [];
    for (const paragraph of paragraphs) {
      const next = paragraph.nextElementSibling;
      if (!paragraphs.has(next)) continue;
      const gap = next.getBoundingClientRect().top - paragraph.getBoundingClientRect().bottom;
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
