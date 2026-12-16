# 北欧几何词典 · 北欧钴黄

**风格来源与特点**　借北欧家具海报的几何拼块与设计词典的粗黑词头，用横线分隔条目。

先认词头，再找例图和辨认方法。末尾把容易混淆的词义放在一起读。

版式 `theme-form-lexicon` · 默认配色 `nordic-cobalt` · [完整组件样张](all-theme-preview.html?view=full#theme-form-lexicon) · [版式与配色试配](layout-palette-mixer.html)

## 1. 设计变量速查表

钴蓝承载索引号，浅蓝托提示和代码，明黄标词条侧线。红色参与几何拼色，森绿托住反白字。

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
| 版心 | 上限 677px，内距 24px 20px 30px，正文左齐 |
| 正文 | 17px，行高 1.8，字距 0.5px，段后 16px |
| 正文字体 | `-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif` |
| 辅文与代码 | 辅文 13px，`-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif`。代码 14px，`Consolas,Menlo,monospace` |
| 标题 | 主标题左齐 24px／900，外文 24px／900，眉题 13px，词号 17px，章题上加粗线。章题与单元标题 20px，段内小题 18px |
| 对齐 | 左齐，词号靠左，检索提示靠右，图注下加细线，成组释文用 5px 点睛色侧线 |
| 留白 | 单元题前 21px、题后 10px，图文组后 12px，章题前 24px、题后 13px |
| 形态 | 直角，圆形和扇形色块。无渐变、无阴影，圆角失效时保留图文次序 |
| 技法与气质 | 几何拼色，粗线分栏，词头索引。鲜明，紧凑，现代 |
| 适用范围 | 设计术语，科普专栏，双语教学。建议 600–2000 字，按原稿篇幅调整 |

原配与深底试配的文字对比度按 sRGB 计算，表内数字为比值。正文与小字至少 4.5∶1，大标题至少 3∶1。

| 配色 | 正文 | 纸面标题 | 图注 | 反白 | 浅卡 | 引文 | 关键词 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 北欧钴黄 | 15.52 | 17.80 | 7.36 | 6.75 | 12.29 | 12.61 | 12.72 |
| 陶褐夜色 | 12.98 | 13.86 | 9.09 | 10.18 | 10.63 | 11.57 | 9.54 |

换色按[配色字段](palette-library.md#配色字段如何落到版式)成对替换底色与文字。实底配 `inverse`，浅卡配 `paleInk`，关键词统一使用 `keyword` 和 `keywordInk`。词号用主色作底、页面底色作字，表头用实底反白。换色后按实际组合复查，微信深色转换另在客户端核对。

## 2. 组件 HTML

用原稿填入对应字段，交付时去掉双花括号。文字和属性分别转义。删去缺项及空容器。图片使用原图地址和对应说明，缺图时保留相关正文并在交付说明中标明位置。封面、反白摘句、醒目图版与实底结尾等强锚点全篇合计最多 5 处。

### 几何词头

篇首一次。缺外文标题、栏目、期号或导语就删对应字段及空容器。无标题从首段开始。

```html
<section style="display:flex;align-items:center;justify-content:space-between;border-bottom:2px solid #101112;padding:0 0 4px;"><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#101112;font-weight:750;letter-spacing:2px;"><span leaf="">{{栏目}}</span></p>
<p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#101112;font-weight:800;"><span leaf="">{{期号}}</span></p></section><section style="padding:13px 0 15px;"><p style="margin:0;font:900 24px/1.25 Helvetica,Arial,sans-serif;letter-spacing:-0.6px;color:#101112;"><span leaf="">{{外文标题}}</span></p>
<h2 style="margin:0;font:900 24px/1.32 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;letter-spacing:0;color:#101112;"><span leaf="">{{主标题}}</span></h2></section><section style="font-size:0;line-height:0;letter-spacing:0;"><section style="font-size:0;line-height:0;display:inline-block;vertical-align:top;background-color:#0352AE;width:23%;height:56px;border-radius:0 0 72px 0;"><span leaf=""><br></span></section><section style="font-size:0;line-height:0;display:inline-block;vertical-align:top;background-color:#D72A19;width:17%;height:56px;border-radius:50%;"><span leaf=""><br></span></section><section style="font-size:0;line-height:0;display:inline-block;vertical-align:top;background-color:#076741;width:20%;height:56px;border-radius:64px 0 0 0;"><span leaf=""><br></span></section><section style="font-size:0;line-height:0;display:inline-block;vertical-align:top;background-color:#F2C712;width:22%;height:56px;border-radius:0 68px 0 0;"><span leaf=""><br></span></section><section style="font-size:0;line-height:0;display:inline-block;vertical-align:top;background-color:#101112;width:18%;height:56px;border-radius:0 0 0 64px;"><span leaf=""><br></span></section></section><section style="padding-top:14px;"><p style="margin:0;font-weight:500;"><span leaf="">{{导语}}</span></p></section>
```

### 中外文对照

没有导语的短篇可独立起首。单语只保留原文对应的标题。

```html
<p style="margin:0;font:900 24px/1.25 Helvetica,Arial,sans-serif;letter-spacing:-0.6px;color:#101112;"><span leaf="">{{外文词头}}</span></p>
<h2 style="margin:0;font:900 24px/1.32 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;letter-spacing:0;color:#101112;"><span leaf="">{{中文词头}}</span></h2>
```

### 术语释义

单词专文可用作开篇。多词条已有索引号时只取释义行，缺定义保留原段。

```html
<p style="margin:0;font:900 24px/1.25 Helvetica,Arial,sans-serif;letter-spacing:-0.6px;color:#101112;"><span leaf="">{{外文词头}}</span></p>
<h2 style="margin:0;font:900 24px/1.32 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;letter-spacing:0;color:#101112;"><span leaf="">{{中文词头}}</span></h2>
<section style="margin-top:12px;"><section style="padding:7px 0;border-top:2px solid #101112;"><p style="margin:0;"><span leaf="" style="color:#101112;font-weight:800;">{{释义标签}}</span><span leaf="">　{{释义原文}}</span></p></section></section>
```

### 检索词目

有原始索引时在引言后逐行排，只有词名时用列表。

```html
<section style="padding:7px 0;border-top:2px solid #101112;"><p style="margin:0;"><span leaf="" style="color:#101112;font-weight:800;">{{词目甲}}</span><span leaf="">　{{线索甲}}</span></p></section><section style="padding:7px 0;border-top:2px solid #101112;"><p style="margin:0;"><span leaf="" style="color:#101112;font-weight:800;">{{词目乙}}</span><span leaf="">　{{线索乙}}</span></p></section><section style="padding:7px 0;border-top:2px solid #101112;"><p style="margin:0;"><span leaf="" style="color:#101112;font-weight:800;">{{词目丙}}</span><span leaf="">　{{线索丙}}</span></p></section>
```

### 条目与索引号

每个词目一组，缺索引号或检索提示删对应段。

```html
<section style="margin:21px 0 10px;"><section style="display:flex;align-items:center;justify-content:space-between;border-top:2px solid #101112;padding-top:7px;"><section style="display:flex;align-items:center;justify-content:space-between;"><p style="margin:0;background-color:#0352AE;color:#FBF8EF;font:800 17px/1.25 Helvetica,Arial,sans-serif;letter-spacing:0;padding:6px 9px;margin-right:9px;"><span leaf="">{{索引号}}</span></p>
<h3 style="margin:0;font-size:20px;line-height:1.5;color:#101112;font-weight:850;"><span leaf="">{{词目}}</span></h3></section><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-weight:650;color:#101112;"><span leaf="">{{分类或检索提示}}</span></p></section></section>
```

### 图例与辨认法

示例图与辨认方法对应。无辨认方法改用随图说明，缺图将方法保留为文字。

```html
<section style="margin-bottom:12px;"><section style="line-height:0;"><span leaf=""><img src="{{原图地址}}" alt="{{图片说明}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span></section><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#54524B;padding:6px 0 5px;border-bottom:1px solid #201F1C;"><span leaf="">{{图注}}</span></p>
<section style="padding:7px 0;border-top:2px solid #101112;"><p style="margin:0;"><span leaf="" style="color:#101112;font-weight:800;">{{辨认标签}}</span><span leaf="">　{{辨认方法}}</span></p></section></section>
```

### 易混词辨析

原文给出两个对象及其区分点时成组使用。只有一个对象用术语释义。

```html
<section style="padding:7px 0;border-top:2px solid #101112;"><p style="margin:0;"><span leaf="" style="color:#101112;font-weight:800;">{{词目甲}}</span><span leaf="">　{{特征甲}}</span></p></section><section style="padding:7px 0;border-top:2px solid #101112;"><p style="margin:0;"><span leaf="" style="color:#101112;font-weight:800;">{{词目乙}}</span><span leaf="">　{{特征乙}}</span></p></section>
```

### 反例提示

在原有反例位置出现，缺标签删首行。普通举例用正文。

```html
<section style="padding:12px 14px;background-color:#E0ECF8;color:#1D2A30;border-top:5px solid #F2C712;"><p style="margin:0;margin-bottom:5px;font-size:15px;font-weight:700;"><span leaf="">{{反例标签}}</span></p>
<p style="margin:0;"><span leaf="">{{反例原文}}</span></p></section>
```

### 相关词回看

末尾有延伸词或关联概念时用一次，缺词目省略整块。

```html
<section style="font-size:0;line-height:0;letter-spacing:0;"><section style="font-size:0;line-height:0;display:inline-block;vertical-align:top;background-color:#0352AE;width:23%;height:56px;border-radius:0 0 72px 0;"><span leaf=""><br></span></section><section style="font-size:0;line-height:0;display:inline-block;vertical-align:top;background-color:#D72A19;width:17%;height:56px;border-radius:50%;"><span leaf=""><br></span></section><section style="font-size:0;line-height:0;display:inline-block;vertical-align:top;background-color:#076741;width:20%;height:56px;border-radius:64px 0 0 0;"><span leaf=""><br></span></section><section style="font-size:0;line-height:0;display:inline-block;vertical-align:top;background-color:#F2C712;width:22%;height:56px;border-radius:0 68px 0 0;"><span leaf=""><br></span></section><section style="font-size:0;line-height:0;display:inline-block;vertical-align:top;background-color:#101112;width:18%;height:56px;border-radius:0 0 0 64px;"><span leaf=""><br></span></section></section><section style="margin-top:12px;"><section style="padding:7px 0;border-top:2px solid #101112;"><p style="margin:0;"><span leaf="" style="color:#101112;font-weight:800;">{{关联标签}}</span><span leaf="">　{{相关词目}}</span></p></section></section>
```

### 章题

每章一次。与编号小题同名时只排一次。

```html
<section style="margin:24px 0 13px;"><h3 style="margin:0;font-size:20px;line-height:1.4;font-weight:850;color:#101112;padding:8px 0 0;border-top:3px solid #101112;"><span leaf="">{{章节名}}</span></h3></section>
```

### 段内小题

跟随原稿层级独立成段。

```html
<p style="margin:0;font-size:18px;line-height:1.6;color:#0352AE;font-weight:650;padding-left:10px;border-left:5px solid #F2C712;"><span leaf="">{{段内小题}}</span></p>
```

### 连续正文

每段复制一个 p。同一词条的释文共用左侧竖线，普通段落直接放在版心内。

```html
<section style="border-left:5px solid #F2C712;padding:0 0 0 13px;"><p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.8;margin-bottom:16px;"><span leaf="">{{本段原文}}</span></p>
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.8;margin-bottom:16px;"><span leaf="">{{下段原文}}</span></p></section>
```

### 普通重点

将三个 leaf 放回所在段落，保留原有段距。

```html
<p style="margin:0;"><span leaf="">{{上文}}</span><span leaf="" style="font-weight:700;">{{重点}}</span><span leaf="">{{下文}}</span></p>
```

### 浅底关键词

有明确强调需要时用 1–3 处，通常每处 4–15 字。

```html
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.8;margin-bottom:16px;"><span leaf="">{{上文}}</span><span leaf="" style="font-weight:700;color:#202116;background-color:#FAE38A;padding:1px 2px;">{{关键词}}</span><span leaf="">{{下文}}</span></p>
```

### 反白摘句

只用于原稿独立摘句。无关键词时改为一整段反白文字，保留实底。

```html
<section style="padding:15px;background-color:#076741;color:#FFFCEF;border-top:6px solid #F2C712;"><p style="margin:0;"><span leaf="">{{摘句上文}}</span><span leaf="" style="font-weight:700;color:#202116;background-color:#FAE38A;padding:1px 2px;">{{关键词}}</span><span leaf="">{{摘句下文}}</span></p></section>
```

### 带出处的引语

保留原引号、引文范围和位置。无署名删末行，多段引文按原段数复制首段。

```html
<section data-jk-role="quote" style="border-left:7px solid #D72A19;color:#1D2A30;background-color:#F7EDD0;padding:13px 15px;"><p style="margin:0;font-size:17px;font-weight:700;"><span leaf="">{{引语原文}}</span></p>
<p style="margin:0;text-align:right;margin-top:6px;font-size:13px;"><span leaf="">{{出处或署名}}</span></p></section>
```

### 章间分隔

用于原文分隔或明确转场。相邻章题自带分隔时省去。

```html
<p style="margin:0;line-height:0;font-size:0;letter-spacing:0;"><span leaf="" style="display:inline-block;vertical-align:middle;width:56%;height:7px;line-height:0;font-size:0;background-color:#0352AE;"><br></span><span leaf="" style="display:inline-block;vertical-align:middle;width:26%;height:7px;line-height:0;font-size:0;background-color:#F2C712;"><br></span><span leaf="" style="display:inline-block;vertical-align:middle;width:18%;height:7px;line-height:0;font-size:0;background-color:#D72A19;"><br></span></p>
```

### 观察提示

已有提示、条件或说明时按原文使用。缺标签删首行，普通段落直接用连续正文。

```html
<section style="padding:12px 14px;background-color:#E0ECF8;color:#1D2A30;border-top:5px solid #0352AE;"><p style="margin:0;margin-bottom:5px;font-size:15px;font-weight:700;"><span leaf="">{{提示标签}}</span></p>
<p style="margin:0;"><span leaf="">{{提示原文}}</span></p></section>
```

### 有序清单

每项一行，按原稿增减。有序列表保留编号，无序列表和任务项沿用原标记。

```html
<section data-jk-role="list"><p style="margin:0;padding:10px 0;border-top:1px solid #101112;"><span leaf="" style="font-family:Georgia,'Times New Roman',serif;font-weight:bold;color:#0352AE;">{{序号甲}}　</span><span leaf="">{{条目甲}}</span></p>
<p style="margin:0;padding:10px 0;border-top:1px solid #101112;"><span leaf="" style="font-family:Georgia,'Times New Roman',serif;font-weight:bold;color:#0352AE;">{{序号乙}}　</span><span leaf="">{{条目乙}}</span></p>
<p style="margin:0;padding:10px 0;border-top:1px solid #101112;"><span leaf="" style="font-family:Georgia,'Times New Roman',serif;font-weight:bold;color:#0352AE;">{{序号丙}}　</span><span leaf="">{{条目丙}}</span></p></section>
```

### 随图说明

单图或 GIF 原位自适应，逐图跟注。无图注删注释段，多幅图依次纵排。

```html
<section style="margin-bottom:12px;"><section style="line-height:0;"><span leaf=""><img src="{{原图地址}}" alt="{{图片说明}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span></section><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#54524B;padding:6px 0 5px;border-bottom:1px solid #201F1C;"><span leaf="">{{图注与出处}}</span></p></section>
```

### 数据表

按列调整表头和每行单元格。逐条复制数据行，保留单位、比较条件和来源，无表注删末段。

```html
<table style="width:100%;border-collapse:collapse;table-layout:fixed;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;"><thead><tr><th style="background-color:#076741;color:#FFFCEF;font-weight:700;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #CECABB;padding:8px 3px;letter-spacing:0;"><span leaf="">{{字段甲}}</span></th><th style="background-color:#076741;color:#FFFCEF;font-weight:700;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #CECABB;padding:8px 3px;letter-spacing:0;"><span leaf="">{{字段乙}}</span></th><th style="background-color:#076741;color:#FFFCEF;font-weight:700;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #CECABB;padding:8px 3px;letter-spacing:0;"><span leaf="">{{字段丙}}</span></th></tr></thead><tbody><tr><td style="color:#201F1C;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #CECABB;padding:8px 3px;letter-spacing:0;"><span leaf="">{{值甲}}</span></td><td style="color:#201F1C;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #CECABB;padding:8px 3px;letter-spacing:0;"><span leaf="">{{值乙}}</span></td><td style="color:#201F1C;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #CECABB;padding:8px 3px;letter-spacing:0;"><span leaf="">{{值丙}}</span></td></tr></tbody></table>
<p style="font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#54524B;margin:8px 0 15px;"><span leaf="">{{表注与来源}}</span></p>
```

### 行内代码

等宽 leaf 放回原段，保留正文尺寸和代码半角符号。

```html
<p style="margin:0;"><span leaf="">{{上文}}</span><span leaf="" style="font-family:Consolas,Menlo,monospace;background-color:#E0ECF8;color:#1D2A30;">{{行内代码}}</span><span leaf="">{{下文}}</span></p>
```

### 围栏代码

每行一个 p。全角空格呈现缩进，空行在 leaf 内放 br。按原稿处理空行与缩进。

```html
<section style="padding:12px 13px;color:#1D2A30;background-color:#E0ECF8;border-left:6px solid #0352AE;"><p style="margin:0;font-size:14px;line-height:1.65;letter-spacing:0;"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;">{{代码行}}</span></p>
<p style="margin:0;font-size:14px;line-height:1.65;letter-spacing:0;"><span leaf=""><br></span></p>
<p style="margin:0;font-size:14px;line-height:1.65;letter-spacing:0;"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;">　{{缩进后的代码行}}</span></p></section>
```

### 作者与署名

按原位置排，缺项删对应行。尾部署名最多一组。

```html
<p style="margin:0;font-size:18px;line-height:1.6;color:#0352AE;font-weight:650;padding-left:10px;border-left:5px solid #F2C712;"><span leaf="">{{作者或机构}}</span></p>
<p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#54524B;"><span leaf="">{{署名与出处}}</span></p>
```

### 收尾

原稿有独立结语时用一次，普通尾段沿用连续正文。

```html
<section style="margin-top:28px;"><p style="margin:0;font-weight:700;color:#FFFCEF;background-color:#076741;padding:14px 12px;border-left:8px solid #F2C712;"><span leaf="">{{结尾原文}}</span></p></section>
```

## 3. 文章骨架

几何词头 → 检索词目 → 条目与索引号 → 术语释义 → 图例与辨认法 → 易混词辨析 → 相关词回看

长文由索引定位，短文直接进入释义。词目与释文只各排一次。检索提示过长时移至词目下方，图例和辨认方法保持相邻。左线包住同一条目的连续释文，跨词条用粗线分开。原稿有反例或关联词时再补对应区块。

在下面的单根版心内，用选好的组件整体替换示例正文段。配方帮助识别内容，标题、图文、引语、结尾与署名均沿用原稿顺序。缺少的可选区块直接跳过。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:24px 20px 30px;background-color:#FBF8EF;color:#201F1C;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.8;letter-spacing:0.5px;overflow-wrap:break-word;">
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.8;margin-bottom:16px;"><span leaf="">{{正文段落}}</span></p>
</section>
```

## 4. 文章类型 → 组件配方表

| 文章类型 | 主力组件与顺序 | 频次、可选项和省略条件 |
| --- | --- | --- |
| 设计术语 | 几何词头 → 检索词目 → 条目与索引号 → 术语释义 → 图例与辨认法 | 每词一组。单词专文省略索引，缺图就保留定义和例句 |
| 科普专栏 | 几何词头 → 章题 → 连续正文 → 易混词辨析 → 反例提示 | 每组比较沿用同一条件。缺少另一对象时保留说明，反例随原文出现 |
| 双语教学 | 中外文对照 → 术语释义的释义行 → 随图说明 → 相关词回看 | 每对词头只展示一次。原文没有译名就只排原词，末尾词表至多一组 |

## 5. Markdown → 组件映射表

| 原稿元素 | 使用组件 | 字段与缺项处理 |
| --- | --- | --- |
| `#` / title | 几何词头或中外文对照 | 保留主标题。栏目、期号、译名、导语按原稿选用，无题省略 |
| `##` / `###` | 章题、段内小题 | 对应已有标题，保留原层级和编号 |
| 普通正文 | 连续正文 | 每段原样放入一个 p，保留段间距 |
| 导语 / 摘要 / 结论 | 开篇导语、观察提示或连续正文 | 已有的导语随题头，带标签的摘要用提示，普通论述按正文排 |
| 词目 / 定义 | 条目与索引号、术语释义 | 只保留现有的编号、译名和原释文。已列词头时取释义行 |
| 图示 / 辨析 | 图例与辨认法、易混词辨析 | 方法紧跟图示。比较对象或条件不足时改用连续正文 |
| 反例 / 关联词 | 反例提示、相关词回看 | 反例保留条件，延伸词按原稿列出。缺少时省略 |
| 题记 / 正文引用 | 带出处的引语 | 保留引号、引文范围和出处，缺署名去掉末行 |
| 加粗 / 下划线 / 高亮 | 普通重点、浅底关键词 | 一般强调用纯粗体，关键词下划线转为统一浅底加粗 |
| 图片 / GIF / 图注 | 随图说明 | 区分头图与文中图。按稿逐图紧跟图注和出处，缺注删注，缺图报告位置 |
| 有序 / 无序 / 任务清单 | 有序清单 | 用原序号、项目符号或完成状态逐项替换标记，流程按原顺序 |
| 表格 / 数据 | 数据表 | 需要表头和对应数值，保留单位与口径。缺列关系改用逐项说明 |
| 分隔线 | 章间分隔 | 保留原稿转场位置，避免和相邻章题重复分隔 |
| 行内代码 | 行内代码 | 在原句内使用等宽 leaf，字号随所在段落 |
| 代码围栏 | 围栏代码 | 逐行转义并保留空行、字符和缩进语义 |
| 链接文本 / 来源 | 连续正文或作者与署名 | 保留链接文案、材料名、原有 URL 和出处，使用纯文本 |
| 作者 / 日期 / 署名 | 作者与署名 | 依原稿位置逐项保留，缺字段省略，尾部署名最多一组 |
| 结尾 / 互动 | 收尾或连续正文 | 按原稿结语、提问或行动要求排，互动最多一组，无内容省略 |
