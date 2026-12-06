# 主题图鉴 · 晴空柠檬

先列出条目，再用等权图文单元逐项介绍，篇末横向回看。

[完整组件样张](../article-style-demo/theme-previews/theme-topic-atlas.html) · [原同文样张](../article-style-demo/attachment-palette-demos/index.html#atlas) · [版式与配色试配](../article-style-demo/layout-palette-mixer/index.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#91D1F0` |
| 浅底 | `#E9F6FC` |
| 点睛色 | `#FBEC7F` |
| 标题色 | `#204F67` |
| 正文色 | `#292522` |
| 图注色 | `#444E47` |
| 页面底色 | `#FFFDED` |
| 分隔线 | `#D4DFD9` |
| 结尾与提示底色 | `#F9F5DE` |
| 关键词浅底 | `#FFF3BF` |
| 浅底关键词文字 | `#292522` |
| 正文 | 17px，行高 1.9，字距 0.5px |
| 字体 | 章题宋体，正文系统无衬线 |
| 版心 | 677px，四周内距 24px 20px 26px |

## 2. 组件 HTML

按来稿替换示例文字。原稿没有提供的图、注释或资料按需省略。选用其他配色时按[配色库](palette-library.md)的角色取值。

### 短题与导语

```html
<h2 style="margin:0 0 8px;color:#204F67;font:700 24px/1.42 'Songti SC',STSong,SimSun,serif;"><span leaf="">海边小镇的三个停留点</span></h2>
<p style="margin:0;"><span leaf="">从码头走到街角，再拐进一间旧书屋。三个地方各有一处值得停下来的细节。</span></p>
```

### 条目目录

```html
<p style="margin:0;padding:7px 10px;color:#204F67;font-size:14px;font-weight:700;background-color:#E9F6FC;border-left:4px solid #FBEC7F;border-bottom:2px solid #91D1F0;"><span leaf="">码头　／　花摊　／　旧书屋</span></p>
```

### 标准图文条目

```html
<section style="padding-top:9px;border-top:1px solid #D4DFD9;">
<h3 style="margin:0 0 8px;color:#204F67;font:700 20px/1.42 'Songti SC',STSong,SimSun,serif;"><span leaf="">码头的蓝</span></h3>
<span leaf=""><img src="{{图片地址}}" alt="{{替代文本}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span>
<p style="margin:5px 0 0;color:#444E47;font-size:13px;line-height:1.65;"><span leaf="">码头｜水面和靠岸的小船</span></p>
<p style="margin:7px 0 0;"><span leaf="">水面和船把视线往外带，橙色救生圈把它拉回船边。</span></p>
</section>
```

### 无图条目

```html
<h3 style="margin:0 0 8px;color:#204F67;font:700 20px/1.42 'Songti SC',STSong,SimSun,serif;"><span leaf="">巷子尽头的小门</span></h3>
<p style="margin:0;"><span leaf="">从门口经过时，先看到门上的旧铜把手。</span></p>
```

### 条目章题

```html
<h3 style="margin:0 0 8px;color:#204F67;font:700 20px/1.42 'Songti SC',STSong,SimSun,serif;"><span leaf="">靠窗的旧书屋</span></h3>
```

### 条目内小标题

```html
<p style="margin:0;color:#204F67;font-weight:700;"><span leaf="">窗边桌面</span></p>
```

### 条目观察短记

```html
<p style="margin:0;"><span leaf="">浅蓝布棚下面摆着白花，陶罐在斜阳里显得更暖。</span></p>
```

### 条目横向回看

```html
<table style="width:100%;border-collapse:collapse;table-layout:fixed;text-align:left;font-size:14px;line-height:1.65;">
<thead><tr><th scope="col" style="padding:7px 5px;border-bottom:1px solid #D4DFD9;overflow-wrap:break-word;background-color:#E9F6FC;color:#204F67;"><span leaf="">条目</span></th><th scope="col" style="padding:7px 5px;border-bottom:1px solid #D4DFD9;overflow-wrap:break-word;background-color:#E9F6FC;color:#204F67;"><span leaf="">适合看什么</span></th></tr></thead>
<tbody>
<tr><td style="padding:7px 5px;border-bottom:1px solid #D4DFD9;overflow-wrap:break-word;"><span leaf="">码头</span></td><td style="padding:7px 5px;border-bottom:1px solid #D4DFD9;overflow-wrap:break-word;"><span leaf="">水面和船</span></td></tr>
<tr><td style="padding:7px 5px;border-bottom:1px solid #D4DFD9;overflow-wrap:break-word;"><span leaf="">花摊</span></td><td style="padding:7px 5px;border-bottom:1px solid #D4DFD9;overflow-wrap:break-word;"><span leaf="">街角光色</span></td></tr>
<tr><td style="padding:7px 5px;border-bottom:1px solid #D4DFD9;overflow-wrap:break-word;"><span leaf="">旧书屋</span></td><td style="padding:7px 5px;border-bottom:1px solid #D4DFD9;overflow-wrap:break-word;"><span leaf="">窗边静物</span></td></tr>
</tbody>
</table>
```

### 条目顺读清单

```html
<section style="padding:7px 0 5px;border-top:1px solid #D4DFD9;">
<p style="margin:0 0 4px;"><span leaf="" style="color:#204F67;font-weight:700;">1．</span><span leaf="">到码头看水面。</span></p>
<p style="margin:0 0 4px;"><span leaf="" style="color:#204F67;font-weight:700;">2．</span><span leaf="">在街角看白花与布棚。</span></p>
<p style="margin:0 0 4px;"><span leaf="" style="color:#204F67;font-weight:700;">3．</span><span leaf="">走到书屋窗前看书页。</span></p>
</section>
```

### 图版与图注

```html
<span leaf=""><img src="{{图片地址}}" alt="{{替代文本}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span>
<p style="margin:5px 0 0;color:#444E47;font-size:13px;line-height:1.65;"><span leaf="">街角｜花摊旁的浅蓝布棚</span></p>
```

### 图注与出处

```html
<p style="margin:5px 0 0;color:#444E47;font-size:13px;line-height:1.65;"><span leaf="">图注｜沿海街角的白花。</span></p>
<p style="margin:5px 0 0;color:#444E47;font-size:13px;line-height:1.65;"><span leaf="">图源｜本篇示范画面。</span></p>
```

### 连续正文

```html
<p style="margin:0 0 12px;"><span leaf="">码头离街角不远，沿石墙往前走几步就能到花摊。</span></p>
<p style="margin:0;"><span leaf="">再往里走是书屋。进门向外看，视线又能回到海边。</span></p>
```

### 关键词浅底

```html
<p style="margin:0;"><span leaf="">停在码头时，可以先看</span><span leaf="" style="color:#292522;background-color:#FFF3BF;font-weight:700;">船和水面相接的地方</span><span leaf="">。</span></p>
```

### 普通重点

```html
<p style="margin:0;"><span leaf="">书屋里最适合停留的是</span><span leaf="" style="font-weight:700;">靠窗木桌</span><span leaf="">。</span></p>
```

### 条目切换线

```html
<section style="height:1px;background-color:#D4DFD9;font-size:0;line-height:0;">
<span leaf=""><br></span>
</section>
```

### 篇首题记

```html
<p style="margin:0 0 8px;color:#204F67;font-family:'Songti SC',STSong,SimSun,serif;"><span leaf="">「先看海面，再走到巷子里。」</span></p>
```

### 带出处短引

```html
<section style="padding:9px 11px;background-color:#F9F5DE;border-left:4px solid #FBEC7F;">
<p style="margin:0 0 4px;color:#204F67;font-size:13px;line-height:1.65;font-weight:700;"><span leaf="">步行札记</span></p>
<p style="margin:0;"><span leaf="">「第一次停下来，是因为那只橙色救生圈。」</span></p>
</section>
```

### 小提示

```html
<section style="padding:9px 11px;background-color:#F9F5DE;border-left:4px solid #FBEC7F;">
<p style="margin:0 0 4px;color:#204F67;font-size:13px;line-height:1.65;font-weight:700;"><span leaf="">想慢一点</span></p>
<p style="margin:0;"><span leaf="">从书屋窗边回望，能看见前面两处经过的地方。</span></p>
</section>
```

### 简短对照

```html
<table style="width:100%;border-collapse:collapse;table-layout:fixed;text-align:left;font-size:14px;line-height:1.65;">
<thead><tr><th scope="col" style="padding:7px 5px;border-bottom:1px solid #D4DFD9;overflow-wrap:break-word;background-color:#E9F6FC;color:#204F67;"><span leaf="">条件</span></th><th scope="col" style="padding:7px 5px;border-bottom:1px solid #D4DFD9;overflow-wrap:break-word;background-color:#E9F6FC;color:#204F67;"><span leaf="">去哪里</span></th></tr></thead>
<tbody>
<tr><td style="padding:7px 5px;border-bottom:1px solid #D4DFD9;overflow-wrap:break-word;"><span leaf="">要看船</span></td><td style="padding:7px 5px;border-bottom:1px solid #D4DFD9;overflow-wrap:break-word;"><span leaf="">码头</span></td></tr>
<tr><td style="padding:7px 5px;border-bottom:1px solid #D4DFD9;overflow-wrap:break-word;"><span leaf="">想坐一会</span></td><td style="padding:7px 5px;border-bottom:1px solid #D4DFD9;overflow-wrap:break-word;"><span leaf="">旧书屋</span></td></tr>
</tbody>
</table>
```

### 现场问答

```html
<h3 style="margin:0 0 8px;color:#204F67;font:700 20px/1.42 'Songti SC',STSong,SimSun,serif;"><span leaf="">想先从哪一处看起？</span></h3>
<p style="margin:0;"><span leaf="">想看开阔画面可从码头读起，想看静物可直接读书屋。</span></p>
```

### 行内代码

```html
<p style="margin:0;"><span leaf="">整理素材时，可用 </span><span leaf="" style="font-family:Consolas,Menlo,monospace;">stop_id</span><span leaf=""> 标记条目。</span></p>
```

### 代码围栏

```html
<section style="padding:9px 11px;background-color:#E9F6FC;color:#292522;">
<p style="margin:0;font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;"><span leaf="">stop_id: harbor</span></p>
<p style="margin:0;font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;"><span leaf="">image: harbor.webp</span></p>
</section>
```

### 延伸阅读

```html
<h3 style="margin:0 0 8px;color:#204F67;font:700 20px/1.42 'Songti SC',STSong,SimSun,serif;"><span leaf="">同一条街，午后再走一次</span></h3>
<p style="margin:0;"><span leaf="">可以对照光向改变后最先被看见的物件。</span></p>
```

### 回看卡

```html
<section style="padding:9px 11px;background-color:#F9F5DE;border-left:4px solid #FBEC7F;">
<p style="margin:0 0 4px;color:#204F67;font-size:13px;line-height:1.65;font-weight:700;"><span leaf="">三个停留点回看</span></p>
<p style="margin:0;"><span leaf="">想看开阔水面，去码头。想看街角光色，去花摊。想坐下来翻几页书，走到窗边。</span></p>
</section>
```

### 末图回望

```html
<span leaf=""><img src="{{图片地址}}" alt="{{替代文本}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span>
<p style="margin:5px 0 0;color:#444E47;font-size:13px;line-height:1.65;"><span leaf="">书屋｜木桌上摊着一本书</span></p>
```

### 作者与勘误

```html
<p style="margin:5px 0 0;color:#444E47;font-size:13px;line-height:1.65;"><span leaf="">文字与排版｜栏目编辑。勘误｜本刊编辑部。</span></p>
```

## 3. 文章骨架

条目总览 → 逐项图文 → 横向回看

先列出可独立阅读的条目。按原稿顺序为每项保留短题、原图、图注和观察，篇末可用已有的总结或对照回看。条目目录只有原文有相应段落或用户允许提取时启用。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:24px 20px 26px;background-color:#FFFDED;color:#292522;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.9;letter-spacing:0.5px;overflow-wrap:break-word;">
<p style="margin:0;"><span leaf="">文章正文。</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 图文清单 | 条目目录、标准图文条目、条目横向回看 | 无图条目、属性说明 |
| 绘本或作品选读 | 短题与导语、图文条目、回看卡 | 出处、短引、延伸阅读 |
| 街区小专题 | 条目目录、条目顺读清单、图文条目 | 末图、观察提醒 |

## 5. Markdown → 组件映射

| 原稿元素 | 组件或规则 |
| --- | --- |
| 文章标题 / 导语 | 短题与导语 |
| 二级、三级标题 | 条目章题、条目内小标题 |
| 普通段落 | 连续正文或条目观察短记，逐段保留 |
| 正文引文 / 题记 | 带出处短引或篇首题记，保留原稿署名 |
| 图片 / GIF / 图注 | 标准图文条目或图版与图注，图片缺失时用无图条目 |
| 对照 / 数据 | 原稿有对照字段时用条目横向回看或简短对照 |
| 列表 | 条目顺读清单，保留有序或无序语义 |
| 分隔线 | 条目切换线 |
| 结尾 / 署名 | 回看卡、篇尾一句或作者与勘误，按稿件保留 |
| 加粗 / 关键词 | 普通重点或关键词浅底 |
| 代码围栏 | 代码围栏，逐行保留字符与缩进 |
| 行内代码 | 等宽文字 leaf，字号随正文 |
| 来源 / 延伸阅读 | 按原稿保留标题、出处和链接 |
