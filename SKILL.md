---
name: jk-article-style
description: 把已有中文 Markdown 或纯文本排成微信公众号内联 HTML，支持 30 套版式与 52 款配色、同文对照、配图建议、排版检查和一键复制页。
metadata:
  version: 1.0.2
  author: Jacky Wu
---

# Jacky 排版工坊

把已有中文稿件排成微信公众号正文，按需交付手机预览、同文对照或一键复制页。首次使用见[使用指南](references/first-run.md)，本版变化见[更新记录](CHANGELOG.md)。

## 选择版式与配色

- 从[主题索引](references/theme-index.md)选择版式，从[配色库](references/palette-library.md)选择颜色。用户只给配色时，按稿件和读者需要选版式。用户只给版式时，沿用默认搭配。按[颜色记录](references/palette-library.json)识别简称与别名，用户明确指定的配色优先。
- **七套视觉版式。** 从[阅读灯同文对比](references/seven-studies.html)查看本批原配。按功能拆解用[原色构成](references/theme-primary-form.md)，按操作顺序查参数用[精密刻度](references/theme-precision-dial.md)，现场评论用[赤墨印场](references/theme-ink-print.md)，空间观察用[清水构筑](references/theme-concrete-space.md)，人物夜读用[暗场聚焦](references/theme-noir-focus.md)，单品与工艺用[微光展台](references/theme-soft-plinth.md)，同口径指标比较用[数据切片](references/theme-data-slices.md)。换色保留题头、图文关系和原稿次序。段距、用色边界与数据横条见[排版约定](references/article-layout.md#七套视觉版式的排法)。
- 讲清一件产品或一个概念，可选[瑞士风格排版](references/theme-subject-dossier.md)，别名「瑞士平面风」，默认配北欧钴黄。黑白摄影可搭铅黑朱红。多件作品并列选读可选[主题图鉴](references/theme-topic-atlas.md)。
- 随笔可选[日式留白册页](references/theme-still-folio.md)，展品导览可选[中式花窗展签](references/theme-lattice-label.md)，术语查询可选[北欧几何词典](references/theme-form-lexicon.md)，行程记录可选[地中海拱窗路书](references/theme-arch-route.md)。
- [图记](references/theme-photo-notes.md)默认配叶光，「雾蓝图记」选雾蓝。书评使用云白书页或暖棕副刊时参照[书评说明](references/book-review-recipe.md)。
- 用户想看效果时，可打开[画廊](references/preview-gallery.html)、[完整样文](references/all-theme-preview.html)或[版式与配色试配](references/layout-palette-mixer.html)。询问风格时，根据对应版式说明解释设计来源、可见特点和适用场景。

## 排版与配图

1. 阅读原稿、所选版式说明和[正文排版要求](references/article-layout.md)。保留题名、段落、署名、引文、图文顺序、图注、数据及出处。缺图或无法辨认的内容在正文外说明。仅在用户要求改写时调整文案。
2. 使用与原稿内容对应的样式，缺少对应项时参照[常见内容排法](references/article-layout.md#9-markdown-映射基线)。原稿未提供的栏目和装饰性文案直接省略。正文只含一个内联样式的 `<section>`，文字直接包在 `<span leaf="">` 中。正文、引语、卡片和结尾的连续段落都左齐、首行顶格。标准正文字号 17px，[云白书页](references/cloud-white-page.md)用 18px，可参照其[正文模板](templates/cloud-white-page.fragment.html)。
3. 换色时按[配色字段](references/palette-library.md#配色字段如何落到版式)调整各处文字与底色，保留字号、间距、顺序和图片。关键词浅底和文字分别用 `keyword`、`keywordInk`，字重 700。普通重点用纯粗体。
4. 比较多版时，用同一份完整原稿分别排版。只比较配色时，保持其余排版一致。对照页使用相同的手机宽度，标明各自的版式和配色，分别提供正文。色板、操作按钮和说明放在正文外。
5. 选定或更换搭配后，在正文外给出画面风格、封面构图、文内图建议和实际色值。按需提供布光、镜头、材质、构图、留白、主体占幅、用色、组图一致性及避让项。只要正文时省略建议。可用 `python3 scripts/illustration_brief.py --layout 瑞士平面风 --palette 铅黑朱红` 获取示例 JSON，按本次选择替换版式与配色名，使用默认配色可省略 `--palette`。无法运行时查[配图建议](references/illustration-guides.json)及颜色记录。多个版本分别对应。保留原图，不自动生成或上传图片。

## 检查与交付

- 每版单独运行 `python3 scripts/validate_gzh_html.py 正文.html`，可附加 `--palette 配色名` 核对关键词。修正报错后再检查。核对实际文字、图文位置、标题断行、段距、图片比例和深浅底对比。浏览器检查见[手机预览](references/article-layout.md#7-手机预览)。
- 需要复制时，运行 `python3 scripts/build_copy_page.py 正文.html 复制页.html --title "文章标题"`，正文与复制页分开保存。复制范围仅含文章。示例见[叶光图记复制页](references/leaflight-photo-notes-copy.html)。
- 交付所需文件，说明实际完成的检查和待核实项。不能运行脚本时明确说明。浏览器结果与微信客户端预览分开报告。由用户在公众号编辑器中预览、保存和发布。
