# JK 文章排版

把已有中文文章排成微信公众号正文、离线预览或一键复制页。主题库目前有 16 套排版、17 款配色，其中图记提供叶光和雾蓝两种配色。可按题材、阅读场景和文章结构挑选。

## 看演示

- [样张画廊](article-style-demo/index.html)汇总所有主题，可按风格分组或搜索，查看配色和手机样张。
- [统一预览](article-style-demo/all-theme-preview.html)可用同一篇文章查看各主题排版、并排同步滚动，并对照组件和属性。
- [首屏实测](article-style-demo/opening-test/index.html)和[首屏留白对照](article-style-demo/opening-spacing/index.html)用于比较不同开头和留白处理。
- [长标题与深色模式对照](article-style-demo/layout-quality/index.html)用同一篇文章检查标题断行、图注和关键词在深底上的可读性。

在浏览器直接打开画廊即可查看。也可以在项目根目录启动本地静态服务，再访问 [本地演示](http://127.0.0.1:8000/)。

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory article-style-demo
```

## 使用主题

1. 从 [主题索引](references/theme-index.md)选风格，查看组件库和 [公众号文章排版规范](docs/公众号文章排版规范.md)。
2. 按 [Skill 说明](SKILL.md)套用组件，保留原文和图文顺序。交付前检查内联样式、正文完整性以及桌面和手机宽度。
3. 需要手动粘贴时，可将已校验的正文片段生成离线复制页。

```sh
python3 scripts/build_copy_page.py 正文.html 复制页.html --title 文章名
```

## 项目内容

| 路径 | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) | 选主题、排正文和交付规则 |
| [references/](references/) | 主题索引、组件库、配色和文章配方 |
| [docs/](docs/) | 文章排版与主题配色规范 |
| [assets/](assets/) | Skill 使用的正文骨架和复制页模板 |
| [scripts/](scripts/) | 离线复制页生成脚本 |
| [article-style-demo/](article-style-demo/) | 可直接打开的静态演示、样稿和演示图片 |

上述项目文件和演示资源纳入版本管理。本机配置、知识库、缓存、凭据及临时输出由 [Git 忽略规则](.gitignore)排除。许可证见 [LICENSE](LICENSE)。
