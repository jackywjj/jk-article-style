# 微光展台 · 象牙浅铜

版式 `theme-soft-plinth` · 默认配色 `ivory-bronze` · [完整组件样张](all-theme-preview.html?view=full#theme-soft-plinth) · [社区换书日](all-theme-preview.html#theme-soft-plinth) · [阅读灯对照](seven-studies.html#plinth) · [换色试配](layout-palette-mixer.html)

### 理论来源与风格特点

借鉴工业产品摄影的单品展台与材质特写，让展签和全貌成组，短注紧跟局部图，最后回到使用场景。

**阅读任务**　先看一件物品的全貌，再对照细节、工艺与使用情境。以完整物件为中心，展签和照片组成一组。短注紧跟图像，操作拆成独立的观察点，最后回到使用场景。

**手机与选型边界**　「中式花窗展签」方便逐件检索。本版围绕一件物品展开。边缘含文字、标注或关键轮廓的图片使用直边原图配浅色底座，禁止裁掉内容。无局部图时只排原有文字。

**配图**　柔和侧逆光勾出物件的轮廓，保留真实材质。主体四周留白，微距图只突出一个连接处。已有图片按原稿顺序放置。选择新配色时按[配图定义](illustration-guides.json)传递实际色值，设计来源、配图建议和样张说明留在正文之外。

## 1. 设计变量速查表

原配「象牙浅铜」取材于单品展台上的象牙白背景、铜色轮廓和浅暖投影。象牙白围住主体，淡米色托住图版，深铜色用于题名。换色时保留形态和字级，按[配色字段](palette-library.md#配色字段如何落到版式)复核每个组件实际承载面的前景色。

| 项目 | 原配值 | 配色字段 |
| --- | --- | --- |
| 主色 | `#71482E` | `main` |
| 浅底 | `#F3ECE2` | `surface` |
| 点睛色 | `#98602C` | `accent` |
| 页面底色 | `#FFFDF9` | `paper` |
| 正文色 | `#322B23` | `ink` |
| 标题色 | `#71482E` | `heading` |
| 图注色 | `#715F4C` | `caption` |
| 分隔线 | `#CCB99D` | `rule` |
| 引文底色 | `#F3ECE2` | `quote` |
| 辅助线 | `#98602C` | `quoteLine` |
| 实底 | `#71482E` | `strong` |
| 实底文字 | `#FFFFFF` | `inverse` |
| 浅卡文字 | `#322B23` | `paleInk` |
| 关键词浅底 | `#F6DFBA` | `keyword` |
| 浅底关键词文字 | `#472B17` | `keywordInk` |

| 项目 | 规格 |
| --- | --- |
| 版心 | 最大宽 677px，内距上 24px、左右 20px、下 28px。首行顶格，连续段落统一左齐 |
| 正文 | 17px，行高 1.85，字距 0.5px，段后 20px，章前另留 16px |
| 正文字体 | `'Songti SC',STSong,'Noto Serif CJK SC',SimSun,serif` |
| 标题 | 题名 24px／700，行高 1.42。章题 20px／700，行高 1.55。段内小题 18px。原配题名用 `#71482E` 配 `#FFFDF9` |
| 辅文 | 图注 13px，紧随图片，间距 8px。说明 14px，表格 15px。行内代码随正文，独立代码 14px，使用 `Menlo,Consolas,monospace` |
| 对齐与分组 | 展签、题名与全貌图注居中，观察点及使用说明沿左边线展开。 |
| 装饰与明暗 | 展台上缘成拱，细底座托图。浅色注释和圆签章号呼应。观察面 12–16px，引文 20px。无阴影、无渐变。浅色 · 象牙辅助面 |
| 适用范围 | 单品介绍、工艺细读、使用手记。建议 500–1,800 字，依原稿调整 |

原配对比度按实际前景和背景计算。正文 13.73∶1，题名 7.75∶1，图注 6.00∶1，辅助面 11.90∶1，浅底关键词 9.95∶1。换色后复核文字与所在底色，普通文字至少 4.5∶1。

## 2. 组件 HTML

组件依赖第 3 章的根版心。按原稿替换双花括号中的字段，转义文本与地址，删除空字段及相邻装饰。每个主标题至多一次，数字与强色判断合计控制在五处内。段落关键词按语义选择，全文只用一对浅底与文字色。

展台仅适用于四周有安全留白的原图。边缘含信息时撤掉裁切层，保留底座和完整图注。细节只据已有原图描述。

### 01　物件展签

栏目、期次均可选。无栏目资料时移除整行和关联分隔。题名按原稿语义断行，长标题允许自然折行。

```html
<section style="margin-bottom:20px;" data-jk-role="anchor"><section style="padding:8px 0 4px;"><p style="margin:0;text-align:center;font:500 13px/1.6 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#715F4C;"><span leaf="" style="display:inline-block;padding:3px 12px;border:1px solid #CCB99D;border-radius:16px;margin-right:10px;">{{栏目}}</span><span leaf="">{{期次}}</span></p><h2 style="margin:0;font-size:24px;font-weight:700;line-height:1.42;letter-spacing:0.5px;text-wrap:balance;margin-top:20px;text-align:center;color:#71482E;"><span leaf="">{{主标题}}</span></h2></section></section>
```

### 02　观察导语

仅用于已有导语。普通开头直接使用连续正文。

```html
<p style="margin:0;margin-bottom:20px;line-height:1.85;"><span leaf="">{{导语}}</span></p>
```

### 03　署名与日期

作者和时间按原稿顺序放置，缺项连同分隔符一起删去。

```html
<p style="margin:0;margin:8px 0 20px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#715F4C;" data-jk-role="caption"><span leaf="">{{作者与日期}}</span></p>
```

### 04　圆签章题

每节一次。按原编号或确认的章节顺序排。无需编号时连同号码的容器一起省略。

```html
<section style="padding-top:16px;margin-bottom:20px;"><h3 style="margin:0;text-wrap:balance;font:700 20px/1.55 'Songti SC',STSong,'Noto Serif CJK SC',SimSun,serif;color:#71482E;"><span leaf="" style="display:inline-block;text-align:center;font:700 14px/32px Menlo,Consolas,monospace;width:32px;margin-right:12px;border:1px solid #CCB99D;border-radius:50%;">{{章节号}}</span><span leaf="">{{章题}}</span></h3></section>
```

### 05　段内小题

用于原有三级标题，紧随其后排正文。

```html
<p style="margin:0;margin:12px 0 8px;font-size:18px;line-height:1.55;font-weight:700;color:#71482E;"><span leaf="">{{段内小题}}</span></p>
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
<p style="margin:0;margin-bottom:20px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{前文}}</span><span leaf="" data-jk-role="keyword" style="font-weight:700;padding:1px 3px;border-radius:2px;background-color:#F6DFBA;color:#472B17;">{{关键词}}</span><span leaf="">{{后文}}</span></p>
```

### 09　原声与出处

一处引语一组。引文照录，未提供来源时省略最后的出处段。

```html
<section style="margin-bottom:20px;"><p style="margin:0;margin:24px 0;font-size:17px;font-weight:600;color:#71482E;padding:16px 20px;border-radius:20px 20px 20px 0;background-color:#F3ECE2;"><span leaf="">{{引文}}</span></p><p style="margin:0;margin-top:-12px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#715F4C;"><span leaf="">{{出处}}</span></p></section>
```

### 10　全景与图注

保留原图、说明、图注和出处。无图注删图注段。素材未提供时标注缺失位置给用户，不补写图。

```html
<section style="margin:20px 0 20px;"><section style="padding:16px;background-color:#F3ECE2;border-radius:120px 120px 0 0;"><section style="overflow:hidden;border-radius:110px 110px 0 0;"><span leaf=""><img src="{{图片地址}}" alt="{{图片说明}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span></section></section><section style="font-size:0;line-height:0;margin:0 auto;width:80%;height:5px;background-color:#CCB99D;"><span leaf=""><br></span></section><p style="margin:0;margin-top:8px;font:400 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#715F4C;text-align:center;" data-jk-role="caption"><span leaf="">{{图注}}</span></p></section>
```

### 11　细节注释

按原稿的两部分内容分组，只有单段时用连续正文。本版围绕一件物品展开。

```html
<section style="margin:16px 0;padding:16px;background-color:#F3ECE2;border-radius:16px;"><p style="margin:0;font-weight:700;color:#71482E;margin-bottom:8px;"><span leaf="">{{条目标题}}</span></p><p style="margin:0;text-align:left;"><span leaf="">{{条目内容}}</span></p></section>
```

### 12　准备提示

仅用原有的提示标题与说明，避免相邻重复提示。

```html
<section style="margin:16px 0;padding:12px 16px;background-color:#F3ECE2;border-radius:12px;"><p style="margin:0;margin-bottom:4px;font-weight:700;color:#71482E;"><span leaf="">{{提示标题}}</span></p><p style="margin:0;text-align:left;"><span leaf="">{{提示正文}}</span></p></section>
```

### 13　条件限制

对应原有限制条件。缺条件标题时沿用正文。

```html
<section style="margin:16px 0;padding:12px 16px;border:1px solid #71482E;border-radius:12px;"><p style="margin:0;margin-bottom:4px;font-weight:700;color:#71482E;"><span leaf="">{{条件}}</span></p><p style="margin:0;text-align:left;"><span leaf="">{{限制}}</span></p></section>
```

### 14　无序要点

每项重复一次，换行保持文字列齐左。

```html
<section style="display:flex;align-items:flex-start;margin-bottom:12px;"><span leaf="" style="flex:0 0 24px;font-weight:600;color:#71482E;">•</span><p style="margin:0;flex:1;min-width:0;"><span leaf="">{{要点}}</span></p></section>
```

### 15　核对清单

逐条保留原有状态。没有完成状态时改用无序要点。

```html
<section style="display:flex;align-items:flex-start;margin-bottom:12px;"><span leaf="" style="flex:0 0 24px;font-weight:600;color:#71482E;">{{状态}}</span><p style="margin:0;flex:1;min-width:0;"><span leaf="">{{核对项}}</span></p></section>
```

### 16　观察步骤

逐步重复，保留原序号。动作名缺失时去掉粗体行，操作正文保持原意。

```html
<section style="margin-bottom:20px;"><section style="display:flex;align-items:flex-start;margin-top:12px;padding:16px;background-color:#F3ECE2;border-radius:12px;"><span leaf="" style="display:block;text-align:center;flex:0 0 28px;font:600 15px/28px Menlo,Consolas,monospace;margin-right:12px;color:#71482E;background-color:#FFFDF9;border-radius:50%;">{{序号}}</span><p style="margin:0;flex:1;min-width:0;"><span leaf="" style="display:block;font-weight:700;">{{动作名}}</span><span leaf="">{{操作内容}}</span></p></section></section>
```

### 17　单项指标

每组取一个核心数字。保留原单位、样本和时间条件。

```html
<section style="margin:16px 0;padding:12px 0;border-top:2px solid #71482E;border-bottom:1px solid #CCB99D;" data-jk-role="anchor"><p style="margin:0;font:700 22px/1.6 Menlo,Consolas,monospace;color:#71482E;" data-jk-role="metric"><span leaf="">{{读数与单位}}</span></p><p style="margin:0;margin-top:4px;"><span leaf="">{{统计条件}}</span></p></section>
```

### 18　规格表

按行复制 tbody 里的 tr，保留原表头与单位。文字列左齐，长读数可单列。

```html
<table style="width:100%;table-layout:fixed;border-collapse:collapse;font:400 15px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;letter-spacing:0;"><thead><tr><th scope="col" style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:left;width:36%;border-bottom:1px solid #CCB99D;background-color:#F3ECE2;color:#322B23;"><span leaf="">{{项目}}</span></th><th scope="col" style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #CCB99D;background-color:#F3ECE2;color:#322B23;"><span leaf="">{{基准}}</span></th><th scope="col" style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #CCB99D;background-color:#F3ECE2;color:#322B23;"><span leaf="">{{对照}}</span></th></tr></thead><tbody><tr><td style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:left;width:36%;border-bottom:1px solid #CCB99D;"><span leaf="">{{指标}}</span></td><td style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #CCB99D;"><span leaf="" style="font-family:Menlo,Consolas,monospace;font-weight:700;color:#71482E;white-space:nowrap;">{{数值甲}}</span></td><td style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #CCB99D;"><span leaf="" style="font-family:Menlo,Consolas,monospace;font-weight:700;color:#71482E;white-space:nowrap;">{{数值乙}}</span></td></tr></tbody></table>
```

### 19　口径小注

紧随对应数据或图表，列出原有来源、时间和边界。

```html
<p style="margin:0;margin:8px 0 20px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#715F4C;" data-jk-role="caption"><span leaf="">{{口径与来源}}</span></p>
```

### 20　短问答

保持问题和回答对应。独立设问用普通段落。

```html
<section style="padding:12px 0;border-top:1px solid #CCB99D;"><p style="margin:0;font-weight:700;color:#71482E;"><span leaf="">{{问题}}</span></p><p style="margin:0;margin-top:4px;"><span leaf="">{{回答}}</span></p></section>
```

### 21　行内代码

直接使用原文字符，保持与所在段落同字号。

```html
<p style="margin:0;margin-bottom:20px;"><span leaf="">{{前文}}</span><span leaf="" style="font-family:Menlo,Consolas,monospace;padding:0 3px;background-color:#F3ECE2;">{{代码}}</span><span leaf="">{{后文}}</span></p>
```

### 22　围栏代码

每行一个零外距段，按实际层级保留缩进，空行使用带 br 的 leaf。

```html
<section style="margin:16px 0;padding:12px 16px;font-size:14px;line-height:1.7;letter-spacing:0;background-color:#F3ECE2;overflow-wrap:anywhere;"><p style="margin:0"><span leaf="" style="font-family:Menlo,Consolas,monospace;">{{首行代码}}</span></p><p style="margin:0"><span leaf="" style="font-family:Menlo,Consolas,monospace;">　　{{缩进代码}}</span></p></section>
```

### 23　节间短线

章节变换已经明晰时可省略。

```html
<section style="font-size:0;line-height:0;height:2px;width:36px;background-color:#98602C;margin:24px 0;"><span leaf=""><br></span></section>
```

### 24　使用回看

仅处理原稿已有的结尾或提问，最后一段保持原意，已有转场线时不再另画。

```html
<section style="font-size:0;line-height:0;height:2px;width:36px;background-color:#98602C;margin:24px 0;"><span leaf=""><br></span></section><p style="margin:0;margin-bottom:20px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{原稿末段}}</span></p>
```

### 25　作者署名

保留原署名与来源。开头已经出现的署名无需重复。

```html
<p style="margin:0;margin:8px 0 20px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#715F4C;font-size:13px;border-top:1px solid #CCB99D;padding-top:8px;" data-jk-role="caption"><span leaf="">{{署名与资料出处}}</span></p>
```

## 3. 文章骨架

展签 → 物件全貌 → 细节注释 → 观察记录

以完整物件为中心，展签和照片组成一组。短注紧跟图像，操作拆成独立的观察点，最后回到使用场景。原稿顺序优先。署名、引文与原图跟随其对应内容。缺标题、图版或数据时撤去该组，保留后续原稿。末段无结论时不补写。下方示例只放一段，可在根节点内依次换入上方的组件。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:24px 20px 28px;background-color:#FFFDF9;color:#322B23;font-family:'Songti SC',STSong,'Noto Serif CJK SC',SimSun,serif;font-size:17px;line-height:1.85;letter-spacing:0.5px;text-align:left;text-indent:0;overflow-wrap:break-word;">
<p style="margin:0;margin-bottom:20px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{普通正文}}</span></p>
</section>
```

## 4. 文章类型 → 组件配方表

| 文章类型 | 主力组件与顺序 | 频次、可选项及省略条件 |
| --- | --- | --- |
| 单品介绍 | 物件展签 → 全景与图注 → 细节注释 → 规格表 → 使用回看 | 每个部位配一次原稿说明。规格可省，避免从图片猜参数。 |
| 工艺细读 | 观察导语 → 圆签章题 → 观察步骤 → 全景与图注 → 细节注释 | 每步只讲一处工艺。图注跟随原图，缺图时省图版。 |
| 使用手记 | 物件展签 → 连续正文 → 原声与出处 → 条件限制 → 使用回看 | 使用体验保持原叙述顺序。没有人物原话时不用引文。 |

## 5. Markdown → 组件映射表

| 原稿元素 | 对应组件 | 字段与缺项处理 |
| --- | --- | --- |
| `#` / title | 物件展签 | 题名原样保留，栏目与期次可省。无题直接从首块开始。 |
| `##` / `###` | 圆签章题、段内小题 | 区分层级，保留原有章号，不重复编号。 |
| 导语 / 摘要 | 观察导语 | 只用开头原有文字，首段为普通叙述时照常排。 |
| 普通正文 | 连续正文 | 每段独立，17px、行高 1.85、段后 20px。 |
| 加粗 / 下划线 / 高亮 | 普通重点、浅底关键词 | 一般强调用纯粗体，关键词用唯一浅底加粗。 |
| 题记 / 引文 | 原声与出处 | 保留原文范围和位置，缺来源时省来源段。 |
| 图片 / GIF / 图注 | 全景与图注 | 原图原序，图注随图。无图不造图。 |
| 单品介绍的成组条目 | 细节注释 | 短标题和原稿说明一一对应。长段回到正文。 |
| 有序列表 / 流程 | 观察步骤 | 保留原顺序，动作、条件、结果据实排布。 |
| 无序列表 / 任务列表 | 无序要点、核对清单 | 无完成状态时使用普通项目符号。 |
| 提示 / 风险 / 问答 | 准备提示、条件限制、短问答 | 保留原有条件和问答关系，缺字段用普通段落。 |
| 数据 / 表格 / 来源 | 单项指标、规格表、口径小注 | 数值与单位对应，原始记录缺失时不作推算。 |
| 行内代码 | 行内代码 | 代码使用等宽字，保留半角字符。 |
| 代码围栏 | 围栏代码 | 逐行排。保留空行和语义缩进。 |
| 分隔线 | 节间短线 | 只作节间转场，与章题择一。 |
| 署名 / 日期 / 链接 | 署名与日期、作者署名或连续正文 | 保留名称、网址和原出处，不添加作者资料。 |
| 结尾 / 互动 | 使用回看 | 保留原末段，原稿没有互动时省略。 |
