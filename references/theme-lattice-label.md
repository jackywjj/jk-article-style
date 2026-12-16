# 中式花窗展签 · 青瓷印朱

**风格来源与特点**　借中式花窗的双线边框和篆刻方印，把作品编号、题名与图注居中排齐。

先看展名和编号，再沿框线找到图版、著录和解说。篇末按编号查回原图。

版式 `theme-lattice-label` · 默认配色 `celadon-seal` · [完整组件样张](all-theme-preview.html?view=full#theme-lattice-label) · [版式与配色试配](layout-palette-mixer.html)

## 1. 设计变量速查表

松绿勾画框线，浅青托住表头和提示，朱色落在展号边框。展名使用实底反白，双线引文用青花蓝收边。

| 项目 | 值 | 配色字段 |
| --- | --- | --- |
| 主色 | `#234939` | `main` |
| 浅底 | `#E4ECE3` | `surface` |
| 点睛色 | `#B33B28` | `accent` |
| 页面底色 | `#F9F5E9` | `paper` |
| 正文色 | `#242C29` | `ink` |
| 标题色 | `#1B392F` | `heading` |
| 图注与辅文色 | `#4F625B` | `caption` |
| 分隔线 | `#C5CFBF` | `rule` |
| 引文底色 | `#EDF0EF` | `quote` |
| 引文线色 | `#305572` | `quoteLine` |
| 实底 | `#1C4136` | `strong` |
| 反白字 | `#FFF9EE` | `inverse` |
| 浅卡文字 | `#253936` | `paleInk` |
| 关键词浅底 | `#F2DECB` | `keyword` |
| 浅底关键词文字 | `#542C22` | `keywordInk` |

| 项目 | 规格 |
| --- | --- |
| 版心 | 上限 677px，内距 24px 20px 30px，正文左齐 |
| 正文 | 17px，行高 1.85，字距 0.5px，段后 22px |
| 正文字体 | `'Songti SC',STSong,SimSun,serif` |
| 辅文与代码 | 辅文 13px，`-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif`。代码 14px，`Consolas,Menlo,monospace` |
| 标题 | 实底主标题居中 24px／700，外文 15px，眉签 14px，展号 15px，章题下加双线。章题与单元标题 20px，段内小题 18px |
| 对齐 | 题签、展号、图注居中，图下逐行著录，成组解说左右各内收 5% |
| 留白 | 单元题前 26px、题后 12px，图文组后 16px，章题前 30px、题后 13px |
| 形态 | 题框 14px，图角 12px。无渐变、无阴影，圆角失效时保留图文次序 |
| 技法与气质 | 双线围合，方印编号，图下著录。端正，含蓄，古典 |
| 适用范围 | 美术导览，器物图录，地方文化。建议 800–2400 字，按原稿篇幅调整 |

原配与深底试配的文字对比度按 sRGB 计算，表内数字为比值。正文与小字至少 4.5∶1，大标题至少 3∶1。

| 配色 | 正文 | 纸面标题 | 图注 | 反白 | 浅卡 | 引文 | 关键词 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 青瓷印朱 | 13.13 | 11.52 | 5.96 | 10.78 | 10.14 | 10.66 | 9.14 |
| 陶褐夜色 | 12.98 | 13.86 | 9.09 | 10.18 | 10.63 | 11.57 | 9.54 |

换色按[配色字段](palette-library.md#配色字段如何落到版式)成对替换底色与文字。实底配 `inverse`，浅卡配 `paleInk`，关键词统一使用 `keyword` 和 `keywordInk`。双线展名用实底反白，表头用浅卡文字。换色后按实际组合复查，微信深色转换另在客户端核对。

## 2. 组件 HTML

用原稿填入对应字段，交付时去掉双花括号。文字和属性分别转义。删去缺项及空容器。图片使用原图地址和对应说明，缺图时保留相关正文并在交付说明中标明位置。封面、反白摘句、醒目图版与实底结尾等强锚点全篇合计最多 5 处。

### 双线花窗展名

篇首一次。缺外文标题、栏目、期号或导语就删对应字段及空容器。无标题从首段开始。

```html
<section style="background-color:#1C4136;border:3px double #F9F5E9;padding:5px;margin-bottom:17px;"><section style="padding:13px 4px 12px;border:1px solid #FFF9EE;border-radius:14px 0 14px 0;"><p style="margin:0;font-size:14px;color:#FFF9EE;font-weight:700;text-align:center;"><span leaf="" style="letter-spacing:5px;">{{栏目}}</span><span leaf="" style="font:700 13px/1.4 Georgia,serif;letter-spacing:1px;border:2px solid #B33B28;padding:2px 3px;color:#FFF9EE;">{{期号}}</span></p>
<section style="padding:12px 0 9px;"><p style="margin:0;font:400 15px/1.5 Georgia,'Times New Roman',serif;letter-spacing:2px;text-align:center;margin-bottom:3px;color:#FFF9EE;"><span leaf="">{{外文标题}}</span></p>
<h2 style="margin:0;font:700 24px/1.6 'Songti SC',STSong,SimSun,serif;letter-spacing:2px;text-align:center;color:#FFF9EE;"><span leaf="">{{主标题}}</span></h2></section><p style="margin:0;text-align:center;line-height:1;"><span leaf="" style="display:inline-block;vertical-align:middle;width:24%;height:1px;line-height:0;font-size:0;background-color:#FFF9EE;"><br></span><span leaf="" style="display:inline-block;vertical-align:middle;width:6px;height:6px;line-height:0;font-size:0;background-color:#B33B28;border-radius:0;margin:0 13px;"><br></span><span leaf="" style="display:inline-block;vertical-align:middle;width:24%;height:1px;line-height:0;font-size:0;background-color:#FFF9EE;"><br></span></p></section></section><p style="margin:0;font-family:'Songti SC',STSong,SimSun,serif;text-align:center;"><span leaf="">{{导语}}</span></p>
```

### 作品正题

单件介绍可用作篇名，和双线花窗展名择一。

```html
<h2 style="margin:0;font:700 24px/1.6 'Songti SC',STSong,SimSun,serif;letter-spacing:2px;text-align:center;color:#1B392F;"><span leaf="">{{作品题名}}</span></h2>
```

### 展柜分区

原稿分展区时每区开头用一次，单件作品无需分区。

```html
<p style="margin:0;letter-spacing:0;line-height:0;font-size:0;border-bottom:2px solid #234939;"><span leaf="" style="display:inline-block;box-sizing:border-box;width:10%;height:10px;border:1px solid #234939;border-bottom:0;border-radius:9px 9px 0 0;"><br></span><span leaf="" style="display:inline-block;box-sizing:border-box;width:10%;height:10px;border:1px solid #234939;border-bottom:0;border-radius:9px 9px 0 0;"><br></span><span leaf="" style="display:inline-block;box-sizing:border-box;width:10%;height:10px;border:1px solid #234939;border-bottom:0;border-radius:9px 9px 0 0;"><br></span><span leaf="" style="display:inline-block;box-sizing:border-box;width:10%;height:10px;border:1px solid #234939;border-bottom:0;border-radius:9px 9px 0 0;"><br></span><span leaf="" style="display:inline-block;box-sizing:border-box;width:10%;height:10px;border:1px solid #234939;border-bottom:0;border-radius:9px 9px 0 0;"><br></span><span leaf="" style="display:inline-block;box-sizing:border-box;width:10%;height:10px;border:1px solid #234939;border-bottom:0;border-radius:9px 9px 0 0;"><br></span><span leaf="" style="display:inline-block;box-sizing:border-box;width:10%;height:10px;border:1px solid #234939;border-bottom:0;border-radius:9px 9px 0 0;"><br></span><span leaf="" style="display:inline-block;box-sizing:border-box;width:10%;height:10px;border:1px solid #234939;border-bottom:0;border-radius:9px 9px 0 0;"><br></span><span leaf="" style="display:inline-block;box-sizing:border-box;width:10%;height:10px;border:1px solid #234939;border-bottom:0;border-radius:9px 9px 0 0;"><br></span><span leaf="" style="display:inline-block;box-sizing:border-box;width:10%;height:10px;border:1px solid #234939;border-bottom:0;border-radius:9px 9px 0 0;"><br></span></p>
<section style="border:1px solid #234939;padding:8px;"><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;text-align:center;color:#234939;letter-spacing:4px;"><span leaf="">{{展区题名}}</span></p></section>
```

### 编号索引

展号与题名成对出现时逐行排，缺编号按普通目录排。

```html
<section style="padding:7px 0;border-bottom:1px solid #C5CFBF;"><p style="margin:0;"><span leaf="" style="color:#234939;font-weight:700;">{{展号甲}}</span><span leaf="">　{{题名甲}}</span></p></section><section style="padding:7px 0;border-bottom:1px solid #C5CFBF;"><p style="margin:0;"><span leaf="" style="color:#234939;font-weight:700;">{{展号乙}}</span><span leaf="">　{{题名乙}}</span></p></section><section style="padding:7px 0;border-bottom:1px solid #C5CFBF;"><p style="margin:0;"><span leaf="" style="color:#234939;font-weight:700;">{{展号丙}}</span><span leaf="">　{{题名丙}}</span></p></section>
```

### 方印与展号

每件作品一次。缺展号删方印，缺年代或位置删末行。

```html
<section style="margin:26px 0 12px;"><section style="text-align:center;line-height:1;border-top:3px double #234939;padding-top:12px;"><section style="display:inline-block;"><section style="display:flex;align-items:center;justify-content:space-between;"><p style="margin:0;padding:2px 5px;border:2px solid #B33B28;color:#234939;font:700 15px/1.25 Georgia,serif;letter-spacing:1px;margin-right:9px;"><span leaf="">{{展号}}</span></p>
<h3 style="margin:0;font-size:20px;line-height:1.5;color:#1B392F;letter-spacing:2px;"><span leaf="">{{展品题名}}</span></h3></section></section><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#234939;"><span leaf="">{{年代或位置}}</span></p></section></section>
```

### 框中图版

展品原图后紧接已知著录项，去掉缺项行。只有图注时用随图说明。

```html
<section style="margin-bottom:16px;"><section style="line-height:0;padding:5px;border:1px solid #234939;border-radius:16px 0 16px 0;"><span leaf=""><img src="{{原图地址}}" alt="{{图片说明}}" style="display:block;max-width:100%;height:auto;margin:0 auto;border-radius:12px 0 12px 0;"></span></section><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#4F625B;text-align:center;padding-top:6px;"><span leaf="">{{图注}}</span></p>
<section style="padding:7px 0;border-bottom:1px solid #C5CFBF;"><p style="margin:0;"><span leaf="" style="color:#234939;font-weight:700;">{{字段甲}}</span><span leaf="">　{{值甲}}</span></p></section><section style="padding:7px 0;border-bottom:1px solid #C5CFBF;"><p style="margin:0;"><span leaf="" style="color:#234939;font-weight:700;">{{字段乙}}</span><span leaf="">　{{值乙}}</span></p></section></section>
```

### 图下著录

独立著录按字段逐行复制。框中图版已含的记录只列一次。

```html
<section style="padding:7px 0;border-bottom:1px solid #C5CFBF;"><p style="margin:0;"><span leaf="" style="color:#234939;font-weight:700;">{{字段甲}}</span><span leaf="">　{{值甲}}</span></p></section><section style="padding:7px 0;border-bottom:1px solid #C5CFBF;"><p style="margin:0;"><span leaf="" style="color:#234939;font-weight:700;">{{字段乙}}</span><span leaf="">　{{值乙}}</span></p></section>
```

### 同柜参看

原稿明确比较同组作品时，随比较段出现。单件介绍跳过。

```html
<p style="margin:0;text-align:center;line-height:1;"><span leaf="" style="display:inline-block;vertical-align:middle;width:24%;height:1px;line-height:0;font-size:0;background-color:#234939;"><br></span><span leaf="" style="display:inline-block;vertical-align:middle;width:6px;height:6px;line-height:0;font-size:0;background-color:#B33B28;border-radius:0;margin:0 13px;"><br></span><span leaf="" style="display:inline-block;vertical-align:middle;width:24%;height:1px;line-height:0;font-size:0;background-color:#234939;"><br></span></p>
<p style="margin:0;text-align:center;padding-top:9px;"><span leaf="">{{参看说明}}</span></p>
```

### 展品回查

篇尾已有回查表时用一次，沿用展号、题名、线索。只有两列时去掉对应表头和单元格。

```html
<table style="width:100%;border-collapse:collapse;table-layout:fixed;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;"><thead><tr><th style="background-color:#E4ECE3;color:#253936;font-weight:700;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{编号列名}}</span></th><th style="background-color:#E4ECE3;color:#253936;font-weight:700;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{题名列名}}</span></th><th style="background-color:#E4ECE3;color:#253936;font-weight:700;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{线索列名}}</span></th></tr></thead><tbody><tr><td style="color:#242C29;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{展号甲}}</span></td><td style="color:#242C29;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{题名甲}}</span></td><td style="color:#242C29;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{线索甲}}</span></td></tr>
<tr><td style="color:#242C29;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{展号乙}}</span></td><td style="color:#242C29;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{题名乙}}</span></td><td style="color:#242C29;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{线索乙}}</span></td></tr>
<tr><td style="color:#242C29;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{展号丙}}</span></td><td style="color:#242C29;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{题名丙}}</span></td><td style="color:#242C29;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{线索丙}}</span></td></tr></tbody></table>
```

### 章题

每章一次。与编号小题同名时只排一次。

```html
<section style="margin:30px 0 13px;"><h3 style="margin:0;font-size:20px;font-weight:700;line-height:1.65;color:#1B392F;text-align:center;letter-spacing:2px;"><span leaf="" style="padding:3px 10px;border-bottom:3px double #234939;">{{章节名}}</span></h3></section>
```

### 段内小题

跟随原稿层级独立成段。

```html
<p style="margin:0;font-size:18px;line-height:1.6;color:#234939;font-weight:650;text-align:center;"><span leaf="">{{段内小题}}</span></p>
```

### 连续正文

每段复制一个 p。同一件作品的解说共用内收容器，普通段落直接放在版心内。

```html
<section style="padding:0 5%;"><p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.85;margin-bottom:22px;"><span leaf="">{{本段原文}}</span></p>
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.85;margin-bottom:22px;"><span leaf="">{{下段原文}}</span></p></section>
```

### 普通重点

将三个 leaf 放回所在段落，保留原有段距。

```html
<p style="margin:0;"><span leaf="">{{上文}}</span><span leaf="" style="font-weight:700;">{{重点}}</span><span leaf="">{{下文}}</span></p>
```

### 浅底关键词

有明确强调需要时用 1–3 处，通常每处 4–15 字。

```html
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.85;margin-bottom:22px;"><span leaf="">{{上文}}</span><span leaf="" style="font-weight:700;color:#542C22;background-color:#F2DECB;padding:1px 2px;">{{关键词}}</span><span leaf="">{{下文}}</span></p>
```

### 反白摘句

只用于原稿独立摘句。无关键词时改为一整段反白文字，保留实底。

```html
<section style="padding:15px;background-color:#1C4136;color:#FFF9EE;border-bottom:4px double #FFF9EE;"><p style="margin:0;"><span leaf="">{{摘句上文}}</span><span leaf="" style="font-weight:700;color:#542C22;background-color:#F2DECB;padding:1px 2px;">{{关键词}}</span><span leaf="">{{摘句下文}}</span></p></section>
```

### 带出处的引语

保留原引号、引文范围和位置。无署名删末行，多段引文按原段数复制首段。

```html
<section data-jk-role="quote" style="border-top:1px solid #305572;border-bottom:1px solid #305572;background-color:#EDF0EF;color:#253936;padding:13px 15px;"><p style="margin:0;font-size:17px;text-align:center;"><span leaf="">{{引语原文}}</span></p>
<p style="margin:0;text-align:right;margin-top:6px;font-size:13px;"><span leaf="">{{出处或署名}}</span></p></section>
```

### 章间分隔

用于原文分隔或明确转场。相邻章题自带分隔时省去。

```html
<p style="margin:0;text-align:center;line-height:1;"><span leaf="" style="display:inline-block;vertical-align:middle;width:24%;height:1px;line-height:0;font-size:0;background-color:#234939;"><br></span><span leaf="" style="display:inline-block;vertical-align:middle;width:6px;height:6px;line-height:0;font-size:0;background-color:#B33B28;border-radius:0;margin:0 13px;"><br></span><span leaf="" style="display:inline-block;vertical-align:middle;width:24%;height:1px;line-height:0;font-size:0;background-color:#234939;"><br></span></p>
```

### 观察提示

已有提示、条件或说明时按原文使用。缺标签删首行，普通段落直接用连续正文。

```html
<section style="padding:12px 14px;background-color:#E4ECE3;color:#253936;border-bottom:2px solid #234939;"><p style="margin:0;margin-bottom:5px;font-size:15px;font-weight:700;"><span leaf="">{{提示标签}}</span></p>
<p style="margin:0;"><span leaf="">{{提示原文}}</span></p></section>
```

### 有序清单

每项一行，按原稿增减。有序列表保留编号，无序列表和任务项沿用原标记。

```html
<section data-jk-role="list"><p style="margin:0;padding:7px 0;border-bottom:1px solid #C5CFBF;"><span leaf="" style="font-family:Georgia,'Times New Roman',serif;font-weight:bold;color:#234939;">{{序号甲}}　</span><span leaf="">{{条目甲}}</span></p>
<p style="margin:0;padding:7px 0;border-bottom:1px solid #C5CFBF;"><span leaf="" style="font-family:Georgia,'Times New Roman',serif;font-weight:bold;color:#234939;">{{序号乙}}　</span><span leaf="">{{条目乙}}</span></p>
<p style="margin:0;padding:7px 0;border-bottom:1px solid #C5CFBF;"><span leaf="" style="font-family:Georgia,'Times New Roman',serif;font-weight:bold;color:#234939;">{{序号丙}}　</span><span leaf="">{{条目丙}}</span></p></section>
```

### 随图说明

单图或 GIF 原位自适应，逐图跟注。无图注删注释段，多幅图依次纵排。

```html
<section style="margin-bottom:16px;"><section style="line-height:0;padding:5px;border:1px solid #234939;border-radius:16px 0 16px 0;"><span leaf=""><img src="{{原图地址}}" alt="{{图片说明}}" style="display:block;max-width:100%;height:auto;margin:0 auto;border-radius:12px 0 12px 0;"></span></section><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#4F625B;text-align:center;padding-top:6px;"><span leaf="">{{图注与出处}}</span></p></section>
```

### 数据表

按列调整表头和每行单元格。逐条复制数据行，保留单位、比较条件和来源，无表注删末段。

```html
<table style="width:100%;border-collapse:collapse;table-layout:fixed;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;"><thead><tr><th style="background-color:#E4ECE3;color:#253936;font-weight:700;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{字段甲}}</span></th><th style="background-color:#E4ECE3;color:#253936;font-weight:700;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{字段乙}}</span></th><th style="background-color:#E4ECE3;color:#253936;font-weight:700;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{字段丙}}</span></th></tr></thead><tbody><tr><td style="color:#242C29;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{值甲}}</span></td><td style="color:#242C29;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{值乙}}</span></td><td style="color:#242C29;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #C5CFBF;padding:8px 3px;letter-spacing:0;"><span leaf="">{{值丙}}</span></td></tr></tbody></table>
<p style="font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#4F625B;margin:8px 0 15px;"><span leaf="">{{表注与来源}}</span></p>
```

### 行内代码

等宽 leaf 放回原段，保留正文尺寸和代码半角符号。

```html
<p style="margin:0;"><span leaf="">{{上文}}</span><span leaf="" style="font-family:Consolas,Menlo,monospace;background-color:#E4ECE3;color:#253936;">{{行内代码}}</span><span leaf="">{{下文}}</span></p>
```

### 围栏代码

每行一个 p。全角空格呈现缩进，空行在 leaf 内放 br。按原稿处理空行与缩进。

```html
<section style="padding:12px 13px;color:#253936;background-color:#E4ECE3;border-top:3px double #234939;"><p style="margin:0;font-size:14px;line-height:1.65;letter-spacing:0;"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;">{{代码行}}</span></p>
<p style="margin:0;font-size:14px;line-height:1.65;letter-spacing:0;"><span leaf=""><br></span></p>
<p style="margin:0;font-size:14px;line-height:1.65;letter-spacing:0;"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;">　{{缩进后的代码行}}</span></p></section>
```

### 作者与署名

按原位置排，缺项删对应行。尾部署名最多一组。

```html
<p style="margin:0;font-size:18px;line-height:1.6;color:#234939;font-weight:650;text-align:center;"><span leaf="">{{作者或机构}}</span></p>
<p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#4F625B;"><span leaf="">{{署名与出处}}</span></p>
```

### 收尾

原稿有独立结语时用一次，普通尾段沿用连续正文。

```html
<section style="margin-top:28px;"><p style="margin:0;text-align:center;line-height:1;"><span leaf="" style="display:inline-block;vertical-align:middle;width:24%;height:1px;line-height:0;font-size:0;background-color:#234939;"><br></span><span leaf="" style="display:inline-block;vertical-align:middle;width:6px;height:6px;line-height:0;font-size:0;background-color:#B33B28;border-radius:0;margin:0 13px;"><br></span><span leaf="" style="display:inline-block;vertical-align:middle;width:24%;height:1px;line-height:0;font-size:0;background-color:#234939;"><br></span></p>
<p style="margin:0;text-align:center;margin-top:13px;color:#234939;font-weight:600;"><span leaf="">{{结尾原文}}</span></p></section>
```

## 3. 文章骨架

双线花窗展名 → 编号索引 → 展柜分区 → 方印与展号 → 框中图版 → 连续正文 → 同柜参看或展品回查

入口先交代展名和引言。索引只列原稿给出的对应关系，编号沿用展签。每幅图后紧跟图注、作者、年代或媒材等已知记录，再排解说。长展号单独成行。回查表沿用正文编号，书目与署名保留原位。

在下面的单根版心内，用选好的组件整体替换示例正文段。配方帮助识别内容，标题、图文、引语、结尾与署名均沿用原稿顺序。缺少的可选区块直接跳过。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:24px 20px 30px;background-color:#F9F5E9;color:#242C29;font-family:'Songti SC',STSong,SimSun,serif;font-size:17px;line-height:1.85;letter-spacing:0.5px;overflow-wrap:break-word;">
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.85;margin-bottom:22px;"><span leaf="">{{正文段落}}</span></p>
</section>
```

## 4. 文章类型 → 组件配方表

| 文章类型 | 主力组件与顺序 | 频次、可选项和省略条件 |
| --- | --- | --- |
| 美术导览 | 双线花窗展名 → 展柜分区 → 方印与展号 → 框中图版 → 连续正文 | 每区一题，每件一组。有原始编号表才在入口放编号索引 |
| 器物图录 | 作品正题 → 框中图版 → 连续正文 → 同柜参看 | 每件只著录一次。单件无对照时省去参看，多件有原表可用展品回查 |
| 地方文化 | 双线花窗展名 → 章题 → 随图说明 → 连续正文 → 收尾 | 每处遗迹或每段史料独立一节。缺图就保留文字，有引文再放出处 |

## 5. Markdown → 组件映射表

| 原稿元素 | 使用组件 | 字段与缺项处理 |
| --- | --- | --- |
| `#` / title | 双线花窗展名或作品正题 | 保留主标题。栏目、期号、译名、导语按原稿选用，无题省略 |
| `##` / `###` | 章题、段内小题 | 对应已有标题，保留原层级和编号 |
| 普通正文 | 连续正文 | 每段原样放入一个 p，保留段间距 |
| 导语 / 摘要 / 结论 | 开篇导语、观察提示或连续正文 | 已有的导语随题头，带标签的摘要用提示，普通论述按正文排 |
| 分区 / 编号目录 | 展柜分区、编号索引 | 分区取原题，编号须与正文对应。无编号时保留目录文案 |
| 作品 / 属性 | 方印与展号、框中图版、图下著录 | 题名与展号按稿，媒材、年代、规格分别成行。缺图将著录独立排 |
| 跨作品对照 / 回查表 | 同柜参看、展品回查 | 短比较用参看，已成表才排回查。表头与项目逐列对应 |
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
