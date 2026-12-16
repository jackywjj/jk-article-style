# 地中海拱窗路书 · 海湾柠黄

**风格来源与特点**　借地中海海岸的拱门与陶砖花纹，用拱形图版框景，圆点串起各站。

按行程顺序找地点和时间，透过拱窗看沿途细节，最后把路线收成一张清单。

版式 `theme-arch-route` · 默认配色 `seaside-lemon` · [完整组件样张](all-theme-preview.html?view=full#theme-arch-route) · [版式与配色试配](layout-palette-mixer.html)

## 1. 设计变量速查表

海蓝画出拱窗与站点连线，浅蓝托图注，柠黄标出站点及花砖。陶土橙收住引文下沿。

| 项目 | 值 | 配色字段 |
| --- | --- | --- |
| 主色 | `#1566AA` | `main` |
| 浅底 | `#E2F1FC` | `surface` |
| 点睛色 | `#FBC838` | `accent` |
| 页面底色 | `#FFFBF3` | `paper` |
| 正文色 | `#203048` | `ink` |
| 标题色 | `#18397C` | `heading` |
| 图注与辅文色 | `#485E72` | `caption` |
| 分隔线 | `#BCD7E9` | `rule` |
| 引文底色 | `#FFF2D4` | `quote` |
| 引文线色 | `#D56C2F` | `quoteLine` |
| 实底 | `#173F74` | `strong` |
| 反白字 | `#FFFFF8` | `inverse` |
| 浅卡文字 | `#233851` | `paleInk` |
| 关键词浅底 | `#FDE99E` | `keyword` |
| 浅底关键词文字 | `#2C3540` | `keywordInk` |

| 项目 | 规格 |
| --- | --- |
| 版心 | 上限 677px，内距 24px 20px 30px，正文左齐 |
| 正文 | 17px，行高 1.85，字距 0.5px，段后 20px |
| 正文字体 | `-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif` |
| 辅文与代码 | 辅文 13px，`-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif`。代码 14px，`Consolas,Menlo,monospace` |
| 标题 | 主标题居中 24px／700，外文斜体 21px，眉标 13px，圆形站号 15px，章题以圆点起首。章题与单元标题 20px，段内小题 18px |
| 对齐 | 卷首居中，站名与时地左齐。图下注释居中，站间以三点转场 |
| 留白 | 单元题前 24px、题后 12px，图文组后 15px，章题前 30px、题后 13px |
| 形态 | 拱窗 50% / 65%，圆形站标。无渐变、无阴影，圆角失效时保留图文次序 |
| 技法与气质 | 拱窗取景，圆点串站，双色花砖。明快，轻盈，通透 |
| 适用范围 | 街区漫步，研学路线，看展攻略。建议 800–2200 字，按原稿篇幅调整 |

原配与深底试配的文字对比度按 sRGB 计算，表内数字为比值。正文与小字至少 4.5∶1，大标题至少 3∶1。

| 配色 | 正文 | 纸面标题 | 图注 | 反白 | 浅卡 | 引文 | 关键词 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 海湾柠黄 | 12.89 | 10.62 | 10.38 | 10.46 | 10.38 | 10.77 | 10.25 |
| 陶褐夜色 | 12.98 | 13.86 | 10.63 | 10.18 | 10.63 | 11.57 | 9.54 |

换色按[配色字段](palette-library.md#配色字段如何落到版式)成对替换底色与文字。实底配 `inverse`，浅卡配 `paleInk`，关键词统一使用 `keyword` 和 `keywordInk`。站号用主色作底、页面底色作字，拱窗图注用浅卡文字。换色后按实际组合复查，微信深色转换另在客户端核对。

## 2. 组件 HTML

用原稿填入对应字段，交付时去掉双花括号。文字和属性分别转义。删去缺项及空容器。图片使用原图地址和对应说明，缺图时保留相关正文并在交付说明中标明位置。封面、反白摘句、醒目图版与实底结尾等强锚点全篇合计最多 5 处。

### 花砖起程页

篇首一次。缺外文标题、栏目、期号或导语就删对应字段及空容器。无标题从首段开始。

```html
<p style="margin:0;line-height:0;letter-spacing:0;font-size:0;"><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:0 100%;"><br></span></p>
<section style="padding:17px 0 0;"><p style="margin:0;font-size:13px;color:#1566AA;font-weight:700;letter-spacing:3px;text-align:center;"><span leaf="" style="display:inline-block;vertical-align:middle;width:11px;height:11px;line-height:0;font-size:0;border-radius:50%;background-color:#FBC838;margin-right:9px;"><br></span><span leaf="">{{栏目}}</span><span leaf="" style="margin-left:12px;">{{期号}}</span></p>
<section style="margin:9px 0 12px;"><p style="margin:0;font:italic 21px/1.3 Georgia,'Times New Roman',serif;text-align:center;margin-bottom:2px;color:#18397C;"><span leaf="">{{外文标题}}</span></p>
<h2 style="margin:0;font:700 24px/1.5 'Songti SC',STSong,SimSun,serif;letter-spacing:1.5px;text-align:center;color:#18397C;"><span leaf="">{{主标题}}</span></h2></section><p style="margin:0;text-align:center;"><span leaf="">{{导语}}</span></p></section>
```

### 目的地题名

单站短文可用作篇名，和花砖起程页择一。

```html
<h2 style="margin:0;font:700 24px/1.5 'Songti SC',STSong,SimSun,serif;letter-spacing:1.5px;text-align:center;color:#18397C;"><span leaf="">{{目的地题名}}</span></h2>
```

### 出行概要

原稿有起止信息时置于引言后，缺一项删对应行。

```html
<section style="padding:5px 0 5px 12px;border-left:2px solid #1566AA;"><p style="margin:0;"><span leaf="" style="display:inline-block;vertical-align:middle;width:9px;height:9px;line-height:0;font-size:0;border-radius:50%;background-color:#FBC838;margin-right:7px;"><br></span><span leaf="" style="font-weight:700;">{{起点标签}}</span><span leaf="">　{{起点}}</span></p></section><section style="padding:5px 0 5px 12px;border-left:2px solid #1566AA;"><p style="margin:0;"><span leaf="" style="display:inline-block;vertical-align:middle;width:9px;height:9px;line-height:0;font-size:0;border-radius:50%;background-color:#FBC838;margin-right:7px;"><br></span><span leaf="" style="font-weight:700;">{{终点标签}}</span><span leaf="">　{{终点}}</span></p></section>
```

### 顺路三站

按来稿站数增减，保留先后与原编号。缺概览就直接进入首站。

```html
<section data-jk-role="list"><p style="margin:0;padding:7px 0 7px 12px;border-left:2px solid #1566AA;"><span leaf="" style="font-family:Georgia,'Times New Roman',serif;font-weight:bold;color:#1566AA;">{{站号甲}}　</span><span leaf="">{{站名甲}}</span></p>
<p style="margin:0;padding:7px 0 7px 12px;border-left:2px solid #1566AA;"><span leaf="" style="font-family:Georgia,'Times New Roman',serif;font-weight:bold;color:#1566AA;">{{站号乙}}　</span><span leaf="">{{站名乙}}</span></p>
<p style="margin:0;padding:7px 0 7px 12px;border-left:2px solid #1566AA;"><span leaf="" style="font-family:Georgia,'Times New Roman',serif;font-weight:bold;color:#1566AA;">{{站号丙}}　</span><span leaf="">{{站名丙}}</span></p></section>
```

### 站点与时刻

每站一次。无时刻只留地点，无时地删下方连线及说明。长站号单列，避免挤进圆点。

```html
<section style="margin:24px 0 12px;"><section><section style="display:flex;align-items:center;justify-content:flex-start;"><p style="margin:0;width:32px;height:32px;text-align:center;background-color:#1566AA;color:#FFFBF3;border-radius:50%;font:700 15px/32px Georgia,serif;margin-right:9px;"><span leaf="">{{站号}}</span></p>
<h3 style="margin:0;font-size:20px;line-height:1.5;color:#18397C;font-family:'Songti SC',STSong,SimSun,serif;"><span leaf="">{{站名}}</span></h3></section><section style="padding:2px 0 0 12px;margin:5px 0 0 15px;border-left:1px solid #1566AA;"><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-weight:650;color:#1566AA;"><span leaf="" style="display:inline-block;vertical-align:middle;width:7px;height:7px;line-height:0;font-size:0;border-radius:50%;background-color:#FBC838;margin-right:7px;"><br></span><span leaf="">{{时刻与地点}}</span></p></section></section></section>
```

### 拱窗风景

地标说明随原图。缺说明用随图说明，画面边角有信息时移除圆角和拱形外框。

```html
<section style="margin-bottom:15px;"><section style="line-height:0;border-radius:50% 50% 0 0 / 65% 65% 0 0;padding:5px 5px 0;border:2px solid #1566AA;border-bottom:0;"><span leaf=""><img src="{{原图地址}}" alt="{{图片说明}}" style="display:block;max-width:100%;height:auto;margin:0 auto;border-radius:50% 50% 0 0 / 65% 65% 0 0;"></span></section><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;padding:7px 6px;text-align:center;color:#233851;background-color:#E2F1FC;"><span leaf="">{{图注}}</span></p>
<section style="padding:5px 0 5px 12px;border-left:2px solid #1566AA;"><p style="margin:0;"><span leaf="" style="display:inline-block;vertical-align:middle;width:9px;height:9px;line-height:0;font-size:0;border-radius:50%;background-color:#FBC838;margin-right:7px;"><br></span><span leaf="" style="font-weight:700;">{{地标标签}}</span><span leaf="">　{{地标特征}}</span></p></section></section>
```

### 转弯提示

两站之间有明确路径才使用。缺方向说明时只保留转场。

```html
<section style="padding:5px 0 5px 12px;border-left:2px solid #1566AA;"><p style="margin:0;"><span leaf="" style="display:inline-block;vertical-align:middle;width:9px;height:9px;line-height:0;font-size:0;border-radius:50%;background-color:#FBC838;margin-right:7px;"><br></span><span leaf="" style="font-weight:700;">{{方向标签}}</span><span leaf="">　{{路线原文}}</span></p></section>
```

### 临时绕行

原稿给出条件与备选路线时放在相关站点。缺条件时保留原文说明。

```html
<section style="padding:12px 14px;background-color:#E2F1FC;color:#233851;border-left:4px solid #FBC838;"><p style="margin:0;margin-bottom:5px;font-size:15px;font-weight:700;"><span leaf="">{{触发条件}}</span></p>
<p style="margin:0;"><span leaf="">{{替代走法}}</span></p></section>
```

### 回程小票

原稿有返程信息时在末站后用一次。缺补记删该行，和带花砖的收尾择一。

```html
<p style="margin:0;line-height:0;letter-spacing:0;font-size:0;"><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:0 100%;"><br></span></p>
<section style="padding:5px 0 5px 12px;border-left:2px solid #1566AA;"><p style="margin:0;"><span leaf="" style="display:inline-block;vertical-align:middle;width:9px;height:9px;line-height:0;font-size:0;border-radius:50%;background-color:#FBC838;margin-right:7px;"><br></span><span leaf="" style="font-weight:700;">{{返程标签}}</span><span leaf="">　{{返程走法}}</span></p></section><section style="padding:5px 0 5px 12px;border-left:2px solid #1566AA;"><p style="margin:0;"><span leaf="" style="display:inline-block;vertical-align:middle;width:9px;height:9px;line-height:0;font-size:0;border-radius:50%;background-color:#FBC838;margin-right:7px;"><br></span><span leaf="" style="font-weight:700;">{{补记标签}}</span><span leaf="">　{{补记原文}}</span></p></section>
```

### 章题

每章一次。与编号小题同名时只排一次。

```html
<section style="margin:30px 0 13px;"><h3 style="margin:0;font:700 20px/1.55 'Songti SC',STSong,SimSun,serif;color:#18397C;"><span leaf="" style="display:inline-block;vertical-align:middle;width:11px;height:11px;line-height:0;font-size:0;border-radius:50%;background-color:#FBC838;margin-right:8px;"><br></span><span leaf="">{{章节名}}</span></h3></section>
```

### 段内小题

跟随原稿层级独立成段。

```html
<p style="margin:0;font-size:18px;line-height:1.6;color:#1566AA;font-weight:650;font-family:'Songti SC',STSong,SimSun,serif;"><span leaf="">{{段内小题}}</span></p>
```

### 连续正文

每段复制一个 p。站点说明按原稿顺序逐段排。

```html
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.85;margin-bottom:20px;"><span leaf="">{{本段原文}}</span></p>
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.85;margin-bottom:20px;"><span leaf="">{{下段原文}}</span></p>
```

### 普通重点

将三个 leaf 放回所在段落，保留原有段距。

```html
<p style="margin:0;"><span leaf="">{{上文}}</span><span leaf="" style="font-weight:700;">{{重点}}</span><span leaf="">{{下文}}</span></p>
```

### 浅底关键词

有明确强调需要时用 1–3 处，通常每处 4–15 字。

```html
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.85;margin-bottom:20px;"><span leaf="">{{上文}}</span><span leaf="" style="font-weight:700;color:#2C3540;background-color:#FDE99E;padding:1px 2px;">{{关键词}}</span><span leaf="">{{下文}}</span></p>
```

### 反白摘句

只用于原稿独立摘句。无关键词时改为一整段反白文字，保留实底。

```html
<section style="padding:15px;background-color:#173F74;color:#FFFFF8;border-radius:16px 16px 0 0;"><p style="margin:0;"><span leaf="">{{摘句上文}}</span><span leaf="" style="font-weight:700;color:#2C3540;background-color:#FDE99E;padding:1px 2px;">{{关键词}}</span><span leaf="">{{摘句下文}}</span></p></section>
```

### 带出处的引语

保留原引号、引文范围和位置。无署名删末行，多段引文按原段数复制首段。

```html
<section data-jk-role="quote" style="padding:14px 16px;background-color:#FFF2D4;color:#233851;border-radius:15px 15px 0 0;border-bottom:3px solid #D56C2F;"><p style="margin:0;font-size:17px;font-family:'Songti SC',STSong,SimSun,serif;"><span leaf="">{{引语原文}}</span></p>
<p style="margin:0;text-align:right;margin-top:6px;font-size:13px;"><span leaf="">{{出处或署名}}</span></p></section>
```

### 章间分隔

用于原文分隔或明确转场。相邻章题自带分隔时省去。

```html
<p style="margin:0;text-align:center;line-height:1;"><span leaf="" style="display:inline-block;vertical-align:middle;width:5px;height:5px;line-height:0;font-size:0;border-radius:50%;background-color:#1566AA;"><br></span><span leaf="" style="display:inline-block;vertical-align:middle;width:9px;height:9px;line-height:0;font-size:0;border-radius:50%;background-color:#FBC838;margin:0 7px;"><br></span><span leaf="" style="display:inline-block;vertical-align:middle;width:5px;height:5px;line-height:0;font-size:0;border-radius:50%;background-color:#1566AA;"><br></span></p>
```

### 观察提示

已有提示、条件或说明时按原文使用。缺标签删首行，普通段落直接用连续正文。

```html
<section style="padding:12px 14px;background-color:#E2F1FC;color:#233851;border-left:4px solid #1566AA;"><p style="margin:0;margin-bottom:5px;font-size:15px;font-weight:700;"><span leaf="">{{提示标签}}</span></p>
<p style="margin:0;"><span leaf="">{{提示原文}}</span></p></section>
```

### 有序清单

每项一行，按原稿增减。有序列表保留编号，无序列表和任务项沿用原标记。

```html
<section data-jk-role="list"><p style="margin:0;padding:7px 0 7px 12px;border-left:2px solid #1566AA;"><span leaf="" style="font-family:Georgia,'Times New Roman',serif;font-weight:bold;color:#1566AA;">{{序号甲}}　</span><span leaf="">{{条目甲}}</span></p>
<p style="margin:0;padding:7px 0 7px 12px;border-left:2px solid #1566AA;"><span leaf="" style="font-family:Georgia,'Times New Roman',serif;font-weight:bold;color:#1566AA;">{{序号乙}}　</span><span leaf="">{{条目乙}}</span></p>
<p style="margin:0;padding:7px 0 7px 12px;border-left:2px solid #1566AA;"><span leaf="" style="font-family:Georgia,'Times New Roman',serif;font-weight:bold;color:#1566AA;">{{序号丙}}　</span><span leaf="">{{条目丙}}</span></p></section>
```

### 随图说明

单图或 GIF 原位自适应，逐图跟注。无图注删注释段，多幅图依次纵排。

```html
<section style="margin-bottom:15px;"><section style="line-height:0;border-radius:50% 50% 0 0 / 65% 65% 0 0;padding:5px 5px 0;border:2px solid #1566AA;border-bottom:0;"><span leaf=""><img src="{{原图地址}}" alt="{{图片说明}}" style="display:block;max-width:100%;height:auto;margin:0 auto;border-radius:50% 50% 0 0 / 65% 65% 0 0;"></span></section><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;padding:7px 6px;text-align:center;color:#233851;background-color:#E2F1FC;"><span leaf="">{{图注与出处}}</span></p></section>
```

### 数据表

按列调整表头和每行单元格。逐条复制数据行，保留单位、比较条件和来源，无表注删末段。

```html
<table style="width:100%;border-collapse:collapse;table-layout:fixed;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;"><thead><tr><th style="background-color:#173F74;color:#FFFFF8;font-weight:700;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #BCD7E9;padding:8px 3px;letter-spacing:0;"><span leaf="">{{字段甲}}</span></th><th style="background-color:#173F74;color:#FFFFF8;font-weight:700;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #BCD7E9;padding:8px 3px;letter-spacing:0;"><span leaf="">{{字段乙}}</span></th><th style="background-color:#173F74;color:#FFFFF8;font-weight:700;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #BCD7E9;padding:8px 3px;letter-spacing:0;"><span leaf="">{{字段丙}}</span></th></tr></thead><tbody><tr><td style="color:#203048;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #BCD7E9;padding:8px 3px;letter-spacing:0;"><span leaf="">{{值甲}}</span></td><td style="color:#203048;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #BCD7E9;padding:8px 3px;letter-spacing:0;"><span leaf="">{{值乙}}</span></td><td style="color:#203048;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #BCD7E9;padding:8px 3px;letter-spacing:0;"><span leaf="">{{值丙}}</span></td></tr></tbody></table>
<p style="font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#485E72;margin:8px 0 15px;"><span leaf="">{{表注与来源}}</span></p>
```

### 行内代码

等宽 leaf 放回原段，保留正文尺寸和代码半角符号。

```html
<p style="margin:0;"><span leaf="">{{上文}}</span><span leaf="" style="font-family:Consolas,Menlo,monospace;background-color:#E2F1FC;color:#233851;">{{行内代码}}</span><span leaf="">{{下文}}</span></p>
```

### 围栏代码

每行一个 p。全角空格呈现缩进，空行在 leaf 内放 br。按原稿处理空行与缩进。

```html
<section style="padding:12px 13px;color:#233851;background-color:#E2F1FC;border-bottom:2px solid #1566AA;"><p style="margin:0;font-size:14px;line-height:1.65;letter-spacing:0;"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;">{{代码行}}</span></p>
<p style="margin:0;font-size:14px;line-height:1.65;letter-spacing:0;"><span leaf=""><br></span></p>
<p style="margin:0;font-size:14px;line-height:1.65;letter-spacing:0;"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;">　{{缩进后的代码行}}</span></p></section>
```

### 作者与署名

按原位置排，缺项删对应行。尾部署名最多一组。

```html
<p style="margin:0;font-size:18px;line-height:1.6;color:#1566AA;font-weight:650;font-family:'Songti SC',STSong,SimSun,serif;"><span leaf="">{{作者或机构}}</span></p>
<p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#485E72;"><span leaf="">{{署名与出处}}</span></p>
```

### 收尾

原稿有独立结语时用一次，普通尾段沿用连续正文。

```html
<section style="margin-top:28px;"><p style="margin:0;font-family:'Songti SC',STSong,SimSun,serif;color:#18397C;text-align:center;padding-bottom:15px;"><span leaf="">{{结尾原文}}</span></p>
<p style="margin:0;line-height:0;letter-spacing:0;font-size:0;"><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:0 100%;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#FBC838;border-radius:100% 0;"><br></span><span leaf="" style="display:inline-block;width:5%;height:12px;background-color:#1566AA;border-radius:0 100%;"><br></span></p></section>
```

## 3. 文章骨架

花砖起程页 → 出行概要或顺路三站 → 站点与时刻 → 拱窗风景 → 连续正文 → 转弯提示 → 回程小票或收尾

路线按原顺序展开。站名下方列时刻和地点，沿竖线进入图文。方向与备选走法留在相应路口，站间用三点，末站无需转场。返程信息和旅途感想分别选回程小票或收尾。长地名自然换行，关键信息不放在拱窗边角。

在下面的单根版心内，用选好的组件整体替换示例正文段。配方帮助识别内容，标题、图文、引语、结尾与署名均沿用原稿顺序。缺少的可选区块直接跳过。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:24px 20px 30px;background-color:#FFFBF3;color:#203048;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.85;letter-spacing:0.5px;overflow-wrap:break-word;">
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.85;margin-bottom:20px;"><span leaf="">{{正文段落}}</span></p>
</section>
```

## 4. 文章类型 → 组件配方表

| 文章类型 | 主力组件与顺序 | 频次、可选项和省略条件 |
| --- | --- | --- |
| 街区漫步 | 花砖起程页 → 出行概要 → 站点与时刻 → 拱窗风景 → 转弯提示 → 回程小票 | 每站一组。没有路线说明时用章间分隔，缺返程直接收尾 |
| 研学路线 | 花砖起程页 → 顺路三站 → 站点与时刻 → 连续正文 → 有序清单 | 每处任务跟随所属站点。缺概览直接进首站，任务完成状态按原稿保留 |
| 看展攻略 | 目的地题名 → 站点与时刻 → 随图说明 → 临时绕行 → 收尾 | 按稿件的展厅顺序展开。仅在已有条件处列备选走法，无图保留原段 |

## 5. Markdown → 组件映射表

| 原稿元素 | 使用组件 | 字段与缺项处理 |
| --- | --- | --- |
| `#` / title | 花砖起程页或目的地题名 | 保留主标题。栏目、期号、译名、导语按原稿选用，无题省略 |
| `##` / `###` | 章题、段内小题 | 对应已有标题，保留原层级和编号 |
| 普通正文 | 连续正文 | 每段原样放入一个 p，保留段间距 |
| 导语 / 摘要 / 结论 | 开篇导语、观察提示或连续正文 | 已有的导语随题头，带标签的摘要用提示，普通论述按正文排 |
| 起止 / 路线总览 | 出行概要、顺路三站 | 只取已知地点和路线。按原站数排，无概览省略 |
| 站点 / 地标 | 站点与时刻、拱窗风景 | 保留站名、时地和原图。无站号删圆标，缺地标说明用随图说明 |
| 转向 / 分支 / 返程 | 转弯提示、临时绕行、回程小票 | 原样保留方向、条件和顺序。无返程只排原稿结尾 |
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
