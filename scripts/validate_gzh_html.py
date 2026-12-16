#!/usr/bin/env python3
"""Validate inline HTML before delivery."""

import argparse
import json
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
import re
import sys


TAGS = frozenset("section p span h1 h2 h3 em strong br img table thead tbody tr th td".split())
VOID_TAGS = {"br", "img"}
TEXT_BLOCKS = {"section", "p", "h1", "h2", "h3", "td", "th", "br"}
CSS_COMMENT = re.compile(r"/\*.*?\*/", re.S)
UNSUPPORTED_CSS = re.compile(r"@|\b(?:var|url)\s*\(", re.I)
IMPORTANT = re.compile(r"!\s*important\s*$", re.I)
CJK = r"[\u3400-\u4dbf\u4e00-\u9fff]"
HALF_WIDTH = r"[,.;:!?()\[\]\"']"
CHINESE_PUNCTUATION = re.compile(rf"(?<={CJK}){HALF_WIDTH}|{HALF_WIDTH}(?={CJK})")
LITERAL_TEXT = re.compile(r"(?:https?://|mailto:)[^\s<>\u3000-\u303f\u3400-\u9fff\uff00-\uffef]+", re.I)
PLACEHOLDER = re.compile(r"\{\{[^{}\n]+\}\}")
ZERO_INDENT = re.compile(r"[+-]?(?:0+(?:\.0+)?|\.0+)(?:[a-z]+|%)?", re.I)
LEADING_VISIBLE_SPACE = re.compile(r"^[ \t\r\n\f]*[\u00a0\u2000-\u200a\u202f\u205f\u3000]")
MONOSPACE = re.compile(r"(?:^|,)\s*monospace\s*$", re.I)
SOLID_HEX = re.compile(r"#[0-9a-f]{3}(?:[0-9a-f]{3})?", re.I)


def contrast(first, second):
    """sRGB contrast for two opaque hex colors."""
    def luminance(color):
        if len(color) == 4:
            color = "#" + "".join(digit * 2 for digit in color[1:])
        rgb = [int(color[part:part + 2], 16) / 255 for part in (1, 3, 5)]
        linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4 for value in rgb]
        return sum(value * weight for value, weight in zip(linear, (0.2126, 0.7152, 0.0722)))

    low, high = sorted((luminance(first), luminance(second)))
    return (high + 0.05) / (low + 0.05)


def inline_styles(value):
    styles = {}
    for declaration in CSS_COMMENT.sub("", value).split(";"):
        name, separator, content = declaration.partition(":")
        if separator:
            styles[name.strip().lower()] = content.strip()
    return styles


def uses_important(value):
    return any(IMPORTANT.search(part) for part in CSS_COMMENT.sub("", value).split(";"))


@dataclass
class Element:
    tag: str
    line: int
    styles: dict[str, str]
    leaf: bool
    verbatim: bool
    font_size: str
    role: str
    has_header: bool = False
    keyword_count: int = 0
    paragraph_sizes: set[str] = field(default_factory=set)
    has_content: bool = False
    leading_visible_space: bool = False
    has_prose: bool = False


