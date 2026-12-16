import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests/fixtures/theme-acceptance.html"
sys.path.insert(0, str(ROOT / "scripts"))

import check_theme_library as library
from validate_gzh_html import inspect_fragment


class LayoutValidationTests(unittest.TestCase):
    def test_shared_default_is_valid_but_duplicate_palette_is_rejected(self):
        errors = []
        preview, _ = library.load_demo("all-theme-preview.html", "theme-data", errors)
        for layout in ("theme-form-lexicon", "theme-subject-dossier"):
            self.assertEqual(preview[layout]["paletteId"], "nordic-cobalt")
        library.check_palette_registry(preview, errors)
        self.assertEqual(errors, [])

        registry = json.loads(library.read(library.REGISTRY))
        original = next(p for p in registry["palettes"] if p["id"] == "nordic-cobalt")
        registry["palettes"].append(dict(original, id="duplicate", name="重复测试"))
        with patch.object(library, "read", return_value=json.dumps(registry)):
            library.check_palette_registry(preview, errors)
        self.assertEqual(errors, ["duplicate 与 nordic-cobalt 使用相同的三层配色。"])

    def test_accepts_article_with_mixed_content(self):
        result = inspect_fragment(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(result.errors, [])
        self.assertEqual(result.highlights, {("#F5DCE2", "#2A2B32")})

    def test_rejects_article_rules_at_the_boundary(self):
        cases = (
            ('<section></section><section></section>', "一个根"),
            ('<section><p><span leaf="">正文。</span> HTML 2026</p></section>', "HTML 2026"),
            ('<section><p>漏包文字。<span leaf="">正文。</span></p></section>', "漏包文字"),
            ('<section><p><span leaf="">提示:继续.</span></p></section>', "半角标点"),
            ('<section><p><span leaf="">提示</span><span leaf="">:继续</span></p></section>', "半角标点"),
            ('<section id="x" style="position: sticky"><p><span leaf="">正文。</span></p></section>', "禁止使用"),
            ('<section><div><span leaf="">正文。</span></div></section>', "<div>"),
            ('<section><p style="font-size:17px"><span leaf="">正文。</span><span leaf="" style="font-size:16px">注解。</span></p></section>', "文字字号"),
            ('<section><p><strong style="border-bottom:1px solid red"><span leaf="">词。</span></strong></p></section>', "<strong>"),
            ('<section><p><span leaf="">正文。</span></section>', "嵌套顺序"),
            ('<section><span leaf=""><img src="read.gif" alt="阅读" style="width:100%"></span></section>', "max-width"),
            ('<section><section style="height:1px;"></section></section>', "装饰性空元素"),
            ('<section><p><span leaf="" style="font-weight:700;text-decoration:underline">强调词</span></p></section>', "关键词强调"),
            ('<section><p><span leaf="">{{标题}}</span></p></section>', "模板占位符"),
            ('<section style="color:#333 ! IMPORTANT; color:#444;"><p><span leaf="">正文。</span></p></section>', "!important"),
        )
        for html, message in cases:
            with self.subTest(message=message, html=html):
                self.assertIn(message, "\n".join(inspect_fragment(html).errors))

    def test_keeps_technical_punctuation_and_allows_component_fragments(self):
        html = '<p><span leaf="">记录版本 2.1；英文示例 ISO, HTML；原始地址：https://example.test/v2.1。</span></p>'
        self.assertEqual(inspect_fragment(html, article=False).errors, [])

    def test_only_marked_source_text_skips_punctuation(self):
        html = '<section><p><span leaf="" data-jk-verbatim="source">原稿:照录.</span><span leaf="">后续:核对</span></p></section>'
        errors = inspect_fragment(html).errors
        self.assertEqual(len(errors), 1)
        self.assertIn("半角标点", errors[0])

    def test_copy_page_preserves_source_and_rejects_invalid_replacement(self):
        with tempfile.TemporaryDirectory() as directory:
            article = Path(directory) / "article.html"
            page = Path(directory) / "copy.html"
            source = FIXTURE.read_text(encoding="utf-8")
            article.write_text("<!-- 设计备注 -->\n" + source, encoding="utf-8")
            command = [sys.executable, str(ROOT / "scripts/build_copy_page.py"), str(article), str(page),
                       "--title", "书 & 图 <预览>"]

            subprocess.run(command, check=True, capture_output=True, text=True)
            generated = page.read_text(encoding="utf-8")
            self.assertIn('<main id="copy-target">\n' + source.strip() + '\n  </main>', generated)
            self.assertIn("书 &amp; 图 &lt;预览&gt;", generated)
            self.assertNotIn("设计备注", generated)
            self.assertIn('"text/html"', generated)
            self.assertIn('"text/plain"', generated)

            article.write_text('<section><p>HTML 2026</p></section>', encoding="utf-8")
            rejected = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(rejected.returncode, 0)
            self.assertIn("HTML 2026", rejected.stderr)
            self.assertEqual(page.read_text(encoding="utf-8"), generated)

    def test_cli_returns_failure_for_warning_level_legacy_cases(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/validate_gzh_html.py"), "--stdin"],
            input='<section><p><span leaf="">正文。</span>漏掉的文字。</p></section>',
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("ERROR", result.stdout)


@unittest.skipUnless(os.environ.get("JK_LAYOUT_CHROME"), "set JK_LAYOUT_CHROME to run rendered layout checks")
class RenderedLayoutTests(unittest.TestCase):
    def test_measures_real_lines_paragraph_gaps_and_text_surfaces(self):
        source = '''<section style="max-width:677px;padding:0 20px;font-size:17px;line-height:1.8;color:#243442;background:#FFFFFF;">
<h2 style="font-size:24px;line-height:1.45"><span leaf="">当漫长的月夜到来，我们如何为第一座月球基地留住关键的电力？</span></h2>
<p style="line-height:12px"><span leaf="">普通正文需要在较窄的屏幕中排成多行，请检查文字是否会重叠并挡住读者理解这段文字。这里还有一句话。</span></p>
<p style="line-height:12px"><span leaf="">一行短句。</span></p>
<p style="line-height:0"><span leaf="">强制首行<br>强制次行。</span></p>
<section style="height:2px;font-size:0;line-height:0"><span leaf=""><br></span></section>
<p data-jk-role="body-paragraph" style="margin:0 0 20px"><span leaf="">第一段。</span></p>
<p data-jk-role="body-paragraph" style="margin:0 0 28px"><span leaf="">第二段。</span></p>
<p data-jk-role="body-paragraph" style="margin:0 0 20px"><span leaf="">第三段。</span></p>
<p style="color:#777777;background-color:#191919"><span leaf="">深底弱对比。</span></p>
<p style="background-image:linear-gradient(#FFFFFF,#EEEEEE)"><span leaf="">渐变背景需要另外复查。</span></p>
</section>'''
        with tempfile.TemporaryDirectory() as directory:
            article = Path(directory) / "article.html"
            article.write_text(source, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts/check_rendered_layout.py"), str(article),
                 "--width", "375", "--paragraph-gap", "20", "--chrome", os.environ["JK_LAYOUT_CHROME"]],
                capture_output=True, text=True, timeout=25,
            )
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertEqual(result.stdout.count("ERROR [line-height]"), 2, result.stdout)
        self.assertIn("ERROR [contrast]", result.stdout)
        for code in ("title-tail", "paragraph-gap", "text-gradient"):
            self.assertIn(f"WARNING [{code}]", result.stdout)


if __name__ == "__main__":
    unittest.main()
