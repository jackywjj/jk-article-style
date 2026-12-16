#!/usr/bin/env python3
"""Check the registered themes, component snippets, and both static previews."""

from collections import defaultdict
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from build_palette_mixer import MIXER, REGISTRY, refreshed_demo
from validate_gzh_html import inspect_fragment


ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "article-style-demo"
REFERENCES = ROOT / "references"
HEX = re.compile(r"#[\dA-Fa-f]{6}\b")
COLOR_FIELDS = ("主色", "浅底", "点睛色")
MARKDOWN_LINK = re.compile(r"\]\(([^)]+)\)")
THEME_ID = re.compile(r"theme-[a-z0-9]+(?:-[a-z0-9]+)*")
BODY_TEMPLATE = re.compile(r'<template id="((?:article|catalog)-[^"]+)">(.*?)</template>', re.S)


def read(path):
    return path.read_text(encoding="utf-8-sig")


def check_links(path, content, errors):
    for match in MARKDOWN_LINK.finditer(content):
        target = urlsplit(match[1])
        if target.scheme or target.netloc or not target.path:
            continue
        if not (path.parent / unquote(target.path)).exists():
            errors.append(f"{path.relative_to(ROOT)} 链接目标缺失：{match[1]}")


def load_demo(file, data_id, errors):
    document = read(DEMO / file)
    data = re.search(rf'<script type="application/json" id="{data_id}">(.*?)</script>', document, re.S)
    if not data:
        raise ValueError(f"{file} 缺少 {data_id} 数据。")
    entries = json.loads(data[1])
    themes = {theme["id"]: theme for theme in entries}
    if len(themes) != len(entries):
        errors.append(f"{file} 主题 ID 重复。")
    pairs = BODY_TEMPLATE.findall(document)
    templates = dict(pairs)
    if len(templates) != len(pairs):
        errors.append(f"{file} 正文或区块样张模板 ID 重复。")
    prefixes = ("article", "catalog") if data_id == "theme-data" else ("article",)
    expected_ids = {f"{prefix}-{key}" for key in themes for prefix in prefixes}
    if difference := expected_ids ^ templates.keys():
        errors.append(f"{file} 样张与主题登记不一致：{', '.join(sorted(difference))}")
    return themes, templates


def fields(content):
    colors = {}
    props = {"主色（题头承载）": "主色", "苔绿": "主色", "云白": "浅底", "茶褐": "点睛色", "墨棕": "正文色"}
    for name, color in re.findall(r"^\| ([^|]+?) \| `(" + HEX.pattern + r")`\s*\|", content, re.M):
        colors[props.get(name, name)] = color.upper()
    return colors


def contrast(first, second):
    def luminance(color):
        rgb = [int(color[part:part + 2], 16) / 255 for part in (1, 3, 5)]
        linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4 for value in rgb]
        return sum(value * weight for value, weight in zip(linear, (0.2126, 0.7152, 0.0722)))

    low, high = sorted((luminance(first), luminance(second)))
    return (high + 0.05) / (low + 0.05)


def check_fragment(html, label, errors, *, expected=None, article=True):
    result = inspect_fragment(html, article=article)
    errors.extend(f"{label} {error}" for error in result.errors)
    if expected and result.highlights - {expected}:
        errors.append(f"{label} 关键词颜色应为 {expected}，发现 {sorted(result.highlights - {expected})}。")
    return result.highlights


