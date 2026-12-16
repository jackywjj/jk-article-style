#!/usr/bin/env python3
"""Refresh the offline mix-and-match demo from the registered defaults and palettes."""

import argparse
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "article-style-demo"
MIXER = DEMO / "layout-palette-mixer/index.html"
REGISTRY = ROOT / "references/palette-library.json"
THEMES = re.compile(r'(<script type="application/json" id="theme-data">)(.*?)(</script>)', re.S)
MIXER_DATA = re.compile(r'(<script type="application/json" id="mixer-data">)(.*?)(</script>)', re.S)
MIXER_TEMPLATES = re.compile(r'(<!-- Mixer templates begin -->).*?(<!-- Mixer templates end -->)', re.S)
ARTICLE = re.compile(r'<template id="article-([^"<>]+)">(.*?)</template>', re.S)


def replace_once(regex, text, update):
    result, count = regex.subn(update, text)
    if count != 1:
        raise ValueError(f"试配页缺少唯一的数据区域：{regex.pattern}")
    return result


def refreshed_demo():
    source = (DEMO / "all-theme-preview.html").read_text(encoding="utf-8")
    data = THEMES.search(source)
    if not data:
        raise ValueError("统一预览缺少主题数据。")
    articles = dict(ARTICLE.findall(source))
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    guides = json.loads((REGISTRY.parent / "illustration-guides.json").read_text(encoding="utf-8"))
    defaults = registry["layoutDefaults"]
    layouts = []
    templates = []
    for entry in json.loads(data[2]):
        key = entry.get("family", entry["id"])
        palette = entry.get("paletteId", entry["id"])
        if defaults.get(key) != palette:
            continue
        article = articles[entry["id"]].strip()
        layouts.append({"id": key, "name": entry["name"].split(" · ", 1)[0],
                        "group": entry["group"], "defaultPalette": palette, "art": guides[key]})
        templates.append(f'<template id="article-{key}">\n{article}\n</template>')
    if {layout["id"] for layout in layouts} != defaults.keys() or len(layouts) != len(defaults):
        raise ValueError("版式默认配色与统一预览的样文不一致。")

    rendered = MIXER.read_text(encoding="utf-8")
    payload = json.dumps({"layouts": layouts, "palettes": registry["palettes"]}, ensure_ascii=False, separators=(",", ":"))
    rendered = replace_once(MIXER_DATA, rendered, lambda match: match[1] + payload.replace("</", r"<\/") + match[3])
    return replace_once(MIXER_TEMPLATES, rendered, lambda match: "\n".join((match[1], *templates, match[2])))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="检查试配页是否需要重新生成")
    args = parser.parse_args()
    try:
        updated = refreshed_demo()
        if updated == MIXER.read_text(encoding="utf-8"):
            print("版式配色试配页已同步。")
        elif args.check:
            parser.exit(1, "ERROR 版式配色试配页需要刷新。\n")
        else:
            MIXER.write_text(updated, encoding="utf-8")
            print("已刷新版式配色试配页。")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"ERROR {error}\n")


if __name__ == "__main__":
    main()
