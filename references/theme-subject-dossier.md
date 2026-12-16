# 瑞士风格排版 · 北欧钴黄

版式 `theme-subject-dossier` · 别名「瑞士平面风」 · 默认配色 `nordic-cobalt` · [完整组件样张](../article-style-demo/theme-previews/theme-subject-dossier.html) · [版式与配色试配](../article-style-demo/layout-palette-mixer/index.html)

### 理论来源与风格特点

**理论来源**　主要借鉴[瑞士联邦外交部所述的瑞士平面设计传统](https://www.aboutswitzerland.eda.admin.ch/en/swiss-style-forever-the-story-of-a-graphic-design-tradition)，用网格安排图文，用无衬线字的大小和粗细区分层级。题头的直角色块另借鉴[纽约现代艺术博物馆介绍的风格派](https://www.moma.org/collection/terms/de-stijl)。《Graphic Design Visual Style Atlas》中的《瑞士风格》（参考图 5）让标题、照片与说明沿共同边线排列。《风格派》（参考图 3）用粗直线分开大小不同的矩形。

**手机上的排法**　题名、主图和图注共用左边线，读者先定位对象。主标题与图注分别用 24px 和 13px，扫读时一眼就能分清题名与说明。章首短粗线接长细线，提醒读者接下来要看另一项特征。手机上舍去海报的通栏网格线、多栏拼贴与图文叠压，纵向逐条展开。短特征与实例左右对读，长说明另起整行。这套从全貌到特征、再回看辨认依据的顺序是本项目的文章设计。

**使用边界**　适合一篇讲清一种设计风格、一件产品或一个概念。多个等权对象供读者选看时用[主题图鉴](theme-topic-atlas.md)，逐个查询术语时用[北欧几何词典](theme-form-lexicon.md)，按同一幅图的位置看细节时用[一图细读](theme-close-reading.md)。以上说明留在选型环节，正文只保留原稿已有的内容与出处。

## 1. 设计变量速查表

默认复用北欧钴黄。取色来自家具海报里的钴蓝墙、明黄灯与红绿几何块。屏幕上用钴蓝画章线，明黄标出实例，红色标在引文左侧，森绿托住反白字。想贴近《瑞士风格》（参考图 5）的黑白摄影和朱红标记，可选[铅黑朱红](palette-library.md#平面设计配色)。换色保留图文对齐、字级和特征与实例的对应关系。

| 项目 | 值 | 配色字段 |
| --- | --- | --- |
| 主色 | `#0352AE` | `main` |
| 浅底 | `#E0ECF8` | `surface` |
| 点睛色 | `#F2C712` | `accent` |
| 页面底色 | `#FBF8EF` | `paper` |
| 正文色 | `#201F1C` | `ink` |
| 标题色 | `#101112` | `heading` |
| 图注与辅文色 | `#54524B` | `caption` |
| 分隔线 | `#CECABB` | `rule` |
| 引文底色 | `#F7EDD0` | `quote` |
| 引文线色 | `#D72A19` | `quoteLine` |
| 实底 | `#076741` | `strong` |
| 反白字 | `#FFFCEF` | `inverse` |
| 浅卡文字 | `#1D2A30` | `paleInk` |
| 关键词浅底 | `#FAE38A` | `keyword` |
| 浅底关键词文字 | `#202116` | `keywordInk` |

| 项目 | 规格 |
| --- | --- |
| 版心 | 上限 677px，内距上 22px、左右 20px、下 30px，正文左齐 |
| 正文 | 17px，行高 1.8，字距 0.5px，普通段后 18px |
| 正文字体 | `-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif` |
| 图注与代码 | 图注和署名 13px，行高 1.65。独立代码 14px，行内代码随所在段落，均用 `Consolas,Menlo,monospace` |
| 题头 | 左侧 72% 放题名，右侧 28% 放直角色块。主标题 24px／900，外文副题 18px／800 |
| 章题 | 20px／850，上方分隔线前留 26px，线与标题间隔 7px，题后 12px。段内小题 18px／800 |
| 对齐与留白 | 短特征占 35%，实例占 65%，组后 13px。图片前 14px，图注上留 7px，图文组后 18px |
| 形态与明暗 | 直角，无阴影、无渐变。以浅纸面为主，摘句和表头局部反白。装饰失效时仍按原稿顺序阅读 |
| 技法与气质 | 左轴对齐、正交分区、图下索引。利落、紧凑、层次分明 |
| 适用范围 | 设计风格介绍、产品解析、概念科普。建议 600–1,800 字，按原稿篇幅调整 |

原配与两款试配的文字对比度按 sRGB 计算，表内数字为比值。正文与小字至少 4.5∶1，大标题至少 3∶1。

| 配色 | 正文 | 纸面标题 | 图注 | 反白 | 浅卡 | 引文 | 关键词 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 北欧钴黄 | 15.52 | 17.80 | 7.36 | 6.75 | 12.29 | 12.61 | 12.72 |
| 铅黑朱红 | 14.75 | 17.35 | 6.66 | 15.72 | 13.07 | 13.08 | 11.92 |
| 陶褐夜色 | 12.98 | 13.86 | 9.09 | 10.18 | 10.63 | 11.57 | 9.54 |

按[配色字段](palette-library.md#配色字段如何落到版式)替换前景与底色。浅卡和引文用 `paleInk`，实底用 `inverse`，行内浅底关键词统一用 `keyword` 和 `keywordInk`。换色后复查副题主色与页面底的对比，不足时用可读的标题色。微信深色转换另在客户端核对。

## 2. 组件 HTML

按原稿替换双花括号内的字段，分别转义文字和属性。原稿缺项时删去对应标签与空容器。题头、醒目图版、反白摘句、关键指标和结尾等强锚点全篇合计最多 5 处。

### 档案号与双语题名

篇首一次。保留题名和原有身份信息，副题、栏目、期号逐项可省。长题可去掉右侧色块，把文字区改为全宽。无标题时从原文首块开始。

```html
<section style="font-size:0;line-height:0;letter-spacing:0;border-top:3px solid #101112;padding:13px 0 12px;"><section style="display:inline-block;vertical-align:top;width:72%;"><h2 style="margin:0;font-size:24px;line-height:1.35;color:#101112;font-weight:900;letter-spacing:0;text-wrap:balance;"><span leaf="">{{主标题}}</span></h2><p style="margin:0;font-size:18px;font-weight:800;line-height:1.4;color:#0352AE;"><span leaf="">{{外文副题}}</span></p></section><section style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;vertical-align:top;width:28%;"><span leaf="" style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;box-sizing:border-box;vertical-align:top;width:72%;height:46px;background-color:#D72A19;"><br></span><span leaf="" style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;box-sizing:border-box;vertical-align:top;width:28%;height:46px;background-color:#F2C712;"><br></span><span leaf="" style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;box-sizing:border-box;vertical-align:top;width:100%;height:19px;background-color:#0352AE;"><br></span></section></section><p style="margin:0;font-size:13px;line-height:1.65;color:#54524B;letter-spacing:1px;font-weight:600;padding:7px 0;border-top:1px solid #CECABB;"><span leaf="">{{栏目与身份信息}}</span></p>
```

### 观察导语

按原位置排一次导语或摘要。原稿直接入题时省略。

```html
<p style="margin:0;font-weight:600;padding:7px 0 15px;"><span leaf="">{{导语原文}}</span></p>
```

### 静态插图与图注

每幅图独立一组，图片和 GIF 保留原地址及对应说明。仅原稿开头的主图用于开场，正文图留在原处。无图注删图注行，缺图保留相关文字并在交付说明中标明位置。

```html
<section data-jk-role="figure" style="margin:14px 0 18px;"><section style="font-size:0;line-height:0;letter-spacing:0;"><span leaf=""><img src="{{原图地址}}" alt="{{图片说明}}" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span></section><p data-jk-role="caption" style="margin:0;font-size:13px;line-height:1.65;color:#54524B;padding:7px 0 8px;border-bottom:1px solid #101112;"><span leaf="">{{图注与出处}}</span></p></section>
```

### 图下三项索引

仅在原稿已有三项并列短词时使用一次。若三项已写在图注中，只在图注内加粗对应短词，避免复排。词长或数量不合适时改用步骤序列。

```html
<section style="font-size:0;line-height:0;letter-spacing:0;margin-top:13px;"><span leaf="" style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;box-sizing:border-box;vertical-align:top;width:33%;height:5px;background-color:#0352AE;"><br></span><span leaf="" style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;box-sizing:border-box;vertical-align:top;width:33%;height:5px;background-color:#F2C712;"><br></span><span leaf="" style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;box-sizing:border-box;vertical-align:top;width:34%;height:5px;background-color:#D72A19;"><br></span><span leaf="" style="display:inline-block;width:33%;font-size:15px;font-weight:800;line-height:2;color:#101112;">{{短词一}}</span><span leaf="" style="display:inline-block;width:33%;font-size:15px;font-weight:800;line-height:2;color:#101112;">{{短词二}}</span><span leaf="" style="display:inline-block;width:33%;font-size:15px;font-weight:800;line-height:2;color:#101112;">{{短词三}}</span></section>
```

### 分区章题

每章一次。保留原有编号，章首已有粗细分隔线，无需再加节间短线。

```html
<section style="font-size:0;line-height:0;letter-spacing:0;margin:26px 0 7px;"><span leaf="" style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;box-sizing:border-box;vertical-align:top;width:18%;height:5px;background-color:#0352AE;"><br></span><span leaf="" style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;box-sizing:border-box;vertical-align:top;width:82%;height:1px;background-color:#101112;"><br></span></section><h3 style="margin:0;font-weight:850;font-size:20px;line-height:1.45;color:#101112;margin-bottom:12px;text-wrap:balance;"><span leaf="">{{章节标题}}</span></h3>
```

### 段内小题

按原文层级放在对应段落前。只有一句说明时直接排连续正文。

```html
<section style="margin-top:22px;"><p style="margin:0;font-size:18px;font-weight:800;line-height:1.5;color:#101112;border-left:6px solid #0352AE;padding-left:9px;margin-bottom:10px;"><span leaf="">{{段内小题}}</span></p></section>
```

### 连续正文

每段一份。普通论述和缺少专用字段的说明优先用此项。

```html
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.8;margin-bottom:18px;"><span leaf="">{{正文段落}}</span></p>
```

### 普通重点

一般强调只加字重，范围与原稿一致。前文或后文为空时去掉相应的叶子。

```html
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.8;margin-bottom:18px;"><span leaf="">{{前文}}</span><span leaf="" style="font-weight:700;">{{强调原文}}</span><span leaf="">{{后文}}</span></p>
```

### 浅底关键词

用于少量有辨认价值的关键词。通常选 1–3 处，同文各版保留相同位置，前后文按需省略。

```html
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.8;margin-bottom:18px;"><span leaf="">{{前文}}</span><span leaf="" style="font-weight:700;background-color:#FAE38A;color:#202116;padding:1px 2px;">{{关键词}}</span><span leaf="">{{后文}}</span></p>
```

### 特征与实例

每条特征配一项原稿中的具体证据。相邻条目可把左侧 4px 上边从主色依次换成点睛色、引文线色。字段长时改用对照观察，只有说明时按连续正文排。

```html
<section style="font-size:0;line-height:0;letter-spacing:0;margin-bottom:13px;"><p style="margin:0;display:inline-block;box-sizing:border-box;vertical-align:top;font-size:17px;line-height:1.8;width:35%;font-weight:800;border-top:4px solid #0352AE;padding:5px 4px 0 0;color:#101112;"><span leaf="">{{特征短名}}</span></p><p style="margin:0;display:inline-block;box-sizing:border-box;vertical-align:top;font-size:17px;line-height:1.8;width:65%;border-top:1px solid #CECABB;padding:8px 0 0 8px;letter-spacing:0.5px;"><span leaf="">{{实例或证据}}</span></p></section>
```

### 对照观察

长特征与例证上下排。比较两项时按原稿分别排一组并保留基准。缺少比较条件时只排实际说明。

```html
<section style="margin-bottom:16px;padding:9px 0 0 12px;border-left:4px solid #F2C712;border-top:1px solid #CECABB;"><p style="margin:0;font-size:17px;line-height:1.6;font-weight:800;color:#101112;"><span leaf="">{{观察项与条件}}</span></p><p style="margin:0;margin-top:4px;"><span leaf="">{{观察结果}}</span></p></section>
```

### 短引与署名

原稿的题记、引文各在原位置排一次。缺出处省略末行，作者自己的说明按连续正文排。

```html
<section data-jk-role="quote" style="padding:12px 16px;background-color:#F7EDD0;color:#1D2A30;border-left:5px solid #D72A19;"><p style="margin:0;font-weight:650;"><span leaf="">{{引文原文}}</span></p><p style="margin:0;font-size:13px;line-height:1.65;margin-top:6px;"><span leaf="">{{原稿出处}}</span></p></section>
```

### 摘句与转场

原稿有独立的过渡句时使用。短文建议至多一次，不重复摘取正文中的句子。

```html
<p style="margin:0;padding:16px 12px;background-color:#076741;color:#FFFCEF;font-size:19px;font-weight:800;border-left:7px solid #F2C712;"><span leaf="">{{摘句原文}}</span></p>
```

### 提示

每条提示一组。警示可把上边换成引文线色，用原文标签说明含义。无标签时只排提示原文。

```html
<section style="margin-top:16px;"><section style="padding:13px 15px;color:#1D2A30;border-top:4px solid #F2C712;background-color:#F7EDD0;"><p style="margin:0;font-weight:800;font-size:15px;margin-bottom:5px;"><span leaf="">{{原有标签}}</span></p><p style="margin:0;"><span leaf="">{{提示原文}}</span></p></section></section>
```

### 步骤序列

每项重复一个段落，保留顺序与完成状态。有序号、项目符号或勾选框时去掉装饰方块。

```html
<section data-jk-role="list"><p style="margin:0;border-top:1px solid #CECABB;padding:9px 0;"><span leaf="" style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;box-sizing:border-box;vertical-align:top;width:8px;height:8px;background-color:#0352AE;margin:11px 10px 0 0;"><br></span><span leaf="">{{原序号或任务状态及内容}}</span></p></section>
```

### 流程总览

已有简短流程时在原位置排一行。多步长说明改用步骤序列，无总览时省略。

```html
<p style="margin:0;margin:16px 0;font-size:15px;font-weight:700;"><span leaf="">{{流程原文}}</span></p>
```

### 问答

一问一答一组，保留原问答标识。只有设问时按原意用段内小题或连续正文。

```html
<section style="margin-bottom:16px;padding:9px 0 0 12px;border-left:4px solid #F2C712;border-top:1px solid #CECABB;"><p style="margin:0;font-size:17px;line-height:1.6;font-weight:800;color:#101112;"><span leaf="">{{问题原文}}</span></p><p style="margin:0;margin-top:4px;"><span leaf="">{{答案原文}}</span></p></section>
```

### 量化指标

每项数值与单位保持相邻，基准和适用条件照录。多项同口径数字可改用参数对照表。

```html
<section style="border-left:5px solid #0352AE;padding-left:11px;"><p style="margin:0;font-size:24px;font-weight:850;line-height:1.3;color:#101112;"><span leaf="">{{数值与单位}}</span></p><p style="margin:0;font-size:13px;line-height:1.65;color:#54524B;margin:3px 0 9px;"><span leaf="">{{指标及条件}}</span></p></section>
```

### 参数对照表

仅用于有行列关系的数据，按原稿增减列并逐条重复表体行。宽表可拆成特征与实例，保留字段、单位和条件。

```html
<table style="border-collapse:collapse;table-layout:fixed;width:100%;"><thead><tr><th scope="col" style="font-size:14px;line-height:1.65;padding:8px 5px;letter-spacing:0;text-align:left;border-bottom:1px solid #CECABB;background-color:#076741;color:#FFFCEF;font-weight:700;"><span leaf="">{{字段名}}</span></th><th scope="col" style="font-size:14px;line-height:1.65;padding:8px 5px;letter-spacing:0;text-align:left;border-bottom:1px solid #CECABB;background-color:#076741;color:#FFFCEF;font-weight:700;"><span leaf="">{{对象甲}}</span></th><th scope="col" style="font-size:14px;line-height:1.65;padding:8px 5px;letter-spacing:0;text-align:left;border-bottom:1px solid #CECABB;background-color:#076741;color:#FFFCEF;font-weight:700;"><span leaf="">{{对象乙}}</span></th></tr></thead><tbody><tr><td style="font-size:14px;line-height:1.65;padding:8px 5px;letter-spacing:0;text-align:left;border-bottom:1px solid #CECABB;color:#201F1C;"><span leaf="">{{项目}}</span></td><td style="font-size:14px;line-height:1.65;padding:8px 5px;letter-spacing:0;text-align:left;border-bottom:1px solid #CECABB;color:#201F1C;"><span leaf="">{{甲值及单位}}</span></td><td style="font-size:14px;line-height:1.65;padding:8px 5px;letter-spacing:0;text-align:left;border-bottom:1px solid #CECABB;color:#201F1C;"><span leaf="">{{乙值及单位}}</span></td></tr></tbody></table>
```

### 口径小注

紧跟对应指标或表格，照录统计时段、样本和来源。缺项直接省略。

```html
<p style="margin:0;font-size:13px;line-height:1.65;color:#54524B;margin:8px 0 18px;"><span leaf="">{{统计口径与来源}}</span></p>
```

### 行内代码

代码保留原字符，在所在段落内用等宽叶子替换对应文字。前后文按需省略。

```html
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.8;margin-bottom:18px;"><span leaf="">{{前文}}</span><span leaf="" style="font-family:Consolas,Menlo,monospace;color:#1D2A30;background-color:#E0ECF8;padding:1px 3px;">{{行内代码}}</span><span leaf="">{{后文}}</span></p>
```

### 围栏代码

每行重复一个段落，原代码字符转义后放入等宽叶子。缩进用全角空格展示，空行用 `<span leaf=""><br></span>`。

```html
<section style="padding:12px 14px;color:#1D2A30;background-color:#E0ECF8;line-height:1.65;"><p style="margin:0;"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;">{{一行代码}}</span></p></section>
```

### 节间短线

仅用于原稿明确的转场。相邻已有分区章题或结尾色条时合并分隔。

```html
<section style="margin:22px 0;"><section style="font-size:0;line-height:0;letter-spacing:0;"><span leaf="" style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;box-sizing:border-box;vertical-align:top;width:52%;height:4px;background-color:#0352AE;"><br></span><span leaf="" style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;box-sizing:border-box;vertical-align:top;width:15%;height:4px;background-color:#F2C712;"><br></span><span leaf="" style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;box-sizing:border-box;vertical-align:top;width:33%;height:4px;background-color:#D72A19;"><br></span></section></section>
```

### 识别要点回看

篇末最多一次。只排原稿的辨认要点、结论或回看问题，叙述自然结束时保持普通段落。

```html
<section style="margin:8px 0 14px;"><section style="font-size:0;line-height:0;letter-spacing:0;"><span leaf="" style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;box-sizing:border-box;vertical-align:top;width:52%;height:6px;background-color:#0352AE;"><br></span><span leaf="" style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;box-sizing:border-box;vertical-align:top;width:15%;height:6px;background-color:#F2C712;"><br></span><span leaf="" style="font-size:0;line-height:0;letter-spacing:0;display:inline-block;box-sizing:border-box;vertical-align:top;width:33%;height:6px;background-color:#D72A19;"><br></span></section><p style="margin:0;padding:12px 14px;font-weight:650;color:#1D2A30;background-color:#E0ECF8;"><span leaf="">{{收束原文}}</span></p></section>
```

### 作者署名

按原稿保留署名、日期、资料出处或联系说明。尾部署名最多一组，无信息则省略。

```html
<p style="margin:0;font-size:13px;line-height:1.65;color:#54524B;border-top:1px solid #CECABB;padding-top:9px;"><span leaf="">{{作者与原有资料}}</span></p>
```

## 3. 文章骨架

档案号与双语题名 → 观察导语 → 静态插图与图注 → 图下三项索引 → 分区章题 → 特征与实例 → 对照观察 → 识别要点回看 → 作者署名

按原稿认出各块的角色，保留标题、导语、署名、图片和说明的先后。仅当原稿开篇已有主图时，才把它放进开篇。主图在中段时，读者先从题名和导语认识对象。没有图或索引就直接进入正文，长篇可在章题下反复使用特征与实例。跨图找证据时，图注紧跟各自的原图。收束句缺失时以原末段结束。

下面的单根版心中，用选定组件替换示例正文段。保留每组对应的原图、原文和真实出处。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:22px 20px 30px;background-color:#FBF8EF;color:#201F1C;text-align:left;font:400 17px/1.8 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;letter-spacing:0.5px;overflow-wrap:break-word;">
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.8;margin-bottom:18px;"><span leaf="">{{正文段落}}</span></p>
</section>
```

## 4. 文章类型 → 组件配方表

| 文章类型 | 主力组件与顺序 | 频次、可选项和省略条件 |
| --- | --- | --- |
| 设计风格介绍 | 档案号与双语题名 → 静态插图与图注 → 图下三项索引 → 特征与实例 → 识别要点回看 | 一种风格一篇，特征逐项对应图中可见证据。外文、年代、人物和作品只用原稿资料。没有三项短词省略索引 |
| 产品解析 | 观察导语 → 静态插图与图注 → 特征与实例 → 参数对照表 → 口径小注 | 每个功能配一个已有场景或观察。单值用量化指标，无数据省略表格和小注。原稿有例外或问题时在相应位置用提示或问答 |
| 概念科普 | 分区章题 → 连续正文 → 特征与实例 → 对照观察 → 识别要点回看 | 每个特征配一项证据。原稿提供反例时紧随对应条件排一次。公式、代码、演示按原位置排，无总结时保留末段 |

## 5. Markdown → 组件映射表

| 原稿元素 | 使用组件 | 字段与缺项处理 |
| --- | --- | --- |
| `#` / title | 档案号与双语题名 | 主标题照录，副题和身份信息可省。无题直接从首块开始 |
| `##` / `###` | 分区章题、段内小题 | 按原文层级与编号逐项排 |
| 普通正文 | 连续正文 | 每段一个 p，段后 18px |
| 导语 / 摘要 | 观察导语 | 仅用原稿开篇已有内容，普通首段按正文排 |
| 关键词索引 | 图下三项索引 | 三项短词对应后文。图注已有的词不重复，长列表改用步骤序列 |
| 特征 / 实例 / 反例 | 特征与实例、对照观察 | 短名与证据并读，长条目上下排。缺少证据时只排原文 |
| 题记 / 引文 | 短引与署名 | 引文范围、标点和原出处保持不变，无署名删末行 |
| 加粗 / 下划线 / 高亮 | 普通重点、浅底关键词 | 一般强调用纯粗体，关键词下划线改为统一浅底加粗 |
| 图片 / GIF / 图注 | 静态插图与图注 | 保持位置和对应关系，缺注删注，缺图报告位置 |
| 提示 / 警示 / 问答 | 提示、问答 | 原有条件和标签逐项对应。孤立设问可按连续正文排 |
| 有序 / 无序 / 任务清单 / 流程 | 步骤序列、流程总览 | 保留原序号、顺序及完成状态，缺总览不另写 |
| 数值 / 表格 / 口径 | 量化指标、参数对照表、口径小注 | 表头、单位与样本保持对应。无可比数据用逐项说明 |
| 行内代码 | 行内代码 | 保留字符，等宽文字与原句同字号 |
| 代码围栏 | 围栏代码 | 逐行排，保留缩进语义和空行 |
| 分隔线 / 独立过渡句 | 节间短线、摘句与转场 | 只在原有位置使用，避免重复强调 |
| 链接文本 / 来源 | 连续正文或作者署名 | 保留原文链接名称、URL 和实际出处，按纯文本排 |
| 作者 / 日期 / 署名 | 作者署名 | 遵从原稿位置，缺字段直接省略 |
| 结尾 / 互动 | 识别要点回看或连续正文 | 已有结论、提问或行动信息按原文排，互动至多一组 |
