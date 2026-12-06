# 配色示范 · 钴蓝花火

把一套配色拆成可复用的角色，再用封面与正文提示卡展示颜色落点。

[完整组件样张](../article-style-demo/theme-previews/theme-palette-recipe.html) · [原同文样张](../article-style-demo/attachment-palette-demos/index.html#recipe) · [版式与配色试配](../article-style-demo/layout-palette-mixer/index.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#6198EE` |
| 浅底 | `#EAF1FF` |
| 点睛色 | `#F096AD` |
| 标题色 | `#23497B` |
| 正文色 | `#292522` |
| 图注色 | `#444E47` |
| 页面底色 | `#FCF9EF` |
| 分隔线 | `#F1A863` |
| 结尾与提示底色 | `#FBE8EF` |
| 关键词浅底 | `#FBE8EF` |
| 浅底关键词文字 | `#292522` |
| 正文 | 17px，行高 1.9，字距 0.5px |
| 字体 | 章题宋体，正文系统无衬线 |
| 版心 | 677px，四周内距 24px 20px 26px |

## 2. 组件 HTML

按来稿替换示例文字。原稿没有提供的图、注释或资料按需省略。选用其他配色时按[配色库](palette-library.md)的角色取值。

### 用途与导语

```html
<h2 style="margin:0 0 8px;color:#23497B;font:700 24px/1.42 'Songti SC',STSong,SimSun,serif;"><span leaf="">给海边手记做一套配色</span></h2>
<p style="margin:0;"><span leaf="">一张封面负责让人停下，一张正文卡负责把信息说清。</span></p>
```

### 配方总览

```html
<h3 style="margin:0 0 8px;color:#23497B;font:700 20px/1.42 'Songti SC',STSong,SimSun,serif;"><span leaf="">海边手记用色</span></h3>
<table style="width:100%;border-collapse:collapse;table-layout:fixed;text-align:left;font-size:14px;line-height:1.65;">
<thead><tr><th scope="col" style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;background-color:#EAF1FF;color:#23497B;"><span leaf="">职责</span></th><th scope="col" style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;background-color:#EAF1FF;color:#23497B;"><span leaf="">色值</span></th><th scope="col" style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;background-color:#EAF1FF;color:#23497B;"><span leaf="">落点</span></th></tr></thead>
<tbody>
<tr><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">底色</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">示范 #FCF9EF</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">承载标题与正文</span></td></tr>
<tr><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">主色</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">示范 #6198EE</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">封面大色面与章线</span></td></tr>
<tr><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">点睛色</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">示范 #F096AD</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">日期题签与提醒侧边</span></td></tr>
<tr><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">辅助色</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">示范 #F1A863</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">短分隔线</span></td></tr>
</tbody>
</table>
```

### 用色分工

```html
<h3 style="margin:0 0 8px;color:#23497B;font:700 20px/1.42 'Songti SC',STSong,SimSun,serif;"><span leaf="">先给颜色分工</span></h3>
<section style="padding:4px 10px;margin:0 0 6px;background-color:#EAF1FF;border-left:5px solid #FCF9EF;">
<p style="margin:0;"><span leaf="" style="color:#23497B;font-weight:700;">底色　</span><span leaf="">给长标题和正文留空。</span></p>
</section>
<section style="padding:4px 10px;margin:0 0 6px;background-color:#EAF1FF;border-left:5px solid #6198EE;">
<p style="margin:0;"><span leaf="" style="color:#23497B;font-weight:700;">主色　</span><span leaf="">封面上铺一片，正文里收成一线。</span></p>
</section>
<section style="padding:4px 10px;margin:0 0 6px;background-color:#EAF1FF;border-left:5px solid #F096AD;">
<p style="margin:0;"><span leaf="" style="color:#23497B;font-weight:700;">点睛色　</span><span leaf="">只放在日期题签和提醒侧边。</span></p>
</section>
<section style="padding:4px 10px;margin:0 0 6px;background-color:#EAF1FF;border-left:5px solid #F1A863;">
<p style="margin:0;"><span leaf="" style="color:#23497B;font-weight:700;">辅助色　</span><span leaf="">留在短分隔线，帮助区分内容。</span></p>
</section>
```

### 三色用法条

```html
<section style="height:7px;background-color:#FCF9EF;font-size:0;line-height:0;margin:4px 0 2px;">
<span leaf=""><br></span>
</section>
<section style="height:7px;background-color:#6198EE;font-size:0;line-height:0;margin:4px 0 2px;">
<span leaf=""><br></span>
</section>
<section style="height:7px;background-color:#F096AD;font-size:0;line-height:0;margin:4px 0 2px;">
<span leaf=""><br></span>
</section>
<p style="margin:5px 0 0;color:#444E47;font-size:13px;line-height:1.65;"><span leaf="">依次是纸底、主色和点睛色。</span></p>
```

### 封面示范

```html
<section style="padding:13px;background-color:#6198EE;border-bottom:3px solid #F1A863;">
<p style="margin:5px 0 0;color:#444E47;font-size:13px;line-height:1.65;"><span leaf="">周末随手记</span></p>
<section style="padding:13px;background-color:#FCF9EF;">
<h2 style="margin:0 0 8px;color:#23497B;font:700 24px/1.42 'Songti SC',STSong,SimSun,serif;"><span leaf="">海边的一天</span></h2>
<p style="margin:5px 0 0;color:#444E47;font-size:13px;line-height:1.65;"><span leaf="">码头 · 花摊 · 旧书屋</span></p>
</section>
<p style="margin:8px 0 0;padding:3px 6px;background-color:#F096AD;color:#292522;font-size:13px;"><span leaf="">周六上午</span></p>
</section>
```

### 正文提示卡示范

```html
<section style="padding:11px 12px;background-color:#EAF1FF;border-top:3px solid #6198EE;border-left:4px solid #F096AD;border-bottom:2px solid #F1A863;">
<h3 style="margin:0 0 8px;color:#23497B;font:700 20px/1.42 'Songti SC',STSong,SimSun,serif;"><span leaf="">到书屋坐一会儿</span></h3>
<p style="margin:0;"><span leaf="">窗边桌子能看见海。想找小船插画，翻到</span><span leaf="" style="color:#292522;background-color:#FBE8EF;font-weight:700;">铺着蓝水的那页</span><span leaf="">。</span></p>
</section>
```

### 用色章题

```html
<h3 style="margin:0 0 8px;color:#23497B;font:700 20px/1.42 'Songti SC',STSong,SimSun,serif;"><span leaf="">用在封面</span></h3>
```

### 封面图注

```html
<p style="margin:5px 0 0;color:#444E47;font-size:13px;line-height:1.65;"><span leaf="">封面｜主色给封面划出边界，标题落在纸底上。</span></p>
```

### 正文图注

```html
<p style="margin:5px 0 0;color:#444E47;font-size:13px;line-height:1.65;"><span leaf="">正文｜保留小色条，把其余面积还给文字。</span></p>
```

### 角色与落点表

```html
<table style="width:100%;border-collapse:collapse;table-layout:fixed;text-align:left;font-size:14px;line-height:1.65;">
<thead><tr><th scope="col" style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;background-color:#EAF1FF;color:#23497B;"><span leaf="">职责</span></th><th scope="col" style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;background-color:#EAF1FF;color:#23497B;"><span leaf="">落点</span></th></tr></thead>
<tbody>
<tr><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">底色</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">承载标题与正文</span></td></tr>
<tr><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">主色</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">封面大色面与章线</span></td></tr>
<tr><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">点睛色</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">日期题签与提醒侧边</span></td></tr>
<tr><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">辅助色</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">短分隔线</span></td></tr>
</tbody>
</table>
```

### 图版配色观察

```html
<span leaf=""><img src="{{图片地址}}" alt="{{替代文本}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span>
<p style="margin:5px 0 0;color:#444E47;font-size:13px;line-height:1.65;"><span leaf="">码头｜水面和靠岸的小船</span></p>
<p style="margin:0;"><span leaf="">从图里看明暗关系，再决定标题是否需要更深。</span></p>
```

### 图注与出处

```html
<p style="margin:5px 0 0;color:#444E47;font-size:13px;line-height:1.65;"><span leaf="">图注｜沿海小镇街角。</span></p>
<p style="margin:5px 0 0;color:#444E47;font-size:13px;line-height:1.65;"><span leaf="">图源｜本篇示范插画。</span></p>
```

### 普通正文

```html
<p style="margin:0;"><span leaf="">两处用同样的深字。封面上主色占面，正文卡主要让正文读得清楚。</span></p>
```

### 关键词浅底

```html
<p style="margin:0;"><span leaf="">先核对</span><span leaf="" style="color:#292522;background-color:#FBE8EF;font-weight:700;">标题与纸底的对比</span><span leaf="">，再决定点睛色的面积。</span></p>
```

### 普通重点

```html
<p style="margin:0;"><span leaf="">点睛色先用在</span><span leaf="" style="font-weight:700;">真正需要提醒的地方</span><span leaf="">。</span></p>
```

### 条件说明

```html
<section style="padding:9px 11px;background-color:#EAF1FF;border-left:4px solid #6198EE;">
<p style="margin:0 0 4px;color:#23497B;font-size:13px;line-height:1.65;font-weight:700;"><span leaf="">观看条件</span></p>
<p style="margin:0;"><span leaf="">把封面和正文提示卡放在同一个手机宽度下看。</span></p>
</section>
```

### 常见误用

```html
<section style="padding:9px 11px;background-color:#FBE8EF;border-left:4px solid #F096AD;">
<p style="margin:0 0 4px;color:#23497B;font-size:13px;line-height:1.65;font-weight:700;"><span leaf="">检查重心</span></p>
<p style="margin:0;"><span leaf="">如果日期比封面标题更抢眼，把日期题签缩小。</span></p>
</section>
```

### 修正说明

```html
<section style="padding:9px 11px;background-color:#EAF1FF;border-left:4px solid #6198EE;">
<p style="margin:0 0 4px;color:#23497B;font-size:13px;line-height:1.65;font-weight:700;"><span leaf="">可做的小调整</span></p>
<p style="margin:0;"><span leaf="">边线颜色可以保留，缩小它的宽度就能降低抢眼程度。</span></p>
</section>
```

### 对照说明

```html
<table style="width:100%;border-collapse:collapse;table-layout:fixed;text-align:left;font-size:14px;line-height:1.65;">
<thead><tr><th scope="col" style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;background-color:#EAF1FF;color:#23497B;"><span leaf="">观察方向</span></th><th scope="col" style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;background-color:#EAF1FF;color:#23497B;"><span leaf="">封面</span></th><th scope="col" style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;background-color:#EAF1FF;color:#23497B;"><span leaf="">提示卡</span></th></tr></thead>
<tbody>
<tr><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">主色</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">占大面</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">收成短线</span></td></tr>
<tr><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">文字</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">先读题名</span></td><td style="padding:7px 5px;border-bottom:1px solid #F1A863;overflow-wrap:break-word;"><span leaf="">先读说明</span></td></tr>
</tbody>
</table>
```

### 带来源的摘句

```html
<section style="padding:9px 11px;background-color:#FBE8EF;border-left:4px solid #F096AD;">
<p style="margin:0 0 4px;color:#23497B;font-size:13px;line-height:1.65;font-weight:700;"><span leaf="">样稿笔记</span></p>
<p style="margin:0;"><span leaf="">「色块缩小后，文章会更容易读。」</span></p>
</section>
```

### 封面制作有序清单

```html
<section style="padding:7px 0 5px;border-top:1px solid #F1A863;">
<p style="margin:0 0 4px;"><span leaf="" style="color:#23497B;font-weight:700;">1．</span><span leaf="">先选纸底。</span></p>
<p style="margin:0 0 4px;"><span leaf="" style="color:#23497B;font-weight:700;">2．</span><span leaf="">把主色放在封面边缘。</span></p>
<p style="margin:0 0 4px;"><span leaf="" style="color:#23497B;font-weight:700;">3．</span><span leaf="">确认题签只标重要信息。</span></p>
</section>
```

### 用色要点列表

```html
<section style="padding:7px 0 5px;border-top:1px solid #F1A863;">
<p style="margin:0 0 4px;"><span leaf="" style="color:#23497B;font-weight:700;">·　</span><span leaf="">正文优先留出干净底色。</span></p>
<p style="margin:0 0 4px;"><span leaf="" style="color:#23497B;font-weight:700;">·　</span><span leaf="">把大色面缩成短线。</span></p>
</section>
```

### 用色问答

```html
<h3 style="margin:0 0 8px;color:#23497B;font:700 20px/1.42 'Songti SC',STSong,SimSun,serif;"><span leaf="">为什么正文卡的色面积更小？</span></h3>
<p style="margin:0;"><span leaf="">读者已经进入文章，颜色可以把空间让给正文。</span></p>
```

### 行内代码

```html
<p style="margin:0;"><span leaf="">用 </span><span leaf="" style="font-family:Consolas,Menlo,monospace;">main</span><span leaf=""> 指代主色字段。</span></p>
```

### 代码围栏

```html
<section style="padding:9px 11px;background-color:#EAF1FF;color:#292522;">
<p style="margin:0;font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;"><span leaf="">paper: #FCF9EF</span></p>
<p style="margin:0;font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;"><span leaf="">main: #6198EE</span></p>
<p style="margin:0;font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;"><span leaf="">accent: #F096AD</span></p>
</section>
```

### 延伸练习

```html
<h3 style="margin:0 0 8px;color:#23497B;font:700 20px/1.42 'Songti SC',STSong,SimSun,serif;"><span leaf="">换一张图片再配一次</span></h3>
<p style="margin:0;"><span leaf="">先保留纸底和文字，看看只换主色会带来什么变化。</span></p>
```

### 同配方收束

```html
<section style="padding:9px 11px;background-color:#FBE8EF;border-left:4px solid #F096AD;">
<p style="margin:0 0 4px;color:#23497B;font-size:13px;line-height:1.65;font-weight:700;"><span leaf="">套用这组配色时</span></p>
<p style="margin:0;"><span leaf="">先定纸底和标题，再选栏目主色。最后才给一处需要读者注意的信息上点睛色。</span></p>
</section>
```

### 作者与勘误

```html
<p style="margin:5px 0 0;color:#444E47;font-size:13px;line-height:1.65;"><span leaf="">文字与排版｜栏目编辑。勘误｜本刊编辑部。</span></p>
```

## 3. 文章骨架

交代用途 → 颜色分工 → 跨载体演示 → 配方回看

先交代稿件的应用场景，再安排已有的颜色角色和用途。示范按原稿给出的载体布置，只有素材齐全时才使用双载体对照。篇末用原稿结论回收到可照用的配方。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:24px 20px 26px;background-color:#FCF9EF;color:#292522;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.9;letter-spacing:0.5px;overflow-wrap:break-word;">
<p style="margin:0;"><span leaf="">文章正文。</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 配色应用 | 用途与导语、用色分工、两个载体示范、同配方收束 | 条件说明、配色资料 |
| 封面拆解 | 配方总览、封面示范、正文提示卡示范 | 对照说明、常见误用 |
| 复用练习 | 配方总览、制作清单、正文提示卡示范 | 复核结果、延伸练习 |

## 5. Markdown → 组件映射

| 原稿元素 | 组件或规则 |
| --- | --- |
| 文章标题 / 导语 | 用途与导语 |
| 二级、三级标题 | 用色章题或角色小题签 |
| 普通段落 | 普通正文或两段说明，逐段保留换行 |
| 正文引文 / 题记 | 带来源的摘句或篇首题记，保留出处 |
| 图片 / GIF / 图注 | 图版配色观察或图注与出处，封面示范只配原稿提供的素材 |
| 表格 / 对照 | 配方总览、角色与落点表或对照说明 |
| 列表 / 步骤 | 用色要点列表或封面制作有序清单 |
| 分隔线 | 简短段间分隔 |
| 结尾 / 署名 | 同配方收束或作者与勘误，保留原稿结尾语义 |
| 加粗 / 关键词 | 普通重点或关键词浅底 |
| 代码围栏 | 代码围栏，逐行保留字符与缩进 |
| 行内代码 | 等宽文字 leaf，字号随正文 |
| 来源 / 延伸阅读 | 按原稿保留标题、出处和链接 |