class FragmentValidator(HTMLParser):
    def __init__(self, article, palette=None):
        super().__init__(convert_charrefs=True)
        self.article = article
        self.palette = palette
        self.anchor_count = 0
        self.roots = 0
        self.stack = []
        self.errors = []
        self.highlights = set()
        self.text_parts = []
        self.text_line = 1

    def error(self, message, line=None):
        self.errors.append(f"第 {line or self.getpos()[0]} 行：{message}")

    def check_punctuation(self):
        text = LITERAL_TEXT.sub(" ", "".join(self.text_parts))
        if match := CHINESE_PUNCTUATION.search(text):
            self.error(f"中文正文使用了半角标点：{match.group()!r}。", self.text_line)
        self.text_parts.clear()

    def handle_starttag(self, tag, attrs):
        if tag in TEXT_BLOCKS:
            self.check_punctuation()
        if not self.stack:
            self.roots += 1
            if self.article and (tag != "section" or self.roots > 1):
                self.error("正文需要且只允许一个根 <section>。")
        if tag not in TAGS:
            self.error(f"不支持 <{tag}> 标签。")
        if self.stack and self.stack[-1].leaf and tag not in VOID_TAGS:
            self.error('leaf 内只放文字、图片或 <br>。')
        if tag in TEXT_BLOCKS - {"br"} and any(element.tag == "p" for element in self.stack):
            self.error(f"<p> 内不能放置 <{tag}> 块级元素。")

        attributes = dict(attrs)
        role = attributes.get("data-jk-role", "")
        if role == "anchor":
            self.anchor_count += 1
            if self.article and self.anchor_count == 6:
                self.error("全文强锚点最多 5 处，请合并或减弱次要强调。")
        for name in attributes:
            if name in {"class", "id"} or name.startswith("on"):
                self.error(f"禁止使用 {name} 属性。")
        leaf = tag == "span" and attributes.get("leaf") == ""
        if "leaf" in attributes and not leaf:
            self.error('文字包裹必须写为 <span leaf="">。')
        verbatim = attributes.get("data-jk-verbatim") == "source"
        if "data-jk-verbatim" in attributes and not (verbatim and leaf):
            self.error('逐字保留原文的标记只可写在 <span leaf="" data-jk-verbatim="source"> 上。')

        css = attributes.get("style") or ""
        declarations = inline_styles(css)
        if UNSUPPORTED_CSS.search(CSS_COMMENT.sub("", css)):
            self.error("内联样式禁止使用 @ 规则、var() 或 url()。")
        if uses_important(css):
            self.error("正文内联样式禁止使用 !important，以保留微信深色模式的样式调整。")
        for name, value in declarations.items():
            keywords = value.lower().replace("!important", "").strip().split()
            if (name.startswith(("--", "grid")) or name == "float"
                or name == "display" and {"grid", "inline-grid"}.intersection(keywords)
                or name == "position" and {"fixed", "absolute", "sticky"}.intersection(keywords)
                or name == "white-space" and any(word.startswith("pre") for word in keywords)):
                self.error(f"禁止使用 {name}: {value}。")
            if tag == "strong" and (name == "font-size" or name.startswith("border-bottom")):
                self.error("字号和下边框不能设在 <strong> 上。")
            if name == "text-indent" and not ZERO_INDENT.fullmatch(value):
                self.error("段落必须顶格，text-indent 请省略或设为 0。")

        if tag == "img":
            src = (attributes.get("src") or "").strip()
            if not src or re.match(r"(?:javascript:|data:(?!image/(?:png|jpe?g|webp|gif);))", src, re.I):
                self.error("图片必须使用有效的图像来源。")
            if self.article and PLACEHOLDER.search(src):
                self.error("图片地址仍有模板占位符。")
            if not (attributes.get("alt") or "").strip():
                self.error("图片缺少 alt 说明。")
            size = {name: re.sub(r"\s+", "", value.lower().replace("!important", ""))
                    for name, value in declarations.items() if name in {"width", "max-width", "height"}}
            if size.get("width") == "100%" or size.get("max-width") != "100%" or size.get("height") != "auto":
                self.error("图片使用 max-width:100%;height:auto，并避免 width:100% 拉伸小图。")

        if tag in VOID_TAGS and self.stack and self.stack[-1].leaf:
            self.stack[-1].has_content = True
        if tag not in VOID_TAGS:
            inherited_size = self.stack[-1].font_size if self.stack else ""
            self.stack.append(Element(
                tag, self.getpos()[0], declarations, leaf, verbatim,
                declarations.get("font-size", inherited_size), role,
            ))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID_TAGS:
            self.error(f"<{tag}> 需要独立闭合标签。")
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag in TEXT_BLOCKS:
            self.check_punctuation()
        if not self.stack or self.stack[-1].tag != tag:
            self.error(f"</{tag}> 没有匹配的开始标签，或嵌套顺序错误。")
            return
        element = self.stack.pop()
        if tag == "table" and self.article and not element.has_header:
            self.error("数据表格需要带文字的表头 <th>。", element.line)
        if tag == "p":
            if len(element.paragraph_sizes) > 1:
                self.error("同一 <p> 内只能使用一种文字字号。", element.line)
            if element.leading_visible_space and element.has_prose:
                self.error("段落必须顶格，去掉段首用于缩进的可见空格。", element.line)
        if tag in {"p", "section"} and element.styles and not element.has_content:
            self.error('装饰性空元素中应放 <span leaf=""><br></span>。', element.line)
        if element.has_content and self.stack:
            self.stack[-1].has_content = True

    def check_text_colors(self, text):
        styles = text.styles
        background = styles.get("background-color") or styles.get("background")
        bold = styles.get("font-weight", "").lower() in {"700", "bold"}
        highlight = bool(bold and background)
        if text.role == "keyword" and not highlight:
            self.error("浅底关键词需在 leaf 上设置背景色与 700 字重。")
        if not highlight and not any(node.role in {"body-paragraph", "caption"} for node in self.stack):
            return
        ink = next((node.styles["color"] for node in reversed(self.stack) if "color" in node.styles), "")
        if highlight:
            pair = (background.upper(), ink.upper())
            if self.article and self.highlights and pair not in self.highlights:
                self.error("同一篇文章的浅底关键词应统一背景色和文字色。")
            self.highlights.add(pair)
            if self.palette and pair != (self.palette["keyword"].upper(), self.palette["keywordInk"].upper()):
                self.error(f"浅底关键词与配色「{self.palette['name']}」的 keyword / keywordInk 不一致。")
        # Transparent layers, gradients and CSS functions need the browser's computed values.
        for node in reversed(self.stack):
            if "background-image" in node.styles or "opacity" in node.styles:
                return
            surface = node.styles.get("background-color") or node.styles.get("background")
            if surface:
                if SOLID_HEX.fullmatch(ink) and SOLID_HEX.fullmatch(surface) and contrast(ink, surface) < 4.5:
                    self.error(f"文字 {ink} 与底色 {surface} 的对比度低于 4.5∶1。")
                return

    def handle_data(self, data):
        text = self.stack[-1] if self.stack else None
        paragraph = None
        if text and text.leaf:
            paragraph = next((element for element in reversed(self.stack) if element.tag == "p"), None)
            if paragraph and not paragraph.paragraph_sizes and LEADING_VISIBLE_SPACE.match(data):
                paragraph.leading_visible_space = True
        if not data.strip():
            if self.text_parts:
                self.text_parts.append(data)
            return
        if not text or not text.leaf:
            self.error(f'文字必须直接包在 <span leaf=""> 内：{data.strip()[:30]}。')
            return
        if not text.has_content:
            for parent in reversed(self.stack):
                if parent.tag == "table":
                    break
                if parent.tag == "th":
                    table = next((item for item in reversed(self.stack) if item.tag == "table"), None)
                    if table:
                        table.has_header = True
                    break
            if paragraph and paragraph.role == "body-paragraph" and text.role == "keyword":
                paragraph.keyword_count += 1
                if paragraph.keyword_count == 4:
                    self.error("同一正文段落的关键词最多标记 3 处。")
        text.has_content = True
        styles = text.styles
        monospace = bool(MONOSPACE.search(styles.get("font-family", "")))
        if paragraph:
            paragraph.paragraph_sizes.add(text.font_size)
            paragraph.has_prose |= not monospace
        self.check_text_colors(text)
        if styles.get("font-weight") in {"700", "bold"}:
            if any(name.startswith("border-bottom") or "underline" in value.lower().split()
                   for name, value in styles.items() if name.startswith(("border-bottom", "text-decoration"))):
                self.error("关键词强调使用浅底加粗或纯粗体。")
        if text.verbatim or monospace:
            self.check_punctuation()
            return
        if self.article and PLACEHOLDER.search(data):
            self.error("正文仍有模板占位符。")
        if not self.text_parts:
            self.text_line = self.getpos()[0]
        self.text_parts.append(data)

    def handle_decl(self, decl):
        self.error("请提供纯正文片段，去掉文档声明。")

    def handle_pi(self, data):
        self.error("正文禁止使用处理指令。")

    def unknown_decl(self, data):
        self.error("正文禁止使用 HTML 标记声明。")


