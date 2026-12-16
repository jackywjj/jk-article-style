#!/usr/bin/env python3
"""Check rendered text, contrast, spacing, alignment, and marked visual groups."""

import argparse
from pathlib import Path
import re

from validate_gzh_html import inspect_fragment


INSPECTOR = Path(__file__).resolve().parents[1] / 'references/layout-inspect.js'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('article', type=Path, help='公众号正文纯片段')
    parser.add_argument('--width', action='append', type=int, help='浏览器视口宽度，可多次指定。默认 390 和 375。')
    parser.add_argument('--paragraph-selector', default='p[data-jk-role="body-paragraph"]', help='仅匹配普通正文段落的 CSS 选择器')
    parser.add_argument('--paragraph-gap', type=float, help='普通正文段距参考值，单位 px')
    parser.add_argument('--grayscale-dir', type=Path, help='按视口宽度保存整篇灰度 PNG，供人工审阅。')
    parser.add_argument('--chrome', help='已有 Chrome / Chromium 的可执行文件路径')
    args = parser.parse_args()
    widths = args.width or [390, 375]
    if any(width <= 0 for width in widths):
        parser.error('视口宽度必须大于零。')
    try:
        html = args.article.read_text(encoding='utf-8-sig')
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    if errors := inspect_fragment(html).errors:
        for error in errors:
            print(f'ERROR {error}')
        return 1

    try:
        from playwright.sync_api import Error, sync_playwright
    except ImportError:
        print('未运行渲染检查。当前 Python 缺少 Playwright，请改在浏览器手动核对并记录。')
        return 2

    failures = 0
    try:
        if args.grayscale_dir:
            args.grayscale_dir.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=args.chrome)
            with browser.new_context(viewport={'width': widths[0], 'height': 844}) as context:
                context.route(re.compile(r'^https?://'), lambda route: route.abort())
                page = context.new_page()
                page.goto(args.article.resolve().as_uri(), wait_until='load')
                page.add_style_tag(content='html,body {margin:0;}')
                page.add_script_tag(path=INSPECTOR)
                page.evaluate('document.fonts.ready')
                for width in widths:
                    page.set_viewport_size({'width': width, 'height': 844})
                    report = page.evaluate('''options => {
                      const root = document.querySelector('body > section');
                      const result = articleLayout.inspect(root, options);
                      if (document.documentElement.scrollWidth > window.innerWidth + 1) {
                        result.findings.push({level:'ERROR', code:'overflow', message:'正文超出视口宽度。', text:''});
                      }
                      return result;
                    }''', {'paragraphSelector': args.paragraph_selector, 'paragraphGap': args.paragraph_gap})
                    for finding in report['findings']:
                        print(f"{width}px {finding['level']} [{finding['code']}] {finding['message']} {finding['text']}")
                    errors = sum(finding['level'] == 'ERROR' for finding in report['findings'])
                    failures += errors
                    contrast = report['lowestContrast']
                    suffix = f'，最低已测文字对比 {contrast:.2f}∶1' if contrast is not None else ''
                    print(f"{width}px 已检查 {len(report['titles'])} 个标题、{len(report['gaps'])} 处普通正文段距"
                          f"{suffix}，ERROR {errors}，WARNING {len(report['findings']) - errors}。")
                    if args.grayscale_dir:
                        output = args.grayscale_dir / f'{args.article.stem}-{width}px-gray.png'
                        grayscale = page.add_style_tag(content='html {filter:grayscale(1);}')
                        page.screenshot(path=str(output), full_page=True)
                        grayscale.evaluate('node => node.remove()')
                        print(f'灰度审阅图已保存到 {output}')
            browser.close()
    except (Error, OSError) as error:
        print(f'未完成渲染检查：{str(error).splitlines()[0]}')
        return 2
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
