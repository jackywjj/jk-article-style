#!/usr/bin/env python3
"""Wrap a checked, single-section article in an offline rich-text copy page."""

import argparse
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re


class ArticleRoot(HTMLParser):
    """Check the fragment boundary without normalizing inline markup."""

    def __init__(self):
        super().__init__()
        self.section_depth = 0
        self.has_root = False

    def handle_starttag(self, tag, attrs):
        if self.section_depth == 0:
            if tag != "section" or self.has_root:
                raise ValueError("正文需要一个独立的根 section。")
            self.has_root = True
        if tag == "section":
            self.section_depth += 1

    def handle_endtag(self, tag):
        if self.section_depth == 0:
            raise ValueError("正文根 section 之外存在结束标签。")
        if tag == "section":
            self.section_depth -= 1

    def handle_startendtag(self, tag, attrs):
        if self.section_depth == 0 or tag == "section":
            raise ValueError("正文需要一个完整的根 section。")

    def handle_decl(self, decl):
        raise ValueError("请提供正文片段。")

    def handle_data(self, data):
        if self.section_depth == 0 and data.strip():
            raise ValueError("正文根 section 之外存在文字。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("article", type=Path, help="校验后的公众号正文 HTML 片段")
    parser.add_argument("output", type=Path, help="复制页 HTML 路径")
    parser.add_argument("--title", default="公众号正文", help="复制页显示名称")
    args = parser.parse_args()
    if args.article.resolve() == args.output.resolve():
        parser.error("正文与复制页需要分别保存。")

    article = args.article.read_text(encoding="utf-8-sig")
    article = re.sub(r"<!--.*?-->", "", article, flags=re.S).strip()
    root = ArticleRoot()
    try:
        root.feed(article)
        root.close()
        if not root.has_root or root.section_depth:
            raise ValueError("正文需要一个完整的根 section。")
    except ValueError as error:
        parser.error(str(error))

    template = Path(__file__).resolve().parents[1] / "assets" / "wechat-copy.template.html"
    values = {"TITLE": escape(args.title), "ARTICLE": article}
    page = re.sub(r"@@(TITLE|ARTICLE)@@", lambda match: values[match[1]], template.read_text(encoding="utf-8"))
    args.output.write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