def check_component_library(path, content, expected, errors, *, legacy=False):
    if not legacy:
        chapters = re.findall(r"^## ([1-5])\. (.+)$", content, re.M)
        titles = ("设计变量", "组件 HTML", "文章骨架", "文章类型", "Markdown")
        if len(chapters) != len(titles) or any(
            number != str(index) or not title.startswith(prefix)
            for index, ((number, title), prefix) in enumerate(zip(chapters, titles), start=1)
        ):
            errors.append(f"{path.name} 缺少标准五章节，或章节顺序有误。")
        mapping = content.partition("## 5. Markdown")[2]
        required_rows = (r"普通正文|普通段落", r"[^|]*(?:引文|引用)[^|]*", "代码围栏", "行内代码", r"图片[^|]*")
        for row in required_rows:
            if not re.search(rf"^\| (?:{row}) \| [^|]+ \|", mapping, re.M):
                errors.append(f"{path.name} 缺少映射项：{row}。")

    snippets = re.findall(r"^```html\s*\n(.*?)^```", content, re.S | re.M)
    if not snippets and not legacy:
        errors.append(f"{path.name} 缺少 HTML 组件。")
    highlights = set()
    for number, snippet in enumerate(snippets, start=1):
        highlights |= check_fragment(snippet, f"{path.name} 示例 {number}", errors, expected=expected, article=False)
    if not legacy and expected not in highlights:
        errors.append(f"{path.name} 缺少主题关键词浅底加粗组件。")
    return len(snippets)


def check_palette_registry(preview, errors):
    registry = json.loads(read(REGISTRY))
    records = registry["palettes"]
    palettes = {palette["id"]: palette for palette in records}
    if len(palettes) != len(records) or len({palette["name"] for palette in records}) != len(records):
        errors.append("配色库包含重复的名称或 ID。")
    roles = ("paper", "ink", "heading", "caption", "main", "surface", "accent", "quote", "quoteLine",
             "rule", "strong", "inverse", "paleInk", "keyword", "keywordInk")
    # 多套版式可以共用同一个配色 ID，三层颜色只在独立配色之间去重。
    triples = {}
    for key, palette in palettes.items():
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", key):
            errors.append(f"配色 ID 格式错误：{key}。")
        invalid = [role for role in roles if not HEX.fullmatch(palette.get(role, ""))]
        if invalid:
            errors.append(f"{key} 缺少有效色值：{', '.join(invalid)}。")
            continue
        triple = tuple(palette[role].upper() for role in ("main", "surface", "accent"))
        if triple in triples:
            errors.append(f"{key} 与 {triples[triple]} 使用相同的三层配色。")
        triples[triple] = key
        if contrast(palette["keywordInk"], palette["keyword"]) < 4.5:
            errors.append(f"{key} 的关键词文字对比低于 4.5:1。")

    defaults = {}
    for key, theme in preview.items():
        palette_id = theme.get("paletteId", key)
        defaults.setdefault(theme.get("family", key), palette_id)
        if palette_id not in palettes:
            errors.append(f"{key} 使用未登记的配色：{palette_id}。")
            continue
        palette = palettes[palette_id]
        expected = (palette["main"], palette["surface"], palette["accent"], palette["keyword"], palette["keywordInk"])
        fields = {item["role"]: item["hex"] for item in theme["palette"]}
        actual = tuple(fields[role] for role in COLOR_FIELDS) + (theme["keywordBackground"], theme["keywordInk"])
        if expected != actual:
            errors.append(f"{key} 的原配色与独立配色库不一致。")
    if registry["layoutDefaults"] != defaults:
        errors.append("配色库与统一预览的版式默认搭配不一致。")
    for name, alias in registry["layoutAliases"].items():
        if alias["layout"] not in defaults or alias["palette"] not in palettes:
            errors.append(f"历史版式别名无效：{name}。")
    if not errors and refreshed_demo() != read(MIXER):
        errors.append("试配页和当前登记不一致，请运行 python3 scripts/build_palette_mixer.py。")
    return len(palettes)


