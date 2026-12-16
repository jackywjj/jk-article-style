# 清水构筑 · 水泥暖褐

版式 `theme-concrete-space` · 默认配色 `cement-umber` · [完整组件样张](all-theme-preview.html?view=full#theme-concrete-space) · [社区换书日](all-theme-preview.html#theme-concrete-space) · [阅读灯对照](seven-studies.html#concrete) · [换色试配](layout-palette-mixer.html)

### 理论来源与风格特点

借鉴清水混凝土的留缝、进深和体块比例，以窄题签引入宽正文，用错落的色面转场，独立浅底承接现场批注。

**阅读任务**　借题签、留缝和批注表现从入口到室内的视点变化。采用窄题签与宽阔正文，留白模拟从入口进入室内。章节通过高低错落的灰面和留缝转场，引文退入独立的浅色内墙。

**手机与选型边界**　「地中海拱窗路书」按路线和站点组织。本版按观察距离和视点转场。只移动图版、题签和分隔面，普通段落保持顶格。平面图或长图窄屏可铺满内容区，保留图例和比例信息。

**配图**　平视空间，侧面的漫射天光照出浅灰表面。保留人的尺度和材质接缝，避免夸张的广角。已有图片按原稿顺序放置。选择新配色时按[配图定义](illustration-guides.json)传递实际色值，设计来源、配图建议和样张说明留在正文之外。

## 1. 设计变量速查表

原配「水泥暖褐」取材于清水混凝土的冷灰留缝和木质构件的暖褐断面。用深灰定边线，浅灰分开体块，一处暖褐提示转场。换色时保留形态和字级，按[配色字段](palette-library.md#配色字段如何落到版式)复核每个组件实际承载面的前景色。

| 项目 | 原配值 | 配色字段 |
| --- | --- | --- |
| 主色 | `#303C3C` | `main` |
| 浅底 | `#E2E3DE` | `surface` |
| 点睛色 | `#81502D` | `accent` |
| 页面底色 | `#F4F3EF` | `paper` |
| 正文色 | `#252827` | `ink` |
| 标题色 | `#303C3C` | `heading` |
| 图注色 | `#535D58` | `caption` |
| 分隔线 | `#ABB1AB` | `rule` |
| 引文底色 | `#E2E3DE` | `quote` |
| 辅助线 | `#81502D` | `quoteLine` |
| 实底 | `#303C3C` | `strong` |
| 实底文字 | `#FFFFFF` | `inverse` |
| 浅卡文字 | `#252827` | `paleInk` |
| 关键词浅底 | `#E3D5C2` | `keyword` |
| 浅底关键词文字 | `#312319` | `keywordInk` |

| 项目 | 规格 |
| --- | --- |
| 版心 | 最大宽 677px，内距上 24px、左右 20px、下 28px。首行顶格，连续段落统一左齐 |
| 正文 | 17px，行高 1.9，字距 0.5px，段后 24px，章前另留 32px |
| 正文字体 | `-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif` |
| 标题 | 题名 24px／700，行高 1.42。章题 20px／700，行高 1.55。段内小题 18px。原配题名用 `#252827` 配 `#F4F3EF` |
| 辅文 | 图注 13px，紧随图片，间距 8px。说明 14px，表格 15px。行内代码随正文，独立代码 14px，使用 `Menlo,Consolas,monospace` |
| 对齐与分组 | 入口题签向内留 16px，图面留 24px，文字段落回到统一左轴。 |
| 装饰与明暗 | 8px 题签竖边，底部横梁短收。错缝章题与浅色批注沿纵向展开。直角体块，关键词 2px。无阴影、无渐变。浅色 · 浅水泥辅助面 |
| 适用范围 | 空间纪行、建筑案例、展厅导览。建议 800–2,600 字，依原稿调整 |

原配对比度按实际前景和背景计算。正文 13.40∶1，题名 13.40∶1，图注 6.15∶1，辅助面 11.53∶1，浅底关键词 10.51∶1。换色后复核文字与所在底色，普通文字至少 4.5∶1。

## 2. 组件 HTML

组件依赖第 3 章的根版心。按原稿替换双花括号中的字段，转义文本与地址，删除空字段及相邻装饰。每个主标题至多一次，数字与强色判断合计控制在五处内。段落关键词按语义选择，全文只用一对浅底与文字色。

入口竖线和错位平面不占用段首字符。小图保留原宽。需要辨认图中文字时可去掉图版内距和装饰底边。

### 01　入口题签

栏目、期次均可选。无栏目资料时移除整行和关联分隔。题名按原稿语义断行，长标题允许自然折行。

```html
<section style="margin-bottom:24px;" data-jk-role="anchor"><section style="padding:8px 0 0 16px;border-left:8px solid #303C3C;"><section style="display:flex;justify-content:space-between;align-items:center;font:600 13px/1.6 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;letter-spacing:1px;color:#535D58;"><span leaf="">{{栏目}}</span><span leaf="">{{期次}}</span></section><h2 style="margin:0;font-size:24px;font-weight:700;line-height:1.42;letter-spacing:0.5px;text-wrap:balance;margin-top:36px;"><span leaf="">{{主标题}}</span></h2></section><section style="font-size:0;line-height:0;height:10px;margin:16px 0 0 24px;background-color:#E2E3DE;border-right:40px solid #81502D;"><span leaf=""><br></span></section></section>
```

### 02　观察导语

仅用于已有导语。普通开头直接使用连续正文。

```html
<p style="margin:0;margin-bottom:24px;line-height:1.9;"><span leaf="">{{导语}}</span></p>
```

### 03　署名与日期

作者和时间按原稿顺序放置，缺项连同分隔符一起删去。

```html
<p style="margin:0;margin:8px 0 24px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#535D58;" data-jk-role="caption"><span leaf="">{{作者与日期}}</span></p>
```

### 04　错缝章题

每节一次。按原编号或确认的章节顺序排。无需编号时连同号码的容器一起省略。

```html
<section style="padding-top:32px;margin-bottom:24px;"><section style="margin-right:12px;background-color:#E2E3DE;padding:16px 12px;"><h3 style="margin:0;text-wrap:balance;font:700 20px/1.55 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#303C3C;"><span leaf="" style="display:inline-block;text-align:center;font:700 14px/32px Menlo,Consolas,monospace;width:32px;margin-right:12px;border-right:1px solid #ABB1AB;padding-right:8px;">{{章节号}}</span><span leaf="">{{章题}}</span></h3></section></section>
```

### 05　段内小题

用于原有三级标题，紧随其后排正文。

```html
<p style="margin:0;margin:12px 0 8px;font-size:18px;line-height:1.55;font-weight:700;color:#303C3C;"><span leaf="">{{段内小题}}</span></p>
```

### 06　连续正文

一段一个 p，去掉仅用于缩进的空格。

```html
<p style="margin:0;margin-bottom:24px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{普通正文}}</span></p>
```

### 07　普通重点

沿用周围字号和底色，保留原句。

```html
<p style="margin:0;margin-bottom:24px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{前文}}</span><span leaf="" style="font-weight:700;">{{重点}}</span><span leaf="">{{后文}}</span></p>
```

### 08　浅底关键词

短语加粗，前后无文字时移除空 leaf。可与普通重点择一。

```html
<p style="margin:0;margin-bottom:24px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{前文}}</span><span leaf="" data-jk-role="keyword" style="font-weight:700;padding:1px 3px;border-radius:2px;background-color:#E3D5C2;color:#312319;">{{关键词}}</span><span leaf="">{{后文}}</span></p>
```

### 09　原声与出处

一处引语一组。引文照录，未提供来源时省略最后的出处段。

```html
<section style="margin-bottom:24px;"><p style="margin:0;margin:24px 0;font-size:17px;font-weight:600;color:#303C3C;background-color:#E2E3DE;border-left:4px solid #81502D;padding:16px;"><span leaf="">{{引文}}</span></p><p style="margin:0;margin-top:-12px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#535D58;"><span leaf="">{{出处}}</span></p></section>
```

### 10　全景与图注

保留原图、说明、图注和出处。无图注删图注段。素材未提供时标注缺失位置给用户，不补写图。

```html
<section style="margin:20px 0 24px;"><section style="border-bottom:12px solid #E2E3DE;padding-left:24px;"><span leaf=""><img src="{{图片地址}}" alt="{{图片说明}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span></section><p style="margin:0;margin-top:8px;font:400 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#535D58;" data-jk-role="caption"><span leaf="">{{图注}}</span></p></section>
```

### 11　空间批注

按原稿的两部分内容分组，只有单段时用连续正文。本版按观察距离和视点转场。

```html
<section style="margin:16px 0 24px;"><section style="margin-right:24px;background-color:#E2E3DE;padding:8px 16px;margin-bottom:12px;border-left:6px solid #303C3C;"><span leaf="">{{条目标题}}</span></section><p style="margin:0;text-align:left;"><span leaf="">{{条目内容}}</span></p></section>
```

### 12　准备提示

仅用原有的提示标题与说明，避免相邻重复提示。

```html
<section style="margin:16px 0;padding:12px 16px;background-color:#E2E3DE;"><p style="margin:0;margin-bottom:4px;font-weight:700;color:#303C3C;"><span leaf="">{{提示标题}}</span></p><p style="margin:0;text-align:left;"><span leaf="">{{提示正文}}</span></p></section>
```

### 13　条件限制

对应原有限制条件。缺条件标题时沿用正文。

```html
<section style="margin:16px 0;padding:12px 16px;border:1px solid #303C3C;"><p style="margin:0;margin-bottom:4px;font-weight:700;color:#303C3C;"><span leaf="">{{条件}}</span></p><p style="margin:0;text-align:left;"><span leaf="">{{限制}}</span></p></section>
```

### 14　无序要点

每项重复一次，换行保持文字列齐左。

```html
<section style="display:flex;align-items:flex-start;margin-bottom:12px;"><span leaf="" style="flex:0 0 24px;font-weight:600;color:#303C3C;">•</span><p style="margin:0;flex:1;min-width:0;"><span leaf="">{{要点}}</span></p></section>
```

### 15　核对清单

逐条保留原有状态。没有完成状态时改用无序要点。

```html
<section style="display:flex;align-items:flex-start;margin-bottom:12px;"><span leaf="" style="flex:0 0 24px;font-weight:600;color:#303C3C;">{{状态}}</span><p style="margin:0;flex:1;min-width:0;"><span leaf="">{{核对项}}</span></p></section>
```

### 16　体块动线

逐步重复，保留原序号。动作名缺失时去掉粗体行，操作正文保持原意。

```html
<section style="margin-bottom:24px;"><section style="display:flex;align-items:flex-start;margin-top:8px;padding:14px;background-color:#E2E3DE;"><span leaf="" style="display:block;text-align:center;flex:0 0 28px;font:600 15px/28px Menlo,Consolas,monospace;margin-right:12px;border-right:1px solid #ABB1AB;">{{序号}}</span><p style="margin:0;flex:1;min-width:0;"><span leaf="" style="display:block;font-weight:700;">{{动作名}}</span><span leaf="">{{操作内容}}</span></p></section></section>
```

### 17　单项指标

每组取一个核心数字。保留原单位、样本和时间条件。

```html
<section style="margin:16px 0;padding:12px 0;border-top:2px solid #303C3C;border-bottom:1px solid #ABB1AB;" data-jk-role="anchor"><p style="margin:0;font:700 22px/1.6 Menlo,Consolas,monospace;color:#303C3C;" data-jk-role="metric"><span leaf="">{{读数与单位}}</span></p><p style="margin:0;margin-top:4px;"><span leaf="">{{统计条件}}</span></p></section>
```

### 18　场地记录表

按行复制 tbody 里的 tr，保留原表头与单位。文字列左齐，长读数可单列。

```html
<table style="width:100%;table-layout:fixed;border-collapse:collapse;font:400 15px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;letter-spacing:0;"><thead><tr><th scope="col" style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:left;width:36%;border-bottom:1px solid #ABB1AB;background-color:#E2E3DE;color:#252827;"><span leaf="">{{项目}}</span></th><th scope="col" style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #ABB1AB;background-color:#E2E3DE;color:#252827;"><span leaf="">{{基准}}</span></th><th scope="col" style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #ABB1AB;background-color:#E2E3DE;color:#252827;"><span leaf="">{{对照}}</span></th></tr></thead><tbody><tr><td style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:left;width:36%;border-bottom:1px solid #ABB1AB;"><span leaf="">{{指标}}</span></td><td style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #ABB1AB;"><span leaf="" style="font-family:Menlo,Consolas,monospace;font-weight:700;color:#303C3C;white-space:nowrap;">{{数值甲}}</span></td><td style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #ABB1AB;"><span leaf="" style="font-family:Menlo,Consolas,monospace;font-weight:700;color:#303C3C;white-space:nowrap;">{{数值乙}}</span></td></tr></tbody></table>
```

### 19　口径小注

紧随对应数据或图表，列出原有来源、时间和边界。

```html
<p style="margin:0;margin:8px 0 24px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#535D58;" data-jk-role="caption"><span leaf="">{{口径与来源}}</span></p>
```

### 20　短问答

保持问题和回答对应。独立设问用普通段落。

```html
<section style="padding:12px 0;border-top:1px solid #ABB1AB;"><p style="margin:0;font-weight:700;color:#303C3C;"><span leaf="">{{问题}}</span></p><p style="margin:0;margin-top:4px;"><span leaf="">{{回答}}</span></p></section>
```

### 21　行内代码

直接使用原文字符，保持与所在段落同字号。

```html
<p style="margin:0;margin-bottom:24px;"><span leaf="">{{前文}}</span><span leaf="" style="font-family:Menlo,Consolas,monospace;padding:0 3px;background-color:#E2E3DE;">{{代码}}</span><span leaf="">{{后文}}</span></p>
```

### 22　围栏代码

每行一个零外距段，按实际层级保留缩进，空行使用带 br 的 leaf。

```html
<section style="margin:16px 0;padding:12px 16px;font-size:14px;line-height:1.7;letter-spacing:0;background-color:#E2E3DE;overflow-wrap:anywhere;"><p style="margin:0"><span leaf="" style="font-family:Menlo,Consolas,monospace;">{{首行代码}}</span></p><p style="margin:0"><span leaf="" style="font-family:Menlo,Consolas,monospace;">　　{{缩进代码}}</span></p></section>
```

### 23　节间短线

章节变换已经明晰时可省略。

```html
<section style="font-size:0;line-height:0;height:2px;width:36px;background-color:#81502D;margin:24px 0;"><span leaf=""><br></span></section>
```

### 24　离场回望

仅处理原稿已有的结尾或提问，最后一段保持原意，已有转场线时不再另画。

```html
<section style="font-size:0;line-height:0;height:2px;width:36px;background-color:#81502D;margin:24px 0;"><span leaf=""><br></span></section><p style="margin:0;margin-bottom:24px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{原稿末段}}</span></p>
```

### 25　作者署名

保留原署名与来源。开头已经出现的署名无需重复。

```html
<p style="margin:0;margin:8px 0 24px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#535D58;font-size:13px;border-top:1px solid #ABB1AB;padding-top:8px;" data-jk-role="caption"><span leaf="">{{署名与资料出处}}</span></p>
```

## 3. 文章骨架

入口留缝 → 空间全景 → 体块分段 → 现场批注

采用窄题签与宽阔正文，留白模拟从入口进入室内。章节通过高低错落的灰面和留缝转场，引文退入独立的浅色内墙。原稿顺序优先。署名、引文与原图跟随其对应内容。缺标题、图版或数据时撤去该组，保留后续原稿。末段无结论时不补写。下方示例只放一段，可在根节点内依次换入上方的组件。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:24px 20px 28px;background-color:#F4F3EF;color:#252827;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.9;letter-spacing:0.5px;text-align:left;text-indent:0;overflow-wrap:break-word;">
<p style="margin:0;margin-bottom:24px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{普通正文}}</span></p>
</section>
```

## 4. 文章类型 → 组件配方表

| 文章类型 | 主力组件与顺序 | 频次、可选项及省略条件 |
| --- | --- | --- |
| 空间纪行 | 入口题签 → 全景与图注 → 错缝章题 → 空间批注 → 离场回望 | 每次转换视点可用一章。没有图片时保留现场叙述。 |
| 建筑案例 | 入口题签 → 观察导语 → 空间批注 → 场地记录表 → 口径小注 | 材料、尺度与现场观察成组。不同量纲分列，缺数据时用文字。 |
| 展厅导览 | 入口题签 → 体块动线 → 全景与图注 → 准备提示 → 离场回望 | 每一处空间只列一次。无动线时省略步骤，有原图时随文放置。 |

## 5. Markdown → 组件映射表

| 原稿元素 | 对应组件 | 字段与缺项处理 |
| --- | --- | --- |
| `#` / title | 入口题签 | 题名原样保留，栏目与期次可省。无题直接从首块开始。 |
| `##` / `###` | 错缝章题、段内小题 | 区分层级，保留原有章号，不重复编号。 |
| 导语 / 摘要 | 观察导语 | 只用开头原有文字，首段为普通叙述时照常排。 |
| 普通正文 | 连续正文 | 每段独立，17px、行高 1.9、段后 24px。 |
| 加粗 / 下划线 / 高亮 | 普通重点、浅底关键词 | 一般强调用纯粗体，关键词用唯一浅底加粗。 |
| 题记 / 引文 | 原声与出处 | 保留原文范围和位置，缺来源时省来源段。 |
| 图片 / GIF / 图注 | 全景与图注 | 原图原序，图注随图。无图不造图。 |
| 空间纪行的成组条目 | 空间批注 | 短标题和原稿说明一一对应。长段回到正文。 |
| 有序列表 / 流程 | 体块动线 | 保留原顺序，动作、条件、结果据实排布。 |
| 无序列表 / 任务列表 | 无序要点、核对清单 | 无完成状态时使用普通项目符号。 |
| 提示 / 风险 / 问答 | 准备提示、条件限制、短问答 | 保留原有条件和问答关系，缺字段用普通段落。 |
| 数据 / 表格 / 来源 | 单项指标、场地记录表、口径小注 | 数值与单位对应，原始记录缺失时不作推算。 |
| 行内代码 | 行内代码 | 代码使用等宽字，保留半角字符。 |
| 代码围栏 | 围栏代码 | 逐行排。保留空行和语义缩进。 |
| 分隔线 | 节间短线 | 只作节间转场，与章题择一。 |
| 署名 / 日期 / 链接 | 署名与日期、作者署名或连续正文 | 保留名称、网址和原出处，不添加作者资料。 |
| 结尾 / 互动 | 离场回望 | 保留原末段，原稿没有互动时省略。 |
