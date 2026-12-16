---
name: jk-article-style
description: 把已有中文文章排成微信公众号内联正文、本地 HTML 预览或一键复制页。用于独立选版式和配色、给配图 Skill 或流程提供风格与用色建议、同文多版对照、推荐或新增主题与配色、查看组件样张，以及调整字号、段落和关键词强调。
---

# JK 文章排版

- **分别选版式和配色。** 从[主题索引](references/theme-index.md)选版式，从[配色库](references/palette-library.md)选颜色。用户未指定版式时按读者任务推荐。显式配色优先，省略时沿用该版式原来的默认配色。只指定配色时，按来稿或已有上下文选版式。历史名隐含的配色先按[颜色记录](references/palette-library.json)解析，再应用用户明确指定的颜色。示例「用一图细读排，配葡萄紫粉」。
- **讲清一个对象。** [瑞士风格排版](references/theme-subject-dossier.md)也叫「瑞士平面风」。题名、主图和图注左齐，每项特征紧跟一个实例。默认配北欧钴黄，黑白摄影配红色标记可用「瑞士风格排版 × 铅黑朱红」。多个对象并列选读可用[主题图鉴](references/theme-topic-atlas.md)。
- **按阅读任务选地域版式。** 随笔用[日式留白册页](references/theme-still-folio.md)，展品导览用[中式花窗展签](references/theme-lattice-label.md)，术语讲解用[北欧几何词典](references/theme-form-lexicon.md)，行程记录用[地中海拱窗路书](references/theme-arch-route.md)。保留「留白册页、花窗展签、几何词典、拱窗路书」四个简称。[地域美学图册](article-style-demo/regional-studies/index.html)可查看取材和配图示例。
- **选定后输出配图建议。** 版式、配色确定或变更后，在正文外附一段简短的「配图建议」。有后续配图 Skill 或流程时，将同一份定义放入其任务输入，按原稿补充主体和用途。用 `python3 scripts/illustration_brief.py --layout "版式名" --palette "配色名"` 输出 JSON，未指定配色时省略 `--palette`。同文多版逐组对应。用户只要正文时保持正文纯净。
- **配图定义。** 版式给出画法与质感 `style`、封面构图与留白 `cover`、文内图节奏 `inline`。配色按最终选择给出 `colors` 里的背景 `paper`、主体 `main`、浅色辅助面 `surface`、小面积点睛 `accent` 的 HEX。自定义配色或无法运行脚本时，查[配图定义](references/illustration-guides.json)，按实际用色填写，避免带入原配。原稿已有图片保持原样。建议用于指导新图，选版本身不触发生图或上传。
- **选型样张。** [画廊](article-style-demo/index.html)查看原配，[统一预览](article-style-demo/all-theme-preview.html)比较组件和同篇文章，[独立试配 Demo](article-style-demo/layout-palette-mixer/index.html)左栏展示默认，右栏应用所选配色。接到用户自己的来稿时，从该原稿排版。
- **图记与书评。** 「图记」按[共享骨架](references/theme-photo-notes.md)组织图文，再选叶光或雾蓝配色。只指定「图记」时用叶光，两个旧主题名直接选中各自配色。「云白书页」和「暖棕副刊」的书评使用[共用配方](references/book-review-recipe.md)，再套用各自的排版组件。
- **排正文。** 读取所选版式的组件库和[文章排版规范](docs/公众号文章排版规范.md)。先识别原稿元素，再用配方匹配同语义组件。版式缺合适组件时，按[通用映射](docs/公众号文章排版规范.md#9-markdown-映射基线)排出原稿结构。保留原文措辞、顺序、标题、署名、来源及图文关系。标准版式使用 677px 版心上限、17px 正文和该版式指定行高。用户选「云白书页」时使用其[设计规范](references/cloud-white-page.md)、[公众号正文骨架](assets/cloud-white-page.fragment.html)和原有 18px 正文规格。
- **应用配色。** 默认搭配按版式组件原有色值输出。另选配色时，按[配色字段](references/palette-library.md#配色字段如何落到版式)逐个映射页面、正文、标题、图注、章线、浅卡、摘句和关键词。沿用所选版式的组件形状、顺序、字号和间距。逐一核对文字与实际底色的对比度，根据明暗使用深字或反白。用户给出库外颜色时按同样的角色做本次试排。
- **写清新版式的理论来源。** 从试排到入库，在版式说明和选型 Demo 的正文外写明[理论来源与风格特点](docs/主题与配色设计规范.md#理论来源与风格特点)。注明借鉴的流派、设计原则或编辑传统，举出可观察的特征，说明它们如何影响标题、图文顺序和阅读节奏。配色取材单列，换色时保留版式说明。
- **清理参考信息。** 主题样张、正文预览、公众号正文和正文复制内容中移除设计参考、配图建议及制作注释。文章里的出处、署名或参考文献按用户原稿保留，相关组件只在原稿提供对应内容时启用。
- **做强调。** 同一篇的行内浅底关键词统一使用所选配色的 `keyword` 和 `keywordInk`，搭配 700 字重。普通重点用纯粗体。引文、提醒或结论按配方使用容器或题签。关键词使用浅底或纯粗体，深底使用与实际背景对比充分的文字色。
- **核对后交付。** 输出单根内联 section，保留所有文字的 leaf。先跑 `python3 scripts/validate_gzh_html.py 正文.html`，再按[渲染验收](docs/公众号文章排版规范.md#渲染验收)检查多行行高、普通段距、长标题断行与深色可读性。统一沿用现有字号、行高和图文间距。需要保存公众号草稿或发布时按目标项目流程和当前授权执行。
- **一键复制。** 用户需要手动粘贴时，用 `python3 scripts/build_copy_page.py 正文.html 复制页.html --title 文章名` 将校验后的正文包成离线复制页。复制目标是单根正文 section。工具栏、样张说明和色板放在正文之外。可参考[叶光图记复制页](article-style-demo/leaflight-photo-notes-copy.html)。
- **同文多版。** 比较版式、配色或默认搭配时，先固定同一份原稿，再生成完整正文并逐版核对。交互试配左栏保留默认，右栏显示当前配色，两栏使用相同手机宽度。换版式时两栏同步，已显式选择的配色继续用于右栏。调整排版参数时逐项对照，记录旧值、新值、影响段落和截图。按[同文多版交付](docs/公众号文章排版规范.md#同文多版交付)提供正文及对照预览。

- **新增版式或配色。** 按[新主题与配色工作流](docs/新主题与配色工作流.md)确定范围。先做组件样张和同文试排，确认后同步组件库、主题索引、配色库和预览。更新登记后运行 `python3 scripts/build_palette_mixer.py` 和 `python3 scripts/check_theme_library.py`。设计属性见[主题与配色设计规范](docs/主题与配色设计规范.md)。
