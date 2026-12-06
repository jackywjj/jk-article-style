# 版式与配色库

[主题索引](theme-index.md)提供版式和默认搭配，[颜色记录](palette-library.json)提供 24 款配色的实际色值、版式默认配色 ID 和历史别名。[同文试配 Demo](../article-style-demo/layout-palette-mixer/index.html)用左栏保留默认搭配，右栏应用所选配色。

## 选择顺序

1. 先确定版式。沿用来稿已选版式，或按主题索引根据阅读任务选择。
2. 用户显式指定配色时，在配色库中按名称或 ID 取值。用户只指定配色时，仍按来稿选择版式。
3. 配色省略时使用当前版式的 `layoutDefaults`。历史别名「叶光图记」和「雾蓝图记」还原为指定配色的图记，用户另行指定配色时以显式选择优先。
4. 「主题图鉴 × 薄荷青柠」「一图细读 × 葡萄紫粉」「图记 × 奶油鼠尾草」都是可直接调用的组合。

## 配色字段如何落到版式

| 字段 | 落点 |
| --- | --- |
| `paper` / `ink` | 正文根容器和大面积阅读面。 |
| `heading` / `caption` | 主标题、章题和图注。图注用自己的前景色或有对比的弱信息色。 |
| `main` / `surface` | 章线、主色块、浅卡和表头。沿用原版式的着色范围。 |
| `accent` / `quoteLine` / `quote` | 题签、提示边、摘句边和摘句底。 |
| `rule` | 分隔线、图注下边和连续观察导线。 |
| `keyword` / `keywordInk` | 统一的行内关键词浅底及文字色。 |
| `strong` / `inverse` / `paleInk` | 深色容器底色、反白或浅卡上的深字。根据前景和实际容器底色校验。 |

用目标配色替换对应角色的颜色。保持标题层级、文字、图片、组序、版心、字距、边线宽度和圆角。图注、关键词及反白都按实际背景核对，普通文字至少 4.5∶1。自定义新配色可按这张表做单次预览，通过确认流程后再登记。

## 附件入库配色

| 配色 | ID | 主色 | 页面底 | 点睛色 | 用途 |
| --- | --- | --- | --- | --- | --- |
| 晴空柠檬 | `sky-lemon` | `#91D1F0` | `#FFFDED` | `#FBEC7F` | 主题图鉴的默认配色，蓝做目录和章线，柠檬黄做短边。 |
| 薄荷青柠 | `mint-lime` | `#A5E3BA` | `#F7FCF6` | `#EAF784` | 适合主题图鉴，薄荷铺浅底，青柠点亮目录。 |
| 葡萄紫粉 | `lilac` | `#AF97CD` | `#FFFAF6` | `#F2C1D2` | 适合一图细读，淡紫导线串观察，粉色用在摘句附近。 |
| 钴蓝花火 | `party` | `#6198EE` | `#FCF9EF` | `#F096AD` | 配色示范的默认配色，钴蓝做封面主色，亮粉和橙色分开承担题签与短线。 |
| 西柚日光 | `warm` | `#EF8B6F` | `#FFFBF2` | `#F1B366` | 适合展示红橙黄的暖色递进，明黄收在辅助分隔。 |
| 蜜桃橘光 | `peach` | `#EEACAC` | `#FEFEF1` | `#F0A568` | 适合展示柔暖配色，桃粉做主色，橘色标记重点。 |
| 奶油鼠尾草 | `sage` | `#B4B99E` | `#FAF6EB` | `#F8DD9D` | 适合图记的室内与静物题材，纸底偏暖，灰绿作图签，奶油黄用于细节。 |

## 原有配色

| 配色 | ID | 主色 | 页面底 | 点睛色 |
| --- | --- | --- | --- | --- |
| 云白书页 | `theme-cloud-white-page` | `#455447` | `#F0EEE9` | `#885739` |
| 暖棕副刊 | `theme-mocha-edition` | `#69483B` | `#FFFFFF` | `#A84034` |
| 墨笺小集 | `theme-ink-annotations` | `#2F463A` | `#FFFFFF` | `#9D442A` |
| 海岸蓝橙 | `theme-close-reading` | `#3673B5` | `#FFF8EE` | `#EE8D50` |
| 图记 · 叶光 | `theme-leaflight-photo-notes` | `#054204` | `#FFFFFF` | `#79B425` |
| 图记 · 雾蓝 | `theme-mist-photo-notes` | `#375C62` | `#FFFFFF` | `#735949` |
| 蓝线观察报告 | `theme-classic-blue-report` | `#173E68` | `#FFFFFF` | `#805900` |
| 紫刊论场 | `theme-violet-debate` | `#4D3774` | `#FFFFFF` | `#A2452D` |
| 铜青双案 | `theme-copper-compare` | `#164E53` | `#FFFFFF` | `#A94729` |
| 新绿操作手册 | `theme-greenery-handbook` | `#36562B` | `#FFFFFF` | `#5E4A96` |
| 柠石图解 | `theme-lemon-diagram` | `#EDBE24` | `#FFFFFF` | `#786200` |
| 石墨问答索引 | `theme-graphite-faq` | `#525560` | `#FFFFFF` | `#994628` |
| 紫藤专题地图 | `theme-wisteria-map` | `#3D336B` | `#FFFFFF` | `#356453` |
| 朱线简报 | `theme-vermilion-brief` | `#B52E48` | `#FFFFFF` | `#8D2337` |
| 晴橙行动帖 | `theme-sunny-action` | `#6F341C` | `#FFFFFF` | `#B04412` |
| 桃黄便笺 | `theme-peach-memo` | `#7A3F58` | `#FFFFFF` | `#9C4E2D` |
| 夜紫运行志 | `theme-night-runbook` | `#C0B5F4` | `#181524` | `#CCE376` |
