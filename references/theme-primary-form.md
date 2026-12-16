# 原色构成 · 钴蓝朱黄

版式 `theme-primary-form` · 默认配色 `primary-ink` · [完整组件样张](all-theme-preview.html?view=full#theme-primary-form) · [社区换书日](all-theme-preview.html#theme-primary-form) · [阅读灯对照](seven-studies.html#primary) · [换色试配](layout-palette-mixer.html)

### 理论来源与风格特点

借鉴包豪斯的几何构成与功能分区，用圆和方形定位章节，把操作步骤与分组证据放在各自的色块中。

**阅读任务**　用几何单元区分功能，让读者能从概念追到操作和证据。用圆、正方形和矩形建立题头。每章用相同几何单元定位，步骤与数据按功能分区，读者可以从章节编号直接找到操作和证据。

**手机与选型边界**　只讲单个对象的特征与实例可用「瑞士风格排版」。这里把对象拆成可独立查找的功能区，色块承担导航，正文按阅读顺序单列。题名长时把几何组单独放在题名后，留足整行宽度。

**配图**　清晰正视的主体和简洁的几何背景。用留白隔开轮廓，点睛色只落在关键部位。已有图片按原稿顺序放置。选择新配色时按[配图定义](illustration-guides.json)传递实际色值，设计来源、配图建议和样张说明留在正文之外。

## 1. 设计变量速查表

原配「钴蓝朱黄」取材于蓝色长条、朱红圆形和明黄方块共同组成的几何题头。钴蓝标出章节，朱红与明黄只做几何定位，蓝底编号用白字。换色时保留形态和字级，按[配色字段](palette-library.md#配色字段如何落到版式)复核每个组件实际承载面的前景色。

| 项目 | 原配值 | 配色字段 |
| --- | --- | --- |
| 主色 | `#153BB5` | `main` |
| 浅底 | `#E7EDFF` | `surface` |
| 点睛色 | `#DF381E` | `accent` |
| 页面底色 | `#FFFEF9` | `paper` |
| 正文色 | `#1B2027` | `ink` |
| 标题色 | `#153BB5` | `heading` |
| 图注色 | `#535A6A` | `caption` |
| 分隔线 | `#BCC8DF` | `rule` |
| 引文底色 | `#E7EDFF` | `quote` |
| 辅助线 | `#F4C82B` | `quoteLine` |
| 实底 | `#153BB5` | `strong` |
| 实底文字 | `#FFFFFF` | `inverse` |
| 浅卡文字 | `#1B2027` | `paleInk` |
| 关键词浅底 | `#FFE58B` | `keyword` |
| 浅底关键词文字 | `#241F10` | `keywordInk` |

| 项目 | 规格 |
| --- | --- |
| 版心 | 最大宽 677px，内距上 24px、左右 20px、下 28px。首行顶格，连续段落统一左齐 |
| 正文 | 17px，行高 1.8，字距 0.5px，段后 20px，章前另留 16px |
| 正文字体 | `-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif` |
| 标题 | 题名 24px／700，行高 1.42。章题 20px／700，行高 1.55。段内小题 18px。原配题名用 `#1B2027` 配 `#FFFEF9` |
| 辅文 | 图注 13px，紧随图片，间距 8px。说明 14px，表格 15px。行内代码随正文，独立代码 14px，使用 `Menlo,Consolas,monospace` |
| 对齐与分组 | 题名在左，几何块在右，圆方编号与正文共用左轴。 |
| 装饰与明暗 | 圆与方并置，主色长条压在下方。章节单元交替，步骤只点亮一项。半径仅用于圆形编号与关键词。无阴影、无渐变。浅色 · 冰蓝辅助面 |
| 适用范围 | 设计拆解、原理科普、课堂实验。建议 700–2,000 字，依原稿调整 |

原配对比度按实际前景和背景计算。正文 16.22∶1，题名 16.22∶1，图注 6.84∶1，辅助面 14.00∶1，浅底关键词 13.17∶1。换色后复核文字与所在底色，普通文字至少 4.5∶1。

## 2. 组件 HTML

组件依赖第 3 章的根版心。按原稿替换双花括号中的字段，转义文本与地址，删除空字段及相邻装饰。每个主标题至多一次，数字与强色判断合计控制在五处内。段落关键词按语义选择，全文只用一对浅底与文字色。

辅助黄对应 `quoteLine`，用于几何方块和步骤提示。浅黄上用深字。章题单数用圆形，双数撤掉编号的 `border-radius:50%` 变回方形。章节编号的底色随主色重配，前景不足时切换深字或反白。保留原稿编号，若无编号且要求逐字照录，撤掉数字，仅留无字几何块。

### 01　几何题头

栏目、期次均可选。无栏目资料时移除整行和关联分隔。题名按原稿语义断行，长标题允许自然折行。

```html
<section style="margin-bottom:20px;" data-jk-role="anchor"><section style="display:flex;justify-content:space-between;align-items:center;font:600 13px/1.6 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;letter-spacing:1px;color:#153BB5;border-bottom:2px solid #1B2027;padding-bottom:8px;"><span leaf="">{{栏目}}</span><span leaf="">{{期次}}</span></section><section style="display:flex;align-items:center;justify-content:space-between;margin-top:20px;"><h2 style="margin:0;font-size:24px;font-weight:700;line-height:1.42;letter-spacing:0.5px;text-wrap:balance;flex:1;"><span leaf="">{{主标题}}</span></h2><section style="flex:0 0 84px;"><section style="display:flex;"><section style="font-size:0;line-height:0;width:42px;height:42px;border-radius:50%;background-color:#DF381E;"><span leaf=""><br></span></section><section style="font-size:0;line-height:0;width:42px;height:42px;background-color:#F4C82B;"><span leaf=""><br></span></section></section><section style="font-size:0;line-height:0;height:30px;background-color:#153BB5;"><span leaf=""><br></span></section></section></section></section>
```

### 02　观察导语

仅用于已有导语。普通开头直接使用连续正文。

```html
<p style="margin:0;margin-bottom:20px;line-height:1.8;"><span leaf="">{{导语}}</span></p>
```

### 03　署名与日期

作者和时间按原稿顺序放置，缺项连同分隔符一起删去。

```html
<p style="margin:0;margin:8px 0 20px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#535A6A;" data-jk-role="caption"><span leaf="">{{作者与日期}}</span></p>
```

### 04　圆方章题

每节一次。按原编号或确认的章节顺序排。无需编号时连同号码的容器一起省略。

```html
<section style="padding-top:16px;margin-bottom:20px;"><h3 style="margin:0;text-wrap:balance;font:700 20px/1.55 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#153BB5;"><span leaf="" style="display:inline-block;text-align:center;font:700 14px/32px Menlo,Consolas,monospace;width:32px;margin-right:12px;background-color:#153BB5;color:#FFFFFF;border-radius:50%;">{{章节号}}</span><span leaf="">{{章题}}</span></h3></section>
```

### 05　段内小题

用于原有三级标题，紧随其后排正文。

```html
<p style="margin:0;margin:12px 0 8px;font-size:18px;line-height:1.55;font-weight:700;color:#153BB5;"><span leaf="">{{段内小题}}</span></p>
```

### 06　连续正文

一段一个 p，去掉仅用于缩进的空格。

```html
<p style="margin:0;margin-bottom:20px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{普通正文}}</span></p>
```

### 07　普通重点

沿用周围字号和底色，保留原句。

```html
<p style="margin:0;margin-bottom:20px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{前文}}</span><span leaf="" style="font-weight:700;">{{重点}}</span><span leaf="">{{后文}}</span></p>
```

### 08　浅底关键词

短语加粗，前后无文字时移除空 leaf。可与普通重点择一。

```html
<p style="margin:0;margin-bottom:20px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{前文}}</span><span leaf="" data-jk-role="keyword" style="font-weight:700;padding:1px 3px;border-radius:2px;background-color:#FFE58B;color:#241F10;">{{关键词}}</span><span leaf="">{{后文}}</span></p>
```

### 09　原声与出处

一处引语一组。引文照录，未提供来源时省略最后的出处段。

```html
<section style="margin-bottom:20px;"><p style="margin:0;margin:24px 0;font-size:17px;font-weight:600;color:#153BB5;background-color:#E7EDFF;border-left:4px solid #DF381E;padding:16px;"><span leaf="">{{引文}}</span></p><p style="margin:0;margin-top:-12px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#535A6A;"><span leaf="">{{出处}}</span></p></section>
```

### 10　全景与图注

保留原图、说明、图注和出处。无图注删图注段。素材未提供时标注缺失位置给用户，不补写图。

```html
<section style="margin:20px 0 20px;"><span leaf=""><img src="{{图片地址}}" alt="{{图片说明}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span><p style="margin:0;margin-top:8px;font:400 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#535A6A;" data-jk-role="caption"><span leaf="">{{图注}}</span></p></section>
```

### 11　功能分区

按原稿的两部分内容分组，只有单段时用连续正文。这里把对象拆成可独立查找的功能区，色块承担导航，正文按阅读顺序单列。

```html
<section style="margin:16px 0;border-top:3px solid #153BB5;padding-top:8px;"><section style="display:flex;align-items:center;margin-bottom:8px;"><section style="font-size:0;line-height:0;flex:0 0 12px;height:12px;background-color:#DF381E;margin-right:8px;"><span leaf=""><br></span></section><p style="margin:0;font-weight:700;color:#153BB5;"><span leaf="">{{条目标题}}</span></p></section><p style="margin:0;text-align:left;"><span leaf="">{{条目内容}}</span></p></section>
```

### 12　准备提示

仅用原有的提示标题与说明，避免相邻重复提示。

```html
<section style="margin:16px 0;padding:12px 16px;background-color:#E7EDFF;"><p style="margin:0;margin-bottom:4px;font-weight:700;color:#153BB5;"><span leaf="">{{提示标题}}</span></p><p style="margin:0;text-align:left;"><span leaf="">{{提示正文}}</span></p></section>
```

### 13　条件限制

对应原有限制条件。缺条件标题时沿用正文。

```html
<section style="margin:16px 0;padding:12px 16px;border:1px solid #153BB5;"><p style="margin:0;margin-bottom:4px;font-weight:700;color:#153BB5;"><span leaf="">{{条件}}</span></p><p style="margin:0;text-align:left;"><span leaf="">{{限制}}</span></p></section>
```

### 14　无序要点

每项重复一次，换行保持文字列齐左。

```html
<section style="display:flex;align-items:flex-start;margin-bottom:12px;"><span leaf="" style="flex:0 0 24px;font-weight:600;color:#153BB5;">•</span><p style="margin:0;flex:1;min-width:0;"><span leaf="">{{要点}}</span></p></section>
```

### 15　核对清单

逐条保留原有状态。没有完成状态时改用无序要点。

```html
<section style="display:flex;align-items:flex-start;margin-bottom:12px;"><span leaf="" style="flex:0 0 24px;font-weight:600;color:#153BB5;">{{状态}}</span><p style="margin:0;flex:1;min-width:0;"><span leaf="">{{核对项}}</span></p></section>
```

### 16　色块步骤

逐步重复，保留原序号。动作名缺失时去掉粗体行，操作正文保持原意。原配第二步可单独用 `#F4C82B` 底和 `#1B2027` 字，其余序号沿用蓝底白字。

```html
<section style="margin-bottom:20px;"><section style="display:flex;align-items:flex-start;margin-top:16px;"><span leaf="" style="display:block;text-align:center;flex:0 0 28px;font:600 15px/28px Menlo,Consolas,monospace;margin-right:12px;background-color:#153BB5;color:#FFFFFF;">{{序号}}</span><p style="margin:0;flex:1;min-width:0;"><span leaf="" style="display:block;font-weight:700;">{{动作名}}</span><span leaf="">{{操作内容}}</span></p></section></section>
```

### 17　单项指标

每组取一个核心数字。保留原单位、样本和时间条件。

```html
<section style="margin:16px 0;padding:12px 0;border-top:2px solid #153BB5;border-bottom:1px solid #BCC8DF;" data-jk-role="anchor"><p style="margin:0;font:700 22px/1.6 Menlo,Consolas,monospace;color:#153BB5;" data-jk-role="metric"><span leaf="">{{读数与单位}}</span></p><p style="margin:0;margin-top:4px;"><span leaf="">{{统计条件}}</span></p></section>
```

### 18　分组证据表

按行复制 tbody 里的 tr，保留原表头与单位。文字列左齐，长读数可单列。

```html
<table style="width:100%;table-layout:fixed;border-collapse:collapse;font:400 15px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;letter-spacing:0;"><thead><tr><th scope="col" style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:left;width:36%;border-bottom:1px solid #BCC8DF;background-color:#E7EDFF;color:#1B2027;"><span leaf="">{{项目}}</span></th><th scope="col" style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #BCC8DF;background-color:#E7EDFF;color:#1B2027;"><span leaf="">{{基准}}</span></th><th scope="col" style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #BCC8DF;background-color:#E7EDFF;color:#1B2027;"><span leaf="">{{对照}}</span></th></tr></thead><tbody><tr><td style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:left;width:36%;border-bottom:1px solid #BCC8DF;"><span leaf="">{{指标}}</span></td><td style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #BCC8DF;"><span leaf="" style="font-family:Menlo,Consolas,monospace;font-weight:700;color:#153BB5;white-space:nowrap;">{{数值甲}}</span></td><td style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #BCC8DF;"><span leaf="" style="font-family:Menlo,Consolas,monospace;font-weight:700;color:#153BB5;white-space:nowrap;">{{数值乙}}</span></td></tr></tbody></table>
```

### 19　口径小注

紧随对应数据或图表，列出原有来源、时间和边界。

```html
<p style="margin:0;margin:8px 0 20px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#535A6A;" data-jk-role="caption"><span leaf="">{{口径与来源}}</span></p>
```

### 20　短问答

保持问题和回答对应。独立设问用普通段落。

```html
<section style="padding:12px 0;border-top:1px solid #BCC8DF;"><p style="margin:0;font-weight:700;color:#153BB5;"><span leaf="">{{问题}}</span></p><p style="margin:0;margin-top:4px;"><span leaf="">{{回答}}</span></p></section>
```

### 21　行内代码

直接使用原文字符，保持与所在段落同字号。

```html
<p style="margin:0;margin-bottom:20px;"><span leaf="">{{前文}}</span><span leaf="" style="font-family:Menlo,Consolas,monospace;padding:0 3px;background-color:#E7EDFF;">{{代码}}</span><span leaf="">{{后文}}</span></p>
```

### 22　围栏代码

每行一个零外距段，按实际层级保留缩进，空行使用带 br 的 leaf。

```html
<section style="margin:16px 0;padding:12px 16px;font-size:14px;line-height:1.7;letter-spacing:0;background-color:#E7EDFF;overflow-wrap:anywhere;"><p style="margin:0"><span leaf="" style="font-family:Menlo,Consolas,monospace;">{{首行代码}}</span></p><p style="margin:0"><span leaf="" style="font-family:Menlo,Consolas,monospace;">　　{{缩进代码}}</span></p></section>
```

### 23　节间短线

章节变换已经明晰时可省略。

```html
<section style="font-size:0;line-height:0;height:2px;width:36px;background-color:#DF381E;margin:24px 0;"><span leaf=""><br></span></section>
```

### 24　几何小结

仅处理原稿已有的结尾或提问，最后一段保持原意，已有转场线时不再另画。

```html
<section style="font-size:0;line-height:0;height:2px;width:36px;background-color:#DF381E;margin:24px 0;"><span leaf=""><br></span></section><p style="margin:0;margin-bottom:20px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{原稿末段}}</span></p>
```

### 25　作者署名

保留原署名与来源。开头已经出现的署名无需重复。

```html
<p style="margin:0;margin:8px 0 20px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#535A6A;font-size:13px;border-top:1px solid #BCC8DF;padding-top:8px;" data-jk-role="caption"><span leaf="">{{署名与资料出处}}</span></p>
```

## 3. 文章骨架

几何题头 → 现场叙述 → 色块步骤 → 分组比较

用圆、正方形和矩形建立题头。每章用相同几何单元定位，步骤与数据按功能分区，读者可以从章节编号直接找到操作和证据。原稿顺序优先。署名、引文与原图跟随其对应内容。缺标题、图版或数据时撤去该组，保留后续原稿。末段无结论时不补写。下方示例只放一段，可在根节点内依次换入上方的组件。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:24px 20px 28px;background-color:#FFFEF9;color:#1B2027;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.8;letter-spacing:0.5px;text-align:left;text-indent:0;overflow-wrap:break-word;">
<p style="margin:0;margin-bottom:20px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{普通正文}}</span></p>
</section>
```

## 4. 文章类型 → 组件配方表

| 文章类型 | 主力组件与顺序 | 频次、可选项及省略条件 |
| --- | --- | --- |
| 设计拆解 | 几何题头 → 全景与图注 → 功能分区 → 几何小结 | 每个功能一组。主图只用原有图，缺图时从文字条目开始。 |
| 原理科普 | 观察导语 → 圆方章题 → 功能分区 → 原声与出处 → 分组证据表 | 一章只讲一个关系。引文和数据分别有来源才使用。 |
| 课堂实验 | 几何题头 → 准备提示 → 色块步骤 → 单项指标 → 口径小注 | 每步一项动作。条件不足时只保留原始记录，省略指标。 |

## 5. Markdown → 组件映射表

| 原稿元素 | 对应组件 | 字段与缺项处理 |
| --- | --- | --- |
| `#` / title | 几何题头 | 题名原样保留，栏目与期次可省。无题直接从首块开始。 |
| `##` / `###` | 圆方章题、段内小题 | 区分层级，保留原有章号，不重复编号。 |
| 导语 / 摘要 | 观察导语 | 只用开头原有文字，首段为普通叙述时照常排。 |
| 普通正文 | 连续正文 | 每段独立，17px、行高 1.8、段后 20px。 |
| 加粗 / 下划线 / 高亮 | 普通重点、浅底关键词 | 一般强调用纯粗体，关键词用唯一浅底加粗。 |
| 题记 / 引文 | 原声与出处 | 保留原文范围和位置，缺来源时省来源段。 |
| 图片 / GIF / 图注 | 全景与图注 | 原图原序，图注随图。无图不造图。 |
| 设计拆解的成组条目 | 功能分区 | 短标题和原稿说明一一对应。长段回到正文。 |
| 有序列表 / 流程 | 色块步骤 | 保留原顺序，动作、条件、结果据实排布。 |
| 无序列表 / 任务列表 | 无序要点、核对清单 | 无完成状态时使用普通项目符号。 |
| 提示 / 风险 / 问答 | 准备提示、条件限制、短问答 | 保留原有条件和问答关系，缺字段用普通段落。 |
| 数据 / 表格 / 来源 | 单项指标、分组证据表、口径小注 | 数值与单位对应，原始记录缺失时不作推算。 |
| 行内代码 | 行内代码 | 代码使用等宽字，保留半角字符。 |
| 代码围栏 | 围栏代码 | 逐行排。保留空行和语义缩进。 |
| 分隔线 | 节间短线 | 只作节间转场，与章题择一。 |
| 署名 / 日期 / 链接 | 署名与日期、作者署名或连续正文 | 保留名称、网址和原出处，不添加作者资料。 |
| 结尾 / 互动 | 几何小结 | 保留原末段，原稿没有互动时省略。 |
