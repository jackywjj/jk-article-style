# Jacky 排版工坊 · v1.0.2

把写好的中文文章排成微信公众号正文。30 套版式和 52 款配色可分别选择，也可以用同一篇稿子比较两种效果。

[使用指南](references/first-run.md) · [版式一览](references/theme-index.md) · [配色库](references/palette-library.md) · [更新记录](CHANGELOG.md)

新增原色构成、精密刻度、赤墨印场、清水构筑、暗场聚焦、微光展台和数据切片。可打开[阅读灯同文对照](references/seven-studies.html)，或在[统一预览](references/all-theme-preview.html)与原有版式比较。

## 第一次用

选择「Jacky 排版工坊」（Jacky's Design Workshop），附上 Markdown 或纯文本原稿。有图片时，一起提供原图和图注。下面这段话可以连同原稿一起发送。

> 用瑞士平面风排这篇文章，配铅黑朱红。保留原文、图片和图注，给我手机预览和一键复制页。配图建议单独列出。

拿不准用哪套时，试试「根据这篇文章的读者推荐两套版式，用同一份原稿给我做对照」。只说版式就会使用默认配色。

打开生成的复制页，点「复制公众号正文」，粘贴到公众号编辑器。用手机看一次标题、图片、图注和深色模式下的文字，再决定是否发布。

## 先看样稿

如收到 ZIP，请先完整解压，再用浏览器打开下列页面。示例使用内置文章和轻量图片。给自己的文章排版时，请将原稿发给技能。

| 想看什么 | 打开页面 |
| --- | --- |
| 按文章类型找版式 | [样张画廊](references/preview-gallery.html) |
| 并排读同一篇样文 | [完整样文与对照](references/all-theme-preview.html) |
| 对比七套新版式 | [阅读灯同文对照](references/seven-studies.html) |
| 试配颜色、复制配图建议 | [版式与配色试配](references/layout-palette-mixer.html) |
| 查看手机断行、段距与明暗对比 | [长标题与深色对照](references/layout-quality.html) |
| 试用复制按钮 | [叶光图记复制页](references/leaflight-photo-notes-copy.html) |

浏览器可直接查看离线示例。正文校验、配图建议和复制页生成使用 Python 3.9+ 标准库，自动检查手机宽度下的显示效果另需 Playwright 与 Chromium。技能仅生成本地文件，不会自动发布。

[作者](references/author.md) · [MIT 许可证](LICENSE)
