#!/usr/bin/env python3
"""Return the selected layout's illustration guidance with the effective palette."""

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REFERENCES = ROOT / "references"
ART_DETAILS = (
    "lighting", "material", "lens", "composition", "negativeSpace",
    "subjectScale", "colorStrategy", "consistency", "avoid",
)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def illustration_brief(layout, palette=None):
    guides = read_json(REFERENCES / "illustration-guides.json")
    library = read_json(REFERENCES / "palette-library.json")
    names = {guide["name"]: key for key, guide in guides.items()}
    alias = library["layoutAliases"].get(layout, {})
    key = alias.get("layout", names.get(layout, layout))
    if key not in library["layoutDefaults"] or key not in guides:
        raise ValueError(f"未找到版式「{layout}」的配图定义。")
    selected = palette or alias.get("palette") or library["layoutDefaults"][key]
    colors = next((p for p in library["palettes"]
                   if selected in (p["name"], p["id"], p["name"].removeprefix("图记 · "))), None)
    if not colors:
        raise ValueError(f"未找到配色「{selected}」。自定义配色请按试排的实际色值交接。")
    guide = guides[key]
    brief = {
        "layout": {"id": key, "name": guide["name"]},
        "palette": {"id": colors["id"], "name": colors["name"]},
        "colors": {role: colors[role] for role in ("paper", "main", "surface", "accent")},
        "style": guide["style"],
        "cover": guide["cover"],
        "inline": guide["inline"],
        **{field: guide[field] for field in ART_DETAILS if guide.get(field)},
    }
    profile = library.get("designProfiles", {}).get(colors["id"])
    if profile:
        brief["paletteGuide"] = {field: profile[field] for field in ("method", "lightness", "saturation")}
    return brief


def main():
    parser = argparse.ArgumentParser(description="为配图 Skill 或流程输出版式、实际配色与构图指导（JSON）。")
    parser.add_argument("--layout", required=True, help="版式名、历史别名或 ID")
    parser.add_argument("--palette", help="明确选用的配色名或 ID，省略时沿用版式搭配")
    args = parser.parse_args()
    try:
        print(json.dumps(illustration_brief(args.layout, args.palette), ensure_ascii=False, indent=2))
    except (OSError, KeyError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
