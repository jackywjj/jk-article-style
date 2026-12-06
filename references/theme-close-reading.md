# 一图细读 · 海岸蓝橙

带着一个问题看全图，按画面位置或视线顺序逐处读细节，最后回到开头的问题。适用于插画赏析、绘本跨页和封面解读。

[查看 48 个组件与渔港试排](../article-style-demo/harbor-layout-comparison/close-reading-components.html) · [查看库内同文预览](../article-style-demo/all-theme-preview.html#theme-close-reading)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#3673B5` |
| 浅底 | `#E4F2FC` |
| 点睛色 | `#EE8D50` |
| 标题色 | `#1B4E78` |
| 正文色 | `#292522` |
| 图注与弱信息 | `#444E47` |
| 页面底色 | `#FFF8EE` |
| 观察导线 | `#A1CDEF` |
| 区块分隔线 | `#D8E1E5` |
| 摘句浅底 | `#FCEAD8` |
| 关键词浅底 | `#E4F2FC` |
| 浅底关键词文字 | `#292522` |
| 代码底色 | `#163B58` |
| 代码文字 | `#F5F9FD` |
| 正文 | 17px，行高 1.9，字距 0.5px，系统无衬线 |
| 标题 | 24px 主标题，19px 章题，宋体设备回退 |
| 版心与内距 | 677px 上限，上右下左 24px／20px／30px／20px |
| 圆角与阴影 | 直角，无阴影 |

海岸蓝作转场线和结论线，云海蓝作连续观察的细导线。落日橙用于摘句和提示的侧边，配深墨文字。图注紧跟对应图，普通正文和章题左对齐。

## 2. 组件 HTML

示例文字按原稿逐项替换。图版使用原稿中对应的整图或局部图。图片的替代文本、图注、来源与原稿对应。已知原宽高时补上实际值。

### 标题与提问

```html
<h2 style="margin:0 0 10px;font:700 24px/1.45 'Songti SC',STSong,SimSun,serif;color:#1B4E78;"><span leaf="">目光怎样走进清晨渔港</span></h2>
<p style="margin:0;"><span leaf="">蓝色铺满水面，为什么最先被认出来的，却是船边那只小小的救生圈？</span></p>
```

### 导读提要

```html
<section style="padding:9px 12px;border-left:3px solid #3673B5;background-color:#E4F2FC;">
<p style="margin:0;font-size:13px;line-height:1.6;color:#1B4E78;font-weight:700;margin-bottom:4px;"><span leaf="">先看哪里</span></p>
<p style="margin:0;"><span leaf="">先看水面留下的空间，再看船边的橙，最后顺着倒影回到岸上。</span></p>
</section>
```

### 观看顺序

```html
<section style="padding-left:13px;border-left:1px solid #A1CDEF;">
<p style="margin:0;"><span leaf="" style="color:#1B4E78;font-weight:700;">左侧　</span><span leaf="">看散开的水纹。</span></p>
<p style="margin:0;"><span leaf="" style="color:#1B4E78;font-weight:700;">右上　</span><span leaf="">找救生圈和倒影。</span></p>
<p style="margin:0;"><span leaf="" style="color:#1B4E78;font-weight:700;">右下　</span><span leaf="">看石阶把目光带回岸边。</span></p>
</section>
```

### 观察章题

```html
<section style="padding-left:13px;border-left:1px solid #A1CDEF;">
<h3 style="margin:0 0 5px;font:700 19px/1.45 'Songti SC',STSong,SimSun,serif;color:#1B4E78;"><span leaf="">让海水留出空间</span></h3>
<p style="margin:0;"><span leaf="">左侧留给大片蓝水，浅金色的浮光一直散到船旁。</span></p>
</section>
```

### 定位小标题

```html
<p style="margin:0;"><span leaf="" style="color:#1B4E78;font-weight:700;">船舷下方　</span><span leaf="">水纹把倒影分成几段。</span></p>
```

### 连续正文

```html
<p style="margin:0 0 9px;"><span leaf="">近处的水比较亮，越过浮光往远处看，蓝色一点点压深。白船进入画面时，水面依然留着充足的空间。</span></p>
<p style="margin:0;"><span leaf="">把目光拉回右下角，石阶和缆绳把蓝色里那点暖意接到了岸上。</span></p>
```

### 浅底关键词

```html
<p style="margin:0;"><span leaf="">在大片冷蓝里，</span><span leaf="" style="font-weight:700;color:#292522;background-color:#E4F2FC;">一小块橙色</span><span leaf="">就足以标出船的位置。</span></p>
```

### 纯粗体

```html
<p style="margin:0;"><span leaf="">第一眼可以先找</span><span leaf="" style="font-weight:700;">白船与橙圈的交界</span><span leaf="">。</span></p>
```

### 图文转场

```html
<p style="margin:0;padding:9px 0;border-top:1px solid #A1CDEF;color:#1B4E78;"><span leaf="">顺着倒影往右看，下一处是受光的石阶。</span></p>
```

### 章节分隔

```html
<section style="width:36px;height:2px;background-color:#3673B5;font-size:0;line-height:0;margin:12px 0;">
<span leaf=""><br></span>
</section>
```

### 连续观察组

```html
<section style="padding-left:13px;border-left:1px solid #A1CDEF;">
<h3 style="margin:0 0 5px;font:700 19px/1.45 'Songti SC',STSong,SimSun,serif;color:#1B4E78;"><span leaf="">水面先铺开</span></h3>
<p style="margin:0 0 12px;"><span leaf="">冷蓝建立画面的大关系。</span></p>
<h3 style="margin:0 0 5px;font:700 19px/1.45 'Songti SC',STSong,SimSun,serif;color:#1B4E78;"><span leaf="">橙色把目光拉近</span></h3>
<p style="margin:0 0 12px;"><span leaf="">船和水之间，暖色只集中在一个很小的物件上。</span></p>
<h3 style="margin:0 0 5px;font:700 19px/1.45 'Songti SC',STSong,SimSun,serif;color:#1B4E78;"><span leaf="">由倒影回到石阶</span></h3>
<p style="margin:0;"><span leaf="">走到这里，画面的远近才连在一起。</span></p>
</section>
```

### 局部图与观察

```html
<section style="padding-left:13px;border-left:1px solid #A1CDEF;">
<h3 style="margin:0 0 5px;font:700 19px/1.45 'Songti SC',STSong,SimSun,serif;color:#1B4E78;"><span leaf="">船舷和倒影</span></h3>
<section style="margin:0;">
<span leaf=""><img src="{{图片地址}}" alt="{{替代文本}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span>
<p style="margin:0;font-size:13px;line-height:1.6;color:#444E47;margin-top:6px;"><span leaf="">局部｜救生圈和被水纹打散的倒影</span></p>
</section>
<p style="margin:8px 0 0;"><span leaf="">救生圈的实色集中在船身上，倒影则分散在水纹里。</span></p>
</section>
```

### 篇首题记

```html
<p style="margin:0;padding:8px 0;text-align:center;color:#1B4E78;font-family:'Songti SC',STSong,SimSun,serif;"><span leaf="">「天色还早，船边已经亮了。」</span></p>
```

### 带出处的引文

```html
<section style="padding:9px 12px;border-left:3px solid #EE8D50;background-color:#FCEAD8;">
<p style="margin:0;font-family:'Songti SC',STSong,SimSun,serif;"><span leaf="">「先给水面留白，船的位置自然会被看见。」</span></p>
<p style="margin:0;font-size:13px;line-height:1.6;color:#444E47;margin-top:5px;"><span leaf="">摘自本篇构图笔记</span></p>
</section>
```

### 完整主图

```html
<section style="margin:0;">
<span leaf=""><img src="{{图片地址}}" alt="{{替代文本}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span>
<p style="margin:0;font-size:13px;line-height:1.6;color:#444E47;margin-top:6px;"><span leaf="">全图｜蓝水、白船和临水石阶</span></p>
</section>
```

### 独立局部图版

```html
<section style="margin:0;">
<span leaf=""><img src="{{图片地址}}" alt="{{替代文本}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span>
<p style="margin:0;font-size:13px;line-height:1.6;color:#444E47;margin-top:6px;"><span leaf="">局部｜石阶朝水面逐级下降</span></p>
</section>
```

### 图注与来源

```html
<p style="margin:0;font-size:13px;line-height:1.6;color:#444E47;"><span leaf="">全图｜蓝水、白船和临水石阶</span></p>
<p style="margin:0;font-size:13px;line-height:1.6;color:#444E47;margin-top:2px;"><span leaf="">画面来源｜本篇示范插画</span></p>
```

### 观察提示

```html
<section style="padding:9px 12px;border-left:3px solid #EE8D50;background-color:#FCEAD8;">
<p style="margin:0;font-size:13px;line-height:1.6;color:#1B4E78;font-weight:700;margin-bottom:4px;"><span leaf="">试试看</span></p>
<p style="margin:0;"><span leaf="">遮住右上方的救生圈，看看视线会不会先落在石阶。</span></p>
</section>
```

### 观察问答

```html
<h3 style="margin:0 0 5px;font:700 19px/1.45 'Songti SC',STSong,SimSun,serif;color:#1B4E78;"><span leaf="">为什么橙色更显眼？</span></h3>
<p style="margin:0;"><span leaf="">它面积小，位置集中，周围又是大面积冷蓝。</span></p>
```

### 观察要点列表

```html
<section style="padding-left:13px;border-left:1px solid #A1CDEF;">
<p style="margin:0;"><span leaf="" style="color:#1B4E78;font-weight:700;">•　</span><span leaf="">左边看浮光的间距。</span></p>
<p style="margin:0;"><span leaf="" style="color:#1B4E78;font-weight:700;">•　</span><span leaf="">右上看救生圈的轮廓。</span></p>
<p style="margin:0;"><span leaf="" style="color:#1B4E78;font-weight:700;">•　</span><span leaf="">右下看石阶的亮边。</span></p>
</section>
```

### 有序观察清单

```html
<section style="padding-left:13px;border-left:1px solid #A1CDEF;">
<p style="margin:0;"><span leaf="" style="color:#1B4E78;font-weight:700;">1.　</span><span leaf="">看整图，找第一眼停留处。</span></p>
<p style="margin:0;"><span leaf="" style="color:#1B4E78;font-weight:700;">2.　</span><span leaf="">看局部，说明颜色怎样分布。</span></p>
<p style="margin:0;"><span leaf="" style="color:#1B4E78;font-weight:700;">3.　</span><span leaf="">回到整图，检查是否还能辨认。</span></p>
</section>
```

### 区域对照表

```html
<table style="width:100%;border-collapse:collapse;table-layout:fixed;text-align:left;font-size:14px;line-height:1.65;">
<thead style="background-color:#E4F2FC;color:#1B4E78;"><tr><th scope="col" style="padding:7px;border-bottom:1px solid #A1CDEF;text-align:left;overflow-wrap:break-word;"><span leaf="">画面位置</span></th><th scope="col" style="padding:7px;border-bottom:1px solid #A1CDEF;text-align:left;overflow-wrap:break-word;"><span leaf="">颜色关系</span></th><th scope="col" style="padding:7px;border-bottom:1px solid #A1CDEF;text-align:left;overflow-wrap:break-word;"><span leaf="">观看作用</span></th></tr></thead>
<tbody>
<tr><td style="padding:7px;border-bottom:1px solid #D8E1E5;overflow-wrap:break-word;"><span leaf="">左侧水面</span></td><td style="padding:7px;border-bottom:1px solid #D8E1E5;overflow-wrap:break-word;"><span leaf="">冷蓝为主</span></td><td style="padding:7px;border-bottom:1px solid #D8E1E5;overflow-wrap:break-word;"><span leaf="">铺开空间</span></td></tr>
<tr><td style="padding:7px;border-bottom:1px solid #D8E1E5;overflow-wrap:break-word;"><span leaf="">右上船舷</span></td><td style="padding:7px;border-bottom:1px solid #D8E1E5;overflow-wrap:break-word;"><span leaf="">蓝白衬橙</span></td><td style="padding:7px;border-bottom:1px solid #D8E1E5;overflow-wrap:break-word;"><span leaf="">定位焦点</span></td></tr>
<tr><td style="padding:7px;border-bottom:1px solid #D8E1E5;overflow-wrap:break-word;"><span leaf="">右下石阶</span></td><td style="padding:7px;border-bottom:1px solid #D8E1E5;overflow-wrap:break-word;"><span leaf="">暖白与淡黄</span></td><td style="padding:7px;border-bottom:1px solid #D8E1E5;overflow-wrap:break-word;"><span leaf="">收回目光</span></td></tr>
</tbody>
</table>
```

### 行内代码

```html
<p style="margin:0;"><span leaf="">图稿字段 </span><span leaf="" style="font-family:Consolas,Menlo,monospace;background-color:#E4F2FC;padding:1px 3px;">focus</span><span leaf=""> 用来记录第一眼的停留位置。</span></p>
```

### 代码围栏

```html
<section style="padding:10px 12px;background-color:#163B58;color:#F5F9FD;">
<p style="margin:0;font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.6;"><span leaf="">focus: life_ring</span></p>
<p style="margin:0;font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.6;"><span leaf="">panel: harbor</span></p>
<p style="margin:0;font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.6;"><span leaf="">crop: right_upper</span></p>
</section>
```

### 延伸阅读

```html
<h3 style="margin:0 0 5px;font:700 19px/1.45 'Songti SC',STSong,SimSun,serif;color:#1B4E78;"><span leaf="">看另一种取景</span></h3>
<p style="margin:0;"><span leaf="">试着读一张把主物件放在画面中央的图，对照第一次停留的位置。</span></p>
```

### 回应开篇问题

```html
<section style="padding:11px 12px;border-top:2px solid #3673B5;background-color:#E4F2FC;">
<p style="margin:0;"><span leaf="">救生圈先被看见，靠的是它附近大片冷蓝。倒影和石阶随后接力，让目光在画面里多走了一程。</span></p>
</section>
```

### 尾图回望

```html
<section style="margin:0;">
<span leaf=""><img src="{{图片地址}}" alt="{{替代文本}}" style="display:block;max-width:100%;height:auto;margin:0 auto;"></span>
<p style="margin:0;font-size:13px;line-height:1.6;color:#444E47;margin-top:6px;"><span leaf="">回到全图｜蓝水、橙圈和石阶现在连成一条视线路线</span></p>
</section>
```

### 作者落款

```html
<p style="margin:0;font-size:13px;line-height:1.6;color:#444E47;padding-top:7px;border-top:1px solid #A1CDEF;"><span leaf="">文字与排版｜栏目编辑</span></p>
```

## 3. 文章骨架

标题与观看问题 → 全图和原图注 → 连续观察组（按画面位置或原文视线顺序） → 原稿已有的摘句或复看提示 → 回应开篇问题 → 按需保留末图、署名和出处。

- 主图按原稿位置就近使用「完整主图」。原稿在正文中才出现图片时，保留原有位置。
- 连续观察组容纳两处或以上观察。单处观察用章题和正文。没有局部原图时用正文观察或原稿提供的定位说明。
- 开篇没有提问时沿用原稿导语。篇末有回应或回扣时用收束组件，按原稿语义保留结尾。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:24px 20px 30px;background-color:#FFF8EE;color:#292522;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.9;letter-spacing:0.5px;overflow-wrap:break-word;">
<p style="margin:0;"><span leaf="">文章正文示例。</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 插画赏析 | 标题与提问、完整主图、连续观察组、回应开篇问题 | 导读提要、局部图与观察、尾图回望 |
| 绘本跨页 | 完整主图、观看顺序、局部图与观察 | 观察提示、带出处的引文、图注与来源 |
| 封面解读 | 标题与提问、完整主图、观察章题、回应开篇问题 | 定位小标题、区域对照表、延伸阅读 |

## 5. Markdown → 组件映射

| 原稿元素 | 组件与使用条件 |
| --- | --- |
| 文章标题 / front matter title | 用「标题与提问」的标题样式。只有原稿包含问题或导语时才填入相应段落。 |
| 二级或三级标题 | 主观察点用「观察章题」。短位置提示用「定位小标题」。相邻观察按原顺序放入「连续观察组」。 |
| 普通正文 | 按「连续正文」保留原有段落。单段保留所在观察区字级。 |
| 开篇题记 / 正文引用 | 题记用「篇首题记」，正文引文用「带出处的引文」。有原稿署名时保留署名，缺少出处时省略出处行。 |
| 加粗 / 关键词高亮 | 普通重点用「纯粗体」，语义关键处用「浅底关键词」。行内浅底统一 `#E4F2FC`。 |
| 图片 / GIF / 图注 | 原稿整图用「完整主图」，原稿已有局部图和对应说明时用「局部图与观察」，独立局部图用「独立局部图版」。图注紧跟对应图。 |
| 列表 / 有序列表 | 用「观察要点列表」或「有序观察清单」，保留原文顺序与标记。 |
| 表格 / 数据 | 原稿有区域或视角对照字段时可用「区域对照表」。保留字段、单位和比较条件。 |
| 问答 / 提示 | 按原稿的问答或提示语义用「观察问答」或「观察提示」。 |
| 分隔线 | 原稿有转场语用「图文转场」，纯分隔用「章节分隔」。 |
| 代码围栏 | 用「代码围栏」，逐行保留代码、空行和缩进，长行自然换行。 |
| 行内代码 | 用「行内代码」的等宽 leaf，沿用所在段落字号。 |
| 来源 / 延伸阅读 / 链接 | 保留原稿标题、来源和对应链接，按排版规范处理链接样式。 |
| 结语 / 末图 / 署名 | 按原稿选「回应开篇问题」「尾图回望」或「作者落款」，各保留原位置。 |
