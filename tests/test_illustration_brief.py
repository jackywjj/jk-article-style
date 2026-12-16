import json
import os
import re
import unittest

from scripts.illustration_brief import REFERENCES, illustration_brief, read_json


DEMO = REFERENCES.parent / "article-style-demo"
REGIONAL = DEMO / "regional-studies/palettes.json"


class IllustrationBriefTests(unittest.TestCase):
    def test_swiss_alias_accepts_an_explicit_palette(self):
        self.assertEqual(illustration_brief("瑞士平面风"), illustration_brief("瑞士风格排版"))
        selected = illustration_brief("瑞士平面风", "铅黑朱红")
        self.assertEqual(selected["layout"]["name"], "瑞士风格排版")
        self.assertEqual(selected["palette"]["id"], "signal-ink")

    def test_every_registered_layout_has_a_matching_default(self):
        library = read_json(REFERENCES / "palette-library.json")
        for key, default in library["layoutDefaults"].items():
            with self.subTest(layout=key):
                brief = illustration_brief(key)
                self.assertEqual(brief["palette"]["id"], default)
                self.assertEqual(illustration_brief(brief["layout"]["name"]), brief)
                for field in ("style", "cover", "inline"):
                    self.assertTrue(brief[field].strip())
                    self.assertNotRegex(brief[field], r"#[0-9A-Fa-f]{6}")

    def test_regional_demo_is_a_subset_of_the_registered_library(self):
        library = read_json(REFERENCES / "palette-library.json")
        regional = read_json(REGIONAL)
        for field in ("layoutDefaults", "layoutAliases"):
            for key, entry in regional[field].items():
                self.assertEqual(library[field][key], entry)
        for alias, entry in regional["layoutAliases"].items():
            self.assertEqual(illustration_brief(alias), illustration_brief(entry["layout"]))
        self.assertEqual(regional["palettes"], [p for p in library["palettes"] if p["group"] == "地域配色"])

    def test_mixer_uses_registered_art_guides_and_palettes(self):
        document = (DEMO / "layout-palette-mixer/index.html").read_text(encoding="utf-8")
        mixer = json.loads(re.search(r'<script type="application/json" id="mixer-data">(.*?)</script>',
                                     document, re.S)[1])
        library = read_json(REFERENCES / "palette-library.json")
        self.assertEqual(mixer["palettes"], library["palettes"])
        self.assertEqual({item["id"]: item["defaultPalette"] for item in mixer["layouts"]},
                         library["layoutDefaults"])
        for layout in mixer["layouts"]:
            brief = illustration_brief(layout["name"])
            for field in ("style", "cover", "inline"):
                self.assertEqual(layout["art"][field], brief[field])

    @unittest.skipUnless(os.environ.get("JK_LAYOUT_CHROME"), "set JK_LAYOUT_CHROME to run the mixer")
    def test_switching_palettes_updates_article_and_brief(self):
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=os.environ["JK_LAYOUT_CHROME"])
            page = browser.new_page(offline=True)
            errors = []
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            page.goto((DEMO / "layout-palette-mixer/index.html").as_uri())
            page.locator("#layout").select_option("theme-lattice-label")
            original = page.locator("#default-pane .article").inner_html()
            for palette in ("oak-sage", "seoul-berry", "kiln-night", "lilac", "default"):
                with self.subTest(palette=palette):
                    page.locator("#palette").select_option(palette)
                    brief = illustration_brief("花窗展签", None if palette == "default" else palette)
                    self.assertEqual(errors, [])
                    self.assertEqual(page.locator("#default-pane .article").inner_html(), original)
                    paper = page.locator("#trial-pane .article > section").evaluate(
                        "node => hexColor(getComputedStyle(node).backgroundColor)")
                    self.assertEqual(paper, brief["colors"]["paper"])
                    text = page.locator("#brief").text_content()
                    for item in (brief["style"], brief["cover"], brief["inline"], *brief["colors"].values()):
                        self.assertIn(item, text)
            browser.close()

    def test_explicit_palette_wins_over_alias(self):
        self.assertEqual(illustration_brief("雾蓝图记"), illustration_brief("图记", "雾蓝"))
        self.assertEqual(illustration_brief("雾蓝图记", "葡萄紫粉"),
                         illustration_brief("theme-photo-notes", "lilac"))
        self.assertEqual(illustration_brief("拱窗路书"), illustration_brief("地中海拱窗路书"))
        with self.assertRaises(ValueError):
            illustration_brief("拱窗路书", "未知配色")
        with self.assertRaises(ValueError):
            illustration_brief("未知版式")

    def test_demo_and_downstream_briefs_agree(self):
        document = REGIONAL.with_name("index.html").read_text(encoding="utf-8")
        study = json.loads(re.search(r'<script type="application/json" id="study">(.*?)</script>',
                                     document, re.S)[1])
        self.assertEqual(study["palettes"], read_json(REGIONAL)["palettes"])
        for layout in study["layouts"]:
            original = illustration_brief(layout["name"])
            self.assertEqual(original["palette"]["id"], layout["defaultPalette"])
            self.assertEqual(original["layout"]["id"], layout["id"])
            for palette in study["palettes"]:
                with self.subTest(layout=layout["id"], palette=palette["id"]):
                    brief = illustration_brief(layout["id"], palette["name"])
                    self.assertEqual(brief["colors"], {k: palette[k] for k in
                                                     ("paper", "main", "surface", "accent")})
                    for field in ("style", "cover", "inline"):
                        self.assertEqual(brief[field], layout["art"][field])
