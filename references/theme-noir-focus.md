# 暗场聚焦 · 夜幕琥珀

版式 `theme-noir-focus` · 默认配色 `noir-amber` · [完整组件样张](all-theme-preview.html?view=full#theme-noir-focus) · [社区换书日](all-theme-preview.html#theme-noir-focus) · [阅读灯对照](seven-studies.html#noir) · [换色试配](layout-palette-mixer.html)

### 理论来源与风格特点

借鉴明暗对照法与舞台侧光，以暗场托出照片与独立引语，用留白安排停顿，在记录区提亮承载面以便读数。

**阅读任务**　在暗底上交替呈现场景细节、人物原声与停顿。以暗场承托暖光照片。小幅金色题签引出夜间现场，叙述之间以留白停顿，人物原话单独成段。数据区提高表面明度，保留可读单位。

**手机与选型边界**　「夜紫运行志」按系统事件与时刻推进。本版让人物和原话带动叙述。暗色承载面逐级提亮，图像维持原稿明暗，避免在照片上覆盖正文。窄屏章号与章题各占一行。

**配图**　低调环境里保留一处有方向的暖光和清晰轮廓。图片暗部保留质地，避免给整幅图套黑色滤镜。已有图片按原稿顺序放置。选择新配色时按[配图定义](illustration-guides.json)传递实际色值，设计来源、配图建议和样张说明留在正文之外。

## 1. 设计变量速查表

原配「夜幕琥珀」取材于暗场里的暖色侧光、受光边缘和仍可辨认的青色暗部。暗青底逐层抬亮，浅字写记录，琥珀与暖橘标出题签和段落转折。换色时保留形态和字级，按[配色字段](palette-library.md#配色字段如何落到版式)复核每个组件实际承载面的前景色。

| 项目 | 原配值 | 配色字段 |
| --- | --- | --- |
| 主色 | `#F0C68F` | `main` |
| 浅底 | `#263A39` | `surface` |
| 点睛色 | `#F4A06D` | `accent` |
| 页面底色 | `#101F20` | `paper` |
| 正文色 | `#E4E9E4` | `ink` |
| 标题色 | `#F0C68F` | `heading` |
| 图注色 | `#B6C7C3` | `caption` |
| 分隔线 | `#536A68` | `rule` |
| 引文底色 | `#101F20` | `quote` |
| 辅助线 | `#536A68` | `quoteLine` |
| 实底 | `#263A39` | `strong` |
| 实底文字 | `#E4E9E4` | `inverse` |
| 浅卡文字 | `#E4E9E4` | `paleInk` |
| 关键词浅底 | `#F1D8AE` | `keyword` |
| 浅底关键词文字 | `#27221A` | `keywordInk` |

| 项目 | 规格 |
| --- | --- |
| 版心 | 最大宽 677px，内距上 24px、左右 20px、下 28px。首行顶格，连续段落统一左齐 |
| 正文 | 17px，行高 1.9，字距 0.5px，段后 24px，章前另留 16px |
| 正文字体 | `'Songti SC',STSong,'Noto Serif CJK SC',SimSun,serif` |
| 标题 | 题名 24px／700，行高 1.42。章题 20px／700，行高 1.55。段内小题 18px。原配题名用 `#E4E9E4` 配 `#101F20` |
| 辅文 | 图注 13px，紧随图片，间距 8px。说明 14px，表格 15px。行内代码随正文，独立代码 14px，使用 `Menlo,Consolas,monospace` |
| 对齐与分组 | 封面和章节号码居中，人物叙述与原声回到正文左边线。 |
| 装饰与明暗 | 题签下的暖色短线，暗面分层的表格，双细线留出原声停顿。直角暗面，关键词 2px。无阴影、无渐变。深色 · 暗青纸底与提亮记录面 |
| 适用范围 | 人物特写、夜读随笔、现场纪实。建议 900–3,000 字，依原稿调整 |

原配对比度按实际前景和背景计算。正文 13.78∶1，题名 13.78∶1，图注 9.64∶1，辅助面 9.78∶1，浅底关键词 11.41∶1。换色后复核文字与所在底色，普通文字至少 4.5∶1。

## 2. 组件 HTML

组件依赖第 3 章的根版心。按原稿替换双花括号中的字段，转义文本与地址，删除空字段及相邻装饰。每个主标题至多一次，数字与强色判断合计控制在五处内。段落关键词按语义选择，全文只用一对浅底与文字色。

本版的「浅底」指比暗场略亮的辅助面。上层表面仍然需要浅色文字。单独检查深底、辅助面、关键词浅底三处，勿将整页浅字直接继承到关键词。

### 01　暗场序幕

栏目、期次均可选。无栏目资料时移除整行和关联分隔。题名按原稿语义断行，长标题允许自然折行。

```html
<section style="margin-bottom:24px;" data-jk-role="anchor"><section style="padding:12px 0 6px;text-align:center;"><p style="margin:0;font:500 13px/1.6 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#F0C68F;letter-spacing:3px;"><span leaf="">{{栏目}}</span><span leaf=""> · </span><span leaf="">{{期次}}</span></p><section style="font-size:0;line-height:0;height:1px;background-color:#F4A06D;width:32px;margin:18px auto;"><span leaf=""><br></span></section><h2 style="margin:0;font-size:24px;font-weight:700;line-height:1.42;letter-spacing:0.5px;text-wrap:balance;letter-spacing:2px;"><span leaf="">{{主标题}}</span></h2></section></section>
```

### 02　观察导语

仅用于已有导语。普通开头直接使用连续正文。

```html
<p style="margin:0;margin-bottom:24px;line-height:1.9;"><span leaf="">{{导语}}</span></p>
```

### 03　署名与日期

作者和时间按原稿顺序放置，缺项连同分隔符一起删去。

```html
<p style="margin:0;margin:8px 0 24px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#B6C7C3;" data-jk-role="caption"><span leaf="">{{作者与日期}}</span></p>
```

### 04　聚光章题

每节一次。按原编号或确认的章节顺序排。无需编号时连同号码的容器一起省略。

```html
<section style="padding-top:16px;margin-bottom:24px;"><p style="margin:0;color:#F4A06D;text-align:center;font:500 14px/1.7 Menlo,Consolas,monospace;letter-spacing:3px;"><span leaf="">{{章节号}}</span></p><h3 style="margin:0;text-wrap:balance;font:700 20px/1.55 'Songti SC',STSong,'Noto Serif CJK SC',SimSun,serif;color:#F0C68F;margin-top:6px;text-align:center;"><span leaf="">{{章题}}</span></h3></section>
```

### 05　段内小题

用于原有三级标题，紧随其后排正文。

```html
<p style="margin:0;margin:12px 0 8px;font-size:18px;line-height:1.55;font-weight:700;color:#F0C68F;"><span leaf="">{{段内小题}}</span></p>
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
<p style="margin:0;margin-bottom:24px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{前文}}</span><span leaf="" data-jk-role="keyword" style="font-weight:700;padding:1px 3px;border-radius:2px;background-color:#F1D8AE;color:#27221A;">{{关键词}}</span><span leaf="">{{后文}}</span></p>
```

### 09　原声与出处

一处引语一组。引文照录，未提供来源时省略最后的出处段。

```html
<section style="margin-bottom:24px;"><p style="margin:0;margin:24px 0;font-size:17px;font-weight:600;color:#F0C68F;margin:32px 0;padding:20px 0;border-top:1px solid #536A68;border-bottom:1px solid #536A68;"><span leaf="">{{引文}}</span></p><p style="margin:0;margin-top:-12px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#B6C7C3;"><span leaf="">{{出处}}</span></p></section>
```

### 10　全景与图注

保留原图、说明、图注和出处。无图注删图注段。素材未提供时标注缺失位置给用户，不补写图。

```html
<section style="margin:20px 0 24px;"><span leaf=""><img src="{{图片地址}}" alt="{{图片说明}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span><p style="margin:0;margin-top:8px;font:400 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#B6C7C3;text-align:center;" data-jk-role="caption"><span leaf="">{{图注}}</span></p></section>
```

### 11　人物侧记

按原稿的两部分内容分组，只有单段时用连续正文。本版让人物和原话带动叙述。

```html
<section style="margin:24px 0;"><p style="margin:0;color:#F0C68F;font-weight:700;letter-spacing:1px;margin-bottom:8px;"><span leaf="">{{条目标题}}</span></p><p style="margin:0;text-align:left;"><span leaf="">{{条目内容}}</span></p></section>
```

### 12　准备提示

仅用原有的提示标题与说明，避免相邻重复提示。

```html
<section style="margin:16px 0;padding:12px 16px;background-color:#263A39;"><p style="margin:0;margin-bottom:4px;font-weight:700;color:#F0C68F;"><span leaf="">{{提示标题}}</span></p><p style="margin:0;text-align:left;"><span leaf="">{{提示正文}}</span></p></section>
```

### 13　条件限制

对应原有限制条件。缺条件标题时沿用正文。

```html
<section style="margin:16px 0;padding:12px 16px;border:1px solid #F0C68F;"><p style="margin:0;margin-bottom:4px;font-weight:700;color:#F0C68F;"><span leaf="">{{条件}}</span></p><p style="margin:0;text-align:left;"><span leaf="">{{限制}}</span></p></section>
```

### 14　无序要点

每项重复一次，换行保持文字列齐左。

```html
<section style="display:flex;align-items:flex-start;margin-bottom:12px;"><span leaf="" style="flex:0 0 24px;font-weight:600;color:#F0C68F;">•</span><p style="margin:0;flex:1;min-width:0;"><span leaf="">{{要点}}</span></p></section>
```

### 15　核对清单

逐条保留原有状态。没有完成状态时改用无序要点。

```html
<section style="display:flex;align-items:flex-start;margin-bottom:12px;"><span leaf="" style="flex:0 0 24px;font-weight:600;color:#F0C68F;">{{状态}}</span><p style="margin:0;flex:1;min-width:0;"><span leaf="">{{核对项}}</span></p></section>
```

### 16　场次记录

逐步重复，保留原序号。动作名缺失时去掉粗体行，操作正文保持原意。

```html
<section style="margin-bottom:24px;"><section style="display:flex;align-items:flex-start;padding:12px 0;"><span leaf="" style="display:block;text-align:center;flex:0 0 28px;font:600 15px/28px Menlo,Consolas,monospace;margin-right:12px;color:#F4A06D;border-top:1px solid #F4A06D;">{{序号}}</span><p style="margin:0;flex:1;min-width:0;"><span leaf="" style="display:block;font-weight:700;">{{动作名}}</span><span leaf="">{{操作内容}}</span></p></section></section>
```

### 17　单项指标

每组取一个核心数字。保留原单位、样本和时间条件。

```html
<section style="margin:16px 0;padding:12px 0;border-top:2px solid #F0C68F;border-bottom:1px solid #536A68;" data-jk-role="anchor"><p style="margin:0;font:700 22px/1.6 Menlo,Consolas,monospace;color:#F0C68F;" data-jk-role="metric"><span leaf="">{{读数与单位}}</span></p><p style="margin:0;margin-top:4px;"><span leaf="">{{统计条件}}</span></p></section>
```

### 18　提亮读数表

按行复制 tbody 里的 tr，保留原表头与单位。文字列左齐，长读数可单列。

```html
<table style="width:100%;table-layout:fixed;border-collapse:collapse;font:400 15px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;letter-spacing:0;"><thead><tr><th scope="col" style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:left;width:36%;border-bottom:1px solid #536A68;background-color:#263A39;color:#E4E9E4;"><span leaf="">{{项目}}</span></th><th scope="col" style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #536A68;background-color:#263A39;color:#E4E9E4;"><span leaf="">{{基准}}</span></th><th scope="col" style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #536A68;background-color:#263A39;color:#E4E9E4;"><span leaf="">{{对照}}</span></th></tr></thead><tbody><tr><td style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:left;width:36%;border-bottom:1px solid #536A68;"><span leaf="">{{指标}}</span></td><td style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #536A68;"><span leaf="" style="font-family:Menlo,Consolas,monospace;font-weight:700;color:#F0C68F;white-space:nowrap;">{{数值甲}}</span></td><td style="box-sizing:border-box;padding:10px 6px;vertical-align:top;text-align:right;width:32%;border-bottom:1px solid #536A68;"><span leaf="" style="font-family:Menlo,Consolas,monospace;font-weight:700;color:#F0C68F;white-space:nowrap;">{{数值乙}}</span></td></tr></tbody></table>
```

### 19　口径小注

紧随对应数据或图表，列出原有来源、时间和边界。

```html
<p style="margin:0;margin:8px 0 24px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#B6C7C3;" data-jk-role="caption"><span leaf="">{{口径与来源}}</span></p>
```

### 20　短问答

保持问题和回答对应。独立设问用普通段落。

```html
<section style="padding:12px 0;border-top:1px solid #536A68;"><p style="margin:0;font-weight:700;color:#F0C68F;"><span leaf="">{{问题}}</span></p><p style="margin:0;margin-top:4px;"><span leaf="">{{回答}}</span></p></section>
```

### 21　行内代码

直接使用原文字符，保持与所在段落同字号。

```html
<p style="margin:0;margin-bottom:24px;"><span leaf="">{{前文}}</span><span leaf="" style="font-family:Menlo,Consolas,monospace;padding:0 3px;background-color:#263A39;">{{代码}}</span><span leaf="">{{后文}}</span></p>
```

### 22　围栏代码

每行一个零外距段，按实际层级保留缩进，空行使用带 br 的 leaf。

```html
<section style="margin:16px 0;padding:12px 16px;font-size:14px;line-height:1.7;letter-spacing:0;background-color:#263A39;overflow-wrap:anywhere;"><p style="margin:0"><span leaf="" style="font-family:Menlo,Consolas,monospace;">{{首行代码}}</span></p><p style="margin:0"><span leaf="" style="font-family:Menlo,Consolas,monospace;">　　{{缩进代码}}</span></p></section>
```

### 23　节间短线

章节变换已经明晰时可省略。

```html
<section style="font-size:0;line-height:0;height:2px;width:36px;background-color:#F4A06D;margin:24px 0;"><span leaf=""><br></span></section>
```

### 24　暗场尾声

仅处理原稿已有的结尾或提问，最后一段保持原意，已有转场线时不再另画。

```html
<section style="font-size:0;line-height:0;height:2px;width:36px;background-color:#F4A06D;margin:24px 0;"><span leaf=""><br></span></section><p style="margin:0;margin-bottom:24px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{原稿末段}}</span></p>
```

### 25　作者署名

保留原署名与来源。开头已经出现的署名无需重复。

```html
<p style="margin:0;margin:8px 0 24px;font:400 14px/1.7 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#B6C7C3;font-size:13px;border-top:1px solid #536A68;padding-top:8px;" data-jk-role="caption"><span leaf="">{{署名与资料出处}}</span></p>
```

## 3. 文章骨架

暗场序幕 → 现场细节 → 独立引语 → 亮面记录

以暗场承托暖光照片。小幅金色题签引出夜间现场，叙述之间以留白停顿，人物原话单独成段。数据区提高表面明度，保留可读单位。原稿顺序优先。署名、引文与原图跟随其对应内容。缺标题、图版或数据时撤去该组，保留后续原稿。末段无结论时不补写。下方示例只放一段，可在根节点内依次换入上方的组件。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:24px 20px 28px;background-color:#101F20;color:#E4E9E4;font-family:'Songti SC',STSong,'Noto Serif CJK SC',SimSun,serif;font-size:17px;line-height:1.9;letter-spacing:0.5px;text-align:left;text-indent:0;overflow-wrap:break-word;">
<p style="margin:0;margin-bottom:24px;" data-jk-role="body-paragraph" data-jk-align="body"><span leaf="">{{普通正文}}</span></p>
</section>
```

## 4. 文章类型 → 组件配方表

| 文章类型 | 主力组件与顺序 | 频次、可选项及省略条件 |
| --- | --- | --- |
| 人物特写 | 暗场序幕 → 全景与图注 → 人物侧记 → 原声与出处 → 暗场尾声 | 一段原话只标一次，署名跟随原话。无引文时保留作者叙述。 |
| 夜读随笔 | 暗场序幕 → 观察导语 → 连续正文 → 节间短线 → 暗场尾声 | 以场景变化决定停顿，避免每段都加线。无图可直接排开场。 |
| 现场纪实 | 聚光章题 → 场次记录 → 人物侧记 → 提亮读数表 → 口径小注 | 场次与原稿一致。有数值时保留时间范围和单位，缺记录则省表。 |

## 5. Markdown → 组件映射表

| 原稿元素 | 对应组件 | 字段与缺项处理 |
| --- | --- | --- |
| `#` / title | 暗场序幕 | 题名原样保留，栏目与期次可省。无题直接从首块开始。 |
| `##` / `###` | 聚光章题、段内小题 | 区分层级，保留原有章号，不重复编号。 |
| 导语 / 摘要 | 观察导语 | 只用开头原有文字，首段为普通叙述时照常排。 |
| 普通正文 | 连续正文 | 每段独立，17px、行高 1.9、段后 24px。 |
| 加粗 / 下划线 / 高亮 | 普通重点、浅底关键词 | 一般强调用纯粗体，关键词用唯一浅底加粗。 |
| 题记 / 引文 | 原声与出处 | 保留原文范围和位置，缺来源时省来源段。 |
| 图片 / GIF / 图注 | 全景与图注 | 原图原序，图注随图。无图不造图。 |
| 人物特写的成组条目 | 人物侧记 | 短标题和原稿说明一一对应。长段回到正文。 |
| 有序列表 / 流程 | 场次记录 | 保留原顺序，动作、条件、结果据实排布。 |
| 无序列表 / 任务列表 | 无序要点、核对清单 | 无完成状态时使用普通项目符号。 |
| 提示 / 风险 / 问答 | 准备提示、条件限制、短问答 | 保留原有条件和问答关系，缺字段用普通段落。 |
| 数据 / 表格 / 来源 | 单项指标、提亮读数表、口径小注 | 数值与单位对应，原始记录缺失时不作推算。 |
| 行内代码 | 行内代码 | 代码使用等宽字，保留半角字符。 |
| 代码围栏 | 围栏代码 | 逐行排。保留空行和语义缩进。 |
| 分隔线 | 节间短线 | 只作节间转场，与章题择一。 |
| 署名 / 日期 / 链接 | 署名与日期、作者署名或连续正文 | 保留名称、网址和原出处，不添加作者资料。 |
| 结尾 / 互动 | 暗场尾声 | 保留原末段，原稿没有互动时省略。 |
