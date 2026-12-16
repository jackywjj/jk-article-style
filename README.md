# JK 文章排版

把已有中文文章排成微信公众号正文、离线预览或一键复制页。可分别指定[版式](references/theme-index.md)和[配色](references/palette-library.md)，省略配色时使用该版式原来的默认搭配。

## 看演示

- [样张画廊](article-style-demo/index.html)汇总所有主题，可按风格分组或搜索，查看配色和手机样张。
- [统一预览](article-style-demo/all-theme-preview.html)可用同一篇文章查看各主题排版、并排同步滚动，并对照组件和属性。
- [版式与配色试配](article-style-demo/layout-palette-mixer/index.html)用同一篇文章独立切换 23 套版式和 45 款配色。左栏展示原配，右栏展示当前试配，可复制当前搭配的配图建议。
- [瑞士风格排版](article-style-demo/all-theme-preview.html#theme-subject-dossier)用一幅主图和逐条对应的实例讲清一个对象。[组件说明](references/theme-subject-dossier.md)记录理论来源和手机上的排法。[11 款平面设计配色](references/palette-library.md#平面设计配色)可与全部版式搭配。
- [附件配色样张](article-style-demo/attachment-palette-demos/index.html)展示已入库的七款附件配色与对应参照。
- [地域美学图册](article-style-demo/regional-studies/index.html)比较日式留白册页、中式花窗展签、北欧几何词典、地中海拱窗路书与十款地域配色。切换版式或配色后，可查看设计取材并复制配图建议。
- [首屏实测](article-style-demo/opening-test/index.html)和[首屏留白对照](article-style-demo/opening-spacing/index.html)用于比较不同开头和留白处理。
- [长标题与深色模式对照](article-style-demo/layout-quality/index.html)用同一篇文章检查标题断行、图注和关键词在深底上的可读性。

在浏览器直接打开画廊即可查看。也可以在项目根目录启动本地静态服务，再访问 [本地演示](http://127.0.0.1:8000/)。

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory article-style-demo
```

## 使用主题

1. 从 [主题索引](references/theme-index.md)选版式，按需从[配色库](references/palette-library.md)选颜色。例如「用主题图鉴排，配薄荷青柠」。只说「用主题图鉴」时采用晴空柠檬。
2. 按 [Skill 说明](SKILL.md)套用组件，保留原文和图文顺序。交付前校验内联正文，并核对正文完整性以及桌面和手机宽度。
3. 需要手动粘贴时，将正文片段生成离线复制页。生成时会再次验收正文。

```sh
python3 scripts/validate_gzh_html.py 正文.html
python3 scripts/build_copy_page.py 正文.html 复制页.html --title 文章名
```

## 把风格交给配图流程

选定版式和配色后，Skill 在正文外提供简短的配图建议。自动化流程可直接读取以下命令的 JSON 输出。版式和配色可传中文名或 ID，省略配色时沿用版式默认值或别名指定的颜色。

```sh
python3 scripts/illustration_brief.py --layout 北欧几何词典 --palette 莓红靛青
python3 scripts/illustration_brief.py --layout 雾蓝图记
```

将文章主体与 `style`、`colors` 一起传给配图流程。封面取 `cover`，文内图取 `inline`。颜色分别用于背景、主体、辅助面和点睛。命令只输出建议，不调用生图服务。

## 维护主题与配色

按[新主题与配色工作流](docs/新主题与配色工作流.md)完成结构、同文试排、确认及登记。从仓库根目录运行以下检查。

```sh
python3 scripts/build_palette_mixer.py
python3 scripts/check_theme_library.py
python3 -m unittest discover -s tests -v
```

## 项目内容

| 路径 | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) | 选主题、排正文和交付规则 |
| [references/](references/) | 主题索引、组件库、配色和文章配方 |
| [docs/](docs/) | 文章排版与主题配色规范 |
| [assets/](assets/) | Skill 使用的正文骨架和复制页模板 |
| [scripts/](scripts/) | 正文校验、主题库检查、试配页重建和离线复制页生成 |
| [tests/](tests/) | 校验与复制流程的回归测试和样例 |
| [article-style-demo/](article-style-demo/) | 可直接打开的静态演示、样稿和演示图片 |

上述项目文件和演示资源纳入版本管理。本机配置、知识库、缓存、凭据及临时输出由 [Git 忽略规则](.gitignore)排除。许可证见 [LICENSE](LICENSE)。
