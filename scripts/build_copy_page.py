#!/usr/bin/env python3
"""Wrap a checked, single-section article in an offline rich-text copy page."""

import argparse
from html import escape
from pathlib import Path
import re

from validate_gzh_html import inspect_fragment


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("article", type=Path, help="校验后的公众号正文 HTML 片段")
    parser.add_argument("output", type=Path, help="复制页 HTML 路径")
    parser.add_argument("--title", default="公众号正文", help="复制页显示名称")
    args = parser.parse_args()
    if args.article.resolve() == args.output.resolve():
        parser.error("正文与复制页需要分别保存。")

    template = Path(__file__).resolve().parents[1] / "templates" / "wechat-copy.template.html"
    try:
        source = args.article.read_text(encoding="utf-8-sig")
        shell = template.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.error(str(error))

    errors = inspect_fragment(source).errors
    if errors:
        parser.error("正文验收失败：\n" + "\n".join(errors))
    article = re.sub(r"<!--.*?-->", "", source, flags=re.S).strip()
    values = {"TITLE": escape(args.title), "ARTICLE": article}
    page = re.sub(r"@@(TITLE|ARTICLE)@@", lambda match: values[match[1]], shell)
    try:
        args.output.write_text(page, encoding="utf-8")
    except OSError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