def inspect_fragment(html, *, article=True, palette=None):
    validator = FragmentValidator(article, palette)
    validator.feed(html.removeprefix("\ufeff"))
    validator.close()
    validator.check_punctuation()
    if not validator.roots:
        validator.error("片段缺少正文元素。")
    if validator.stack:
        element = validator.stack[-1]
        validator.error(f"<{element.tag}> 未闭合。", element.line)
    return validator


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path, help="待验收的单根正文片段")
    parser.add_argument("--stdin", action="store_true", help="从标准输入读取正文")
    parser.add_argument("--palette", help="按已登记配色名称或 ID 核对浅底关键词")
    args = parser.parse_args()
    if args.stdin == bool(args.files):
        parser.error("请指定文件，或单独使用 --stdin。")

    palette = None
    if args.palette:
        registry = Path(__file__).resolve().parents[1] / "references/palette-library.json"
        try:
            records = json.loads(registry.read_text(encoding="utf-8"))["palettes"]
        except (OSError, KeyError, ValueError) as error:
            parser.error(str(error))
        palette = next((item for item in records if args.palette in (item["id"], item["name"])), None)
        if not palette:
            parser.error(f"未找到配色「{args.palette}」。")
    sources = {"标准输入": sys.stdin.read()} if args.stdin else {}
    for path in args.files:
        try:
            sources[str(path)] = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as error:
            parser.error(str(error))
    failures = 0
    for name, html in sources.items():
        errors = inspect_fragment(html, palette=palette).errors
        failures += len(errors)
        for error in errors:
            print(f"{name}: ERROR {error}")
    print(f"正文验收 {len(sources)} 份，ERROR {failures}。")
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
