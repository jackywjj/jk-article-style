# 日式留白册页 · 枝影米白

**风格来源与特点**　借日式素瓶与水墨山水的留白，用半月、短线和偏右图版引导视线。

每幅图配一段见闻，留一点空白给读者。末页用一句短句回到开头。

版式 `theme-still-folio` · 默认配色 `twig-linen` · [完整组件样张](all-theme-preview.html?view=full#theme-still-folio) · [版式与配色试配](layout-palette-mixer.html)

## 1. 设计变量速查表

橄榄绿用于小题与清单序号，米灰填半月和浅卡，陶灰短线换页。引文沿用纸面和正文色，只加侧线。

| 项目 | 值 | 配色字段 |
| --- | --- | --- |
| 主色 | `#555B37` | `main` |
| 浅底 | `#EEECE4` | `surface` |
| 点睛色 | `#979070` | `accent` |
| 页面底色 | `#F9F8F3` | `paper` |
| 正文色 | `#383832` | `ink` |
| 标题色 | `#30342B` | `heading` |
| 图注与辅文色 | `#62645B` | `caption` |
| 分隔线 | `#DAD8CC` | `rule` |
| 引文底色 | `#F2F1EA` | `quote` |
| 引文线色 | `#899269` | `quoteLine` |
| 实底 | `#414738` | `strong` |
| 反白字 | `#FCFBF7` | `inverse` |
| 浅卡文字 | `#393B31` | `paleInk` |
| 关键词浅底 | `#E2E7CB` | `keyword` |
| 浅底关键词文字 | `#303820` | `keywordInk` |

| 项目 | 规格 |
| --- | --- |
| 版心 | 上限 677px，内距 24px 20px 30px，正文左齐 |
| 正文 | 17px，行高 1.9，字距 0.5px，段后 24px |
| 正文字体 | `'Songti SC',STSong,SimSun,serif` |
| 辅文与代码 | 辅文 13px，`-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif`。代码 14px，`Consolas,Menlo,monospace` |
| 标题 | 主标题左齐 24px／500，外文斜体 22px。13px 眉题，斜体页码 17px，章题前置短线。章题与单元标题 20px，段内小题 18px |
| 对齐 | 左齐，图版左留 9%，图注与旁记右齐。半月贴近右页边 |
| 留白 | 单元题前 36px、题后 14px，图文组后 18px，章题前 38px、题后 13px |
| 形态 | 直角，半圆页首。无渐变、无阴影，圆角失效时保留图文次序 |
| 技法与气质 | 偏心取景，短线换页，页边小注。疏朗，素净，安静 |
| 适用范围 | 旅行随笔，亲子共读，生活札记。建议 600–1800 字，按原稿篇幅调整 |

原配与深底试配的文字对比度按 sRGB 计算，表内数字为比值。正文与小字至少 4.5∶1，大标题至少 3∶1。

| 配色 | 正文 | 纸面标题 | 图注 | 反白 | 浅卡 | 引文 | 关键词 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 枝影米白 | 11.10 | 11.96 | 5.65 | 9.29 | 9.63 | 11.10 | 9.65 |
| 陶褐夜色 | 12.98 | 13.86 | 9.09 | 10.18 | 10.63 | 12.98 | 9.54 |

换色按[配色字段](palette-library.md#配色字段如何落到版式)成对替换底色与文字。实底配 `inverse`，浅卡配 `paleInk`，关键词统一使用 `keyword` 和 `keywordInk`。页边引文直接用纸面与正文色。换色后按实际组合复查，微信深色转换另在客户端核对。

## 2. 组件 HTML

用原稿填入对应字段，交付时去掉双花括号。文字和属性分别转义。删去缺项及空容器。图片使用原图地址和对应说明，缺图时保留相关正文并在交付说明中标明位置。封面、反白摘句、醒目图版与实底结尾等强锚点全篇合计最多 5 处。

### 半月开卷

篇首一次。缺外文标题、栏目、期号或导语就删对应字段及空容器。无标题从首段开始。

```html
<section style="display:flex;align-items:center;justify-content:space-between;margin:5px -20px 0 0;"><section style="min-width:0;"><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#62645B;letter-spacing:3px;"><span leaf="">{{栏目}}</span><span leaf="" style="margin-left:16px;letter-spacing:1px;">{{期号}}</span></p>
<section style="margin-top:25px;"><p style="margin:0;font:italic 22px/1.4 Georgia,'Times New Roman',serif;letter-spacing:0.3px;margin-bottom:5px;color:#30342B;"><span leaf="">{{外文标题}}</span></p>
<h2 style="margin:0;font:500 24px/1.55 'Songti SC',STSong,SimSun,serif;letter-spacing:2px;color:#30342B;"><span leaf="">{{主标题}}</span></h2></section></section><section style="padding-left:4px;flex-shrink:0;"><section style="font-size:0;line-height:0;background-color:#EEECE4;width:46px;height:92px;border-radius:50px 0 0 56px;"><span leaf=""><br></span></section></section></section><section style="font-size:0;line-height:0;width:32px;height:1px;background-color:#979070;margin:21px 0 15px;"><span leaf=""><br></span></section><p style="margin:0;color:#383832;"><span leaf="">{{导语}}</span></p>
```

### 左齐短题

无栏目或短篇可单用，和半月开卷择一。

```html
<h2 style="margin:0;font:500 24px/1.55 'Songti SC',STSong,SimSun,serif;letter-spacing:2px;color:#30342B;"><span leaf="">{{主标题}}</span></h2>
```

### 页边题记

篇首有独立题记时用一次。有出处时改用带出处的引语。

```html
<section data-jk-role="quote" style="margin-left:9%;padding:4px 10px 4px 15px;border-left:1px solid #899269;"><p style="margin:0;font-size:17px;font-style:normal;"><span leaf="">{{题记原文}}</span></p></section>
```

### 散页目录

按原稿列出各页小题，过长时拆行。无目录直接进入首幅。

```html
<p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#62645B;letter-spacing:1px;"><span leaf="">{{目录原文}}</span></p>
```

### 页码与小题

每次换页用一次。缺时地去掉右栏，缺页码去掉斜体数字。

```html
<section style="margin:36px 0 14px;"><section style="display:flex;align-items:center;justify-content:space-between;margin-right:2%;"><section style="display:flex;align-items:center;justify-content:space-between;"><p style="margin:0;font:italic 17px Georgia,serif;color:#62645B;margin-right:9px;"><span leaf="">{{页码}}</span></p>
<h3 style="margin:0;font-size:20px;line-height:1.5;color:#30342B;font-weight:500;letter-spacing:2px;"><span leaf="">{{小题}}</span></h3></section><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#62645B;"><span leaf="">{{时地}}</span></p></section></section>
```

### 一画一记

短记跟随原图。若图后是多段叙述，用随图说明接连续正文。

```html
<section style="margin-bottom:18px;"><section style="line-height:0;margin-left:9%;"><span leaf=""><img src="{{原图地址}}" alt="{{图片说明}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span></section><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#62645B;text-align:right;padding-top:7px;"><span leaf="">{{图注}}</span></p>
<section style="padding:14px 0 0 9%;"><p style="margin:0;"><span leaf="">{{短记}}</span></p></section></section>
```

### 右侧旁记

用于已有的时间补记或观察补白，每页至多一条。长段用连续正文。

```html
<section style="font-size:0;line-height:0;width:30px;height:1px;background-color:#979070;margin:0 0 10px auto;"><span leaf=""><br></span></section><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#62645B;text-align:right;"><span leaf="">{{页边短注}}</span></p>
```

### 页间停顿

原文有独立的转场句时放在两页之间。只有分隔符时用章间分隔。

```html
<section style="font-size:0;line-height:0;width:1px;height:34px;background-color:#555B37;margin:5px auto;"><span leaf=""><br></span></section><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#62645B;text-align:center;margin-top:10px;"><span leaf="">{{过渡句}}</span></p>
```

### 末页小跋

原稿有后记时放在最后一页，缺落款去掉辅文行。

```html
<p style="margin:0;"><span leaf="">{{跋文}}</span></p>
<p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#62645B;margin-top:9px;text-align:right;"><span leaf="">{{落款}}</span></p>
```

### 章题

每章一次。与编号小题同名时只排一次。

```html
<section style="margin:38px 0 13px;"><section style="font-size:0;line-height:0;width:22px;height:1px;background-color:#979070;margin:0 0 10px;"><span leaf=""><br></span></section><h3 style="margin:0;font-size:20px;letter-spacing:2px;line-height:1.55;font-weight:600;color:#30342B;"><span leaf="">{{章节名}}</span></h3></section>
```

### 段内小题

跟随原稿层级独立成段。

```html
<p style="margin:0;font-size:18px;line-height:1.6;color:#555B37;font-weight:650;letter-spacing:2px;"><span leaf="">{{段内小题}}</span></p>
```

### 连续正文

每段复制一个 p。连续叙述回到版心左边线。

```html
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.9;margin-bottom:24px;"><span leaf="">{{本段原文}}</span></p>
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.9;margin-bottom:24px;"><span leaf="">{{下段原文}}</span></p>
```

### 普通重点

将三个 leaf 放回所在段落，保留原有段距。

```html
<p style="margin:0;"><span leaf="">{{上文}}</span><span leaf="" style="font-weight:700;">{{重点}}</span><span leaf="">{{下文}}</span></p>
```

### 浅底关键词

有明确强调需要时用 1–3 处，通常每处 4–15 字。

```html
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.9;margin-bottom:24px;"><span leaf="">{{上文}}</span><span leaf="" style="font-weight:700;color:#303820;background-color:#E2E7CB;padding:1px 2px;">{{关键词}}</span><span leaf="">{{下文}}</span></p>
```

### 反白摘句

只用于原稿独立摘句。无关键词时改为一整段反白文字，保留实底。

```html
<section style="padding:15px;background-color:#414738;color:#FCFBF7;border-left:2px solid #979070;"><p style="margin:0;"><span leaf="">{{摘句上文}}</span><span leaf="" style="font-weight:700;color:#303820;background-color:#E2E7CB;padding:1px 2px;">{{关键词}}</span><span leaf="">{{摘句下文}}</span></p></section>
```

### 带出处的引语

保留原引号、引文范围和位置。无署名删末行，多段引文按原段数复制首段。

```html
<section data-jk-role="quote" style="margin-left:9%;padding:4px 10px 4px 15px;border-left:1px solid #899269;"><p style="margin:0;font-size:17px;font-style:normal;"><span leaf="">{{引语原文}}</span></p>
<p style="margin:0;text-align:right;margin-top:6px;font-size:13px;"><span leaf="">{{出处或署名}}</span></p></section>
```

### 章间分隔

用于原文分隔或明确转场。相邻章题自带分隔时省去。

```html
<section style="font-size:0;line-height:0;width:30px;height:1px;background-color:#979070;margin:0 0 0 auto;"><span leaf=""><br></span></section>
```

### 观察提示

已有提示、条件或说明时按原文使用。缺标签删首行，普通段落直接用连续正文。

```html
<section style="padding:12px 14px;background-color:#EEECE4;color:#393B31;border-left:2px solid #555B37;"><p style="margin:0;margin-bottom:5px;font-size:15px;font-weight:700;"><span leaf="">{{提示标签}}</span></p>
<p style="margin:0;"><span leaf="">{{提示原文}}</span></p></section>
```

### 有序清单

每项一行，按原稿增减。有序列表保留编号，无序列表和任务项沿用原标记。

```html
<section data-jk-role="list"><p style="margin:0;padding:6px 0 6px 11px;border-left:1px solid #DAD8CC;"><span leaf="" style="font-family:Georgia,'Times New Roman',serif;font-weight:bold;color:#555B37;">{{序号甲}}　</span><span leaf="">{{条目甲}}</span></p>
<p style="margin:0;padding:6px 0 6px 11px;border-left:1px solid #DAD8CC;"><span leaf="" style="font-family:Georgia,'Times New Roman',serif;font-weight:bold;color:#555B37;">{{序号乙}}　</span><span leaf="">{{条目乙}}</span></p>
<p style="margin:0;padding:6px 0 6px 11px;border-left:1px solid #DAD8CC;"><span leaf="" style="font-family:Georgia,'Times New Roman',serif;font-weight:bold;color:#555B37;">{{序号丙}}　</span><span leaf="">{{条目丙}}</span></p></section>
```

### 随图说明

单图或 GIF 原位自适应，逐图跟注。无图注删注释段，多幅图依次纵排。

```html
<section style="margin-bottom:18px;"><section style="line-height:0;margin-left:9%;"><span leaf=""><img src="{{原图地址}}" alt="{{图片说明}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span></section><p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#62645B;text-align:right;padding-top:7px;"><span leaf="">{{图注与出处}}</span></p></section>
```

### 数据表

按列调整表头和每行单元格。逐条复制数据行，保留单位、比较条件和来源，无表注删末段。

```html
<table style="width:100%;border-collapse:collapse;table-layout:fixed;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;"><thead><tr><th style="background-color:#EEECE4;color:#393B31;font-weight:700;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #DAD8CC;padding:8px 3px;letter-spacing:0;"><span leaf="">{{字段甲}}</span></th><th style="background-color:#EEECE4;color:#393B31;font-weight:700;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #DAD8CC;padding:8px 3px;letter-spacing:0;"><span leaf="">{{字段乙}}</span></th><th style="background-color:#EEECE4;color:#393B31;font-weight:700;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #DAD8CC;padding:8px 3px;letter-spacing:0;"><span leaf="">{{字段丙}}</span></th></tr></thead><tbody><tr><td style="color:#383832;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #DAD8CC;padding:8px 3px;letter-spacing:0;"><span leaf="">{{值甲}}</span></td><td style="color:#383832;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #DAD8CC;padding:8px 3px;letter-spacing:0;"><span leaf="">{{值乙}}</span></td><td style="color:#383832;font-size:14px;line-height:1.65;text-align:left;border-bottom:1px solid #DAD8CC;padding:8px 3px;letter-spacing:0;"><span leaf="">{{值丙}}</span></td></tr></tbody></table>
<p style="font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#62645B;margin:8px 0 15px;"><span leaf="">{{表注与来源}}</span></p>
```

### 行内代码

等宽 leaf 放回原段，保留正文尺寸和代码半角符号。

```html
<p style="margin:0;"><span leaf="">{{上文}}</span><span leaf="" style="font-family:Consolas,Menlo,monospace;background-color:#EEECE4;color:#393B31;">{{行内代码}}</span><span leaf="">{{下文}}</span></p>
```

### 围栏代码

每行一个 p。全角空格呈现缩进，空行在 leaf 内放 br。按原稿处理空行与缩进。

```html
<section style="padding:12px 13px;color:#393B31;background-color:#EEECE4;border-left:1px solid #979070;"><p style="margin:0;font-size:14px;line-height:1.65;letter-spacing:0;"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;">{{代码行}}</span></p>
<p style="margin:0;font-size:14px;line-height:1.65;letter-spacing:0;"><span leaf=""><br></span></p>
<p style="margin:0;font-size:14px;line-height:1.65;letter-spacing:0;"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;">　{{缩进后的代码行}}</span></p></section>
```

### 作者与署名

按原位置排，缺项删对应行。尾部署名最多一组。

```html
<p style="margin:0;font-size:18px;line-height:1.6;color:#555B37;font-weight:650;letter-spacing:2px;"><span leaf="">{{作者或机构}}</span></p>
<p style="margin:0;font:500 13px/1.65 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;color:#62645B;"><span leaf="">{{署名与出处}}</span></p>
```

### 收尾

原稿有独立结语时用一次，普通尾段沿用连续正文。

```html
<section style="margin-top:28px;"><section style="font-size:0;line-height:0;width:31px;height:1px;background-color:#979070;margin:0 0 15px auto;"><span leaf=""><br></span></section><p style="margin:0;text-align:right;color:#555B37;letter-spacing:1px;"><span leaf="">{{结尾原文}}</span></p></section>
```

## 3. 文章骨架

半月开卷 → 页边题记或散页目录 → 页码与小题 → 一画一记 → 页间停顿 → 末页小跋或收尾

首段若直接讲故事，就把原文放在题后。每页围绕一个场景，让图注、短记跟着画面走，长段回到正文左边线。时地较长时另起一行。转场优先留白，结尾短线下只放原稿最后一句。

在下面的单根版心内，用选好的组件整体替换示例正文段。配方帮助识别内容，标题、图文、引语、结尾与署名均沿用原稿顺序。缺少的可选区块直接跳过。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:24px 20px 30px;background-color:#F9F8F3;color:#383832;font-family:'Songti SC',STSong,SimSun,serif;font-size:17px;line-height:1.9;letter-spacing:0.5px;overflow-wrap:break-word;">
<p data-jk-role="body-paragraph" style="margin:0;font-size:17px;line-height:1.9;margin-bottom:24px;"><span leaf="">{{正文段落}}</span></p>
</section>
```

## 4. 文章类型 → 组件配方表

| 文章类型 | 主力组件与顺序 | 频次、可选项和省略条件 |
| --- | --- | --- |
| 旅行随笔 | 半月开卷 → 页码与小题 → 一画一记 → 收尾 | 每个地点一组。时地取自来稿，缺图用连续正文。原文有转场句时才用页间停顿 |
| 亲子共读 | 左齐短题 → 随图说明 → 连续正文 → 带出处的引语 | 每个跨页按原顺序排。孩子的原话随文保留，缺说话人省去署名行 |
| 生活札记 | 半月开卷 → 连续正文 → 末页小跋 | 每篇题记至多一则。有补记可用右侧旁记，无跋文就停在末段 |

## 5. Markdown → 组件映射表

| 原稿元素 | 使用组件 | 字段与缺项处理 |
| --- | --- | --- |
| `#` / title | 半月开卷或左齐短题 | 保留主标题。栏目、期号、译名、导语按原稿选用，无题省略 |
| `##` / `###` | 章题、段内小题 | 对应已有标题，保留原层级和编号 |
| 普通正文 | 连续正文 | 每段原样放入一个 p，保留段间距 |
| 导语 / 摘要 / 结论 | 开篇导语、观察提示或连续正文 | 已有的导语随题头，带标签的摘要用提示，普通论述按正文排 |
| 目录 / 题记 | 散页目录、页边题记 | 按原稿位置保留。题记有署名时用带出处的引语 |
| 场景小题 / 图后札记 | 页码与小题、一画一记 | 有小题才拆页。无图保留原文，有图无短记用随图说明 |
| 转场句 / 跋文 | 页间停顿、末页小跋 | 只承接已有的短句和跋文，长段保留正文样式 |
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