def main():
    errors = []
    docs = {
        path: read(path) for path in
        [ROOT / "SKILL.md", ROOT / "README.md", *REFERENCES.glob("*.md"), *ROOT.glob("docs/*.md")]
    }
    for path, content in docs.items():
        check_links(path, content, errors)

    preview, preview_templates = load_demo("all-theme-preview.html", "theme-data", errors)
    gallery, gallery_templates = load_demo("index.html", "themes", errors)
    if difference := preview.keys() ^ gallery.keys():
        errors.append(f"统一预览与画廊登记不一致：{', '.join(sorted(difference))}")

    index = docs[REFERENCES / "theme-index.md"]
    rows = {}
    for line in index.splitlines():
        if line.startswith("| ") and "](" in line:
            name = line.split("|")[1].strip()
            if name in rows:
                errors.append(f"主题索引重复登记：{name}。")
            rows[name] = line
    index_colors = defaultdict(set)
    snippets = 0
    for key, theme in preview.items():
        if not THEME_ID.fullmatch(key) or not 12 <= len(key) <= 40:
            errors.append(f"主题 ID 格式错误：{key}。")
            continue
        legacy = key == "theme-cloud-white-page"
        library = REFERENCES / ("cloud-white-page.md" if legacy else f"{key}.md")
        if library not in docs:
            errors.append(f"{key} 缺少组件库 {library.name}。")
            continue
        content = docs[library]
        colors = fields(content)
        palette = {item["role"]: item["hex"].upper() for item in theme["palette"]}
        for role in COLOR_FIELDS:
            if not colors.get(role) or colors[role] != palette.get(role):
                errors.append(f"{key} 的{role}在组件库与统一预览不一致。")
        if key in gallery and (theme["name"], theme["palette"]) != (gallery[key]["name"], gallery[key]["palette"]):
            errors.append(f"{key} 的名称或三层配色在画廊和统一预览不一致。")

        expected = (colors.get("关键词浅底", ""), colors.get("浅底关键词文字", colors.get("正文色", "")))
        if (theme["keywordBackground"].upper(), theme["keywordInk"].upper()) != expected:
            errors.append(f"{key} 的关键词配色在组件库与统一预览属性不一致。")
        if all(HEX.fullmatch(color) for color in expected):
            if contrast(*expected) < 4.5:
                errors.append(f"{key} 的关键词前景和底色对比低于 4.5:1。")
        else:
            errors.append(f"{key} 缺少明确的关键词前景色或底色。")
        index_colors[theme["name"].split(" · ", 1)[0]].add((colors.get("主色", ""), expected[0]))
        snippets += check_component_library(library, content, expected, errors, legacy=legacy)

        sample = ROOT / "assets/cloud-white-page.fragment.html" if legacy else DEMO / f"theme-previews/{key}.html"
        if not sample.is_file():
            errors.append(f"{key} 缺少独立区块样张：{sample.relative_to(ROOT)}。")
        else:
            used = check_fragment(read(sample), str(sample.relative_to(ROOT)), errors, expected=expected)
            if expected not in used:
                errors.append(f"{sample.name} 缺少关键词浅底示例。")
        if (original := theme.get("originalPreview")) and not (DEMO / unquote(urlsplit(original).path)).is_file():
            errors.append(f"{key} 的原始样张链接目标缺失：{original}。")
        for templates, page, prefixes in (
            (preview_templates, "统一预览", ("article", "catalog")), (gallery_templates, "画廊", ("article",)),
        ):
            for prefix in prefixes:
                template_id = f"{prefix}-{key}"
                if template_id in templates:
                    check_fragment(templates[template_id], f"{page} {template_id}", errors, expected=expected)

    if difference := rows.keys() ^ index_colors.keys():
        errors.append(f"主题索引与预览主题不一致：{', '.join(sorted(difference))}")
    for name in rows.keys() & index_colors.keys():
        pairs = re.findall(r"`(#[\dA-Fa-f]{6})`\s*／\s*`(#[\dA-Fa-f]{6})`", rows[name])
        if {(main.upper(), ink.upper()) for main, ink in pairs} != index_colors[name]:
            errors.append(f"{name} 的索引样张主色或关键词底色与组件库不一致。")
    copy_template = ROOT / "assets/wechat-copy.template.html"
    if not copy_template.is_file() or "@@ARTICLE@@" not in read(copy_template):
        errors.append("缺少可用的复制页模板 assets/wechat-copy.template.html。")
    palette_count = check_palette_registry(preview, errors)
    for error in errors:
        print(f"ERROR {error}")
    print(f"主题库 {len(rows)} 套版式、{palette_count} 款配色、{len(preview)} 款原配预览、{snippets} 个 HTML 示例，ERROR {len(errors)}。")
    return int(bool(errors))


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise SystemExit(f"ERROR 无法读取主题库：{error}") from error
