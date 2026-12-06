# 图记 · 雾蓝

影像先于文字，以图注、对照画幅和短记串起观察。适用于摄影、展览记录、生活观察。

[查看全部 48 个样张](../article-style-demo/theme-previews/theme-mist-photo-notes.html)

按[图记共享骨架](theme-photo-notes.md)选型，本页提供雾蓝配色的组件和样式。

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#375C62` |
| 浅底 | `#EEF4F2` |
| 点睛色 | `#735949` |
| 正文色 | `#2D3838` |
| 分隔线 | `#D4E1DD` |
| 页面底色 | `#FFFFFF` |
| 反白色 | `#FFFFFF` |
| 关键词浅底 | `#DCEAE6` |
| 浅底关键词文字 | `#2D3838` |
| 字体栈 | `-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif` |
| 正文 | `17px / 1.9` |
| 版心与内距 | `677px / 22px 20px 16px` |
| 常规圆角 | `2px` |
| 字距 | `0.5px` |

## 2. 组件 HTML

示例用来确认阅读层级。按来稿替换示例文字、数据和图片地址，保留内联布局与 leaf；没有的栏目按配方省略。组件顺序以第三、四节为准。

### 两种关键词强调

浅底只给决定读者理解或操作的重点。其他要点可用纯粗体，沿用所在段落文字色。

```html
<span leaf="" style="background-color:#DCEAE6;color:#2D3838;font-weight:700;padding:1px 4px;border-radius:3px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 开场图版

```html
<section style="margin:0 0 39px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="560" height="190" alt="头图构图占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.9;color:#375C62;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">开场图注占位</span></p>
</section><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;text-align:center;margin-top:7px;"><span leaf="">先看</span><span leaf="" style="background-color:#DCEAE6;color:#2D3838;font-weight:700;padding:1px 4px;border-radius:3px;">画面中心</span><span leaf="">和视线会停下的位置。</span></p>
</section>
```

### 短题地图

```html
<section style="margin:0 0 39px;">
<section style="padding:16px 10px 20px;border-bottom:1px solid #D4E1DD;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">图像观察</span></p><h2 style="margin:0;color:#375C62;font-size:24px;line-height:1.45;font-weight:700;text-align:center;margin:6px 0 8px;"><span leaf="">题名与观察对象占位</span></h2><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;text-align:center;"><span leaf="">正文聚焦</span><span leaf="" style="font-weight:700;">当下所见</span><span leaf="">，并交代图版顺序。</span></p>
</section>
</section>
```

### 独立图注

```html
<section style="margin:0 0 39px;">
<section style="padding:10px 14px;border-top:1px solid #D4E1DD;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">画面解释</span></p><h3 style="margin:0;color:#375C62;font-size:18px;line-height:1.45;font-weight:700;text-align:center;margin:5px 0;"><span leaf="">照片说明占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;text-align:center;"><span leaf="">用</span><span leaf="" style="font-weight:700;">镜头所见</span><span leaf="">说明照片已经提供的事实。</span></p>
</section>
</section>
```

### 场景连拍页

```html
<section style="margin:0 0 39px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="560" height="190" alt="连续画幅" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.9;color:#375C62;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">同一场景的另一瞬</span></p>
</section><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;text-align:center;margin-top:7px;"><span leaf="">在</span><span leaf="" style="font-weight:700;">相邻画面</span><span leaf="">之间保持观看顺序。</span></p>
</section>
```

### 观感短记

```html
<section style="margin:0 0 39px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;letter-spacing:0.05em;"><span leaf="">看见</span></p><h3 style="margin:0;color:#375C62;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">关于位置的短记</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;"><span leaf="">标出</span><span leaf="" style="font-weight:700;">观察者视角</span><span leaf="">，留出空白给读者。</span></p>
</section>
</section>
```

### 光线小段

```html
<section style="margin:0 0 39px;">
<section style="padding:10px 14px;border-top:1px solid #D4E1DD;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">光线</span></p><h3 style="margin:0;color:#375C62;font-size:18px;line-height:1.45;font-weight:700;text-align:center;margin:5px 0;"><span leaf="">来自哪边的亮处</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;text-align:center;"><span leaf="">说清</span><span leaf="" style="background-color:#DCEAE6;color:#2D3838;font-weight:700;padding:1px 4px;border-radius:3px;">光亮与阴影的方向</span><span leaf="">。</span></p>
</section>
</section>
```

### 章节图版

```html
<section style="margin:0 0 39px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="560" height="190" alt="图像转场" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.9;color:#375C62;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">下一组图的主画幅</span></p>
</section><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;text-align:center;margin-top:7px;"><span leaf="">以</span><span leaf="" style="background-color:#DCEAE6;color:#2D3838;font-weight:700;padding:1px 4px;border-radius:3px;">新观察对象</span><span leaf="">开启第二轮观看。</span></p>
</section>
```

### 图序索引

```html
<section style="margin:0 0 39px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #D4E1DD;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;letter-spacing:0.05em;"><span leaf="">阅读路径</span></p><h3 style="margin:0;color:#375C62;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">先看全景再看局部</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;"><span leaf="">列出</span><span leaf="" style="background-color:#DCEAE6;color:#2D3838;font-weight:700;padding:1px 4px;border-radius:3px;">图组次序</span><span leaf="">。</span></p>
</section>
</section>
```

### 局部放大标记

```html
<section style="margin:0 0 39px;">
<section style="padding:10px 14px;border-top:1px solid #D4E1DD;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">细节</span></p><h3 style="margin:0;color:#375C62;font-size:18px;line-height:1.45;font-weight:700;text-align:center;margin:5px 0;"><span leaf="">局部题记占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;text-align:center;"><span leaf="">保留</span><span leaf="" style="background-color:#DCEAE6;color:#2D3838;font-weight:700;padding:1px 4px;border-radius:3px;">细部特征</span><span leaf="">和原画面的关系。</span></p>
</section>
</section>
```

### 无图过渡

```html
<section style="margin:0 0 39px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;letter-spacing:0.05em;"><span leaf="">图间小记</span></p><h3 style="margin:0;color:#375C62;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">图与图之间</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;"><span leaf="">在</span><span leaf="" style="font-weight:700;">两段观看之间</span><span leaf="">给出一次停顿。</span></p>
</section>
</section>
```

### 拍摄条件注

```html
<section style="margin:0 0 39px;">
<section style="padding:10px 14px;border-top:1px solid #D4E1DD;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">条件</span></p><h3 style="margin:0;color:#375C62;font-size:18px;line-height:1.45;font-weight:700;text-align:center;margin:5px 0;"><span leaf="">图像的观察限制</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;text-align:center;"><span leaf="">说明</span><span leaf="" style="background-color:#DCEAE6;color:#2D3838;font-weight:700;padding:1px 4px;border-radius:3px;">光线或距离</span><span leaf="">对观察的影响。</span></p>
</section>
</section>
```

### 色阶并列

```html
<section style="margin:0 0 39px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #D4E1DD;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;letter-spacing:0.05em;"><span leaf="">对照</span></p><h3 style="margin:0;color:#375C62;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">两个画面的色阶</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;"><span leaf="">根据</span><span leaf="" style="background-color:#DCEAE6;color:#2D3838;font-weight:700;padding:1px 4px;border-radius:3px;">同一观察范围</span><span leaf="">做比较。</span></p>
</section>
</section>
```

### 片段引用

```html
<section style="margin:0 0 39px;">
<section style="padding:10px 14px;border-top:1px solid #D4E1DD;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">引语</span></p><h3 style="margin:0;color:#375C62;font-size:18px;line-height:1.45;font-weight:700;text-align:center;margin:5px 0;"><span leaf="">图像相关引语</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;text-align:center;"><span leaf="">保持</span><span leaf="" style="background-color:#DCEAE6;color:#2D3838;font-weight:700;padding:1px 4px;border-radius:3px;">引语上下文</span><span leaf="">与作者信息。</span></p>
</section>
</section>
```

### 听觉短注

```html
<section style="margin:0 0 39px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;letter-spacing:0.05em;"><span leaf="">现场文字</span></p><h3 style="margin:0;color:#375C62;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">画外的声音</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;"><span leaf="">把</span><span leaf="" style="font-weight:700;">画面以外感受</span><span leaf="">与事实区分。</span></p>
</section>
</section>
```

### 复看问句

```html
<section style="margin:0 0 39px;">
<section style="padding:10px 14px;border-top:1px solid #D4E1DD;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">提问</span></p><h3 style="margin:0;color:#375C62;font-size:18px;line-height:1.45;font-weight:700;text-align:center;margin:5px 0;"><span leaf="">看完第二组图再问</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;text-align:center;"><span leaf="">问问自己</span><span leaf="" style="font-weight:700;">视线在哪里停下</span><span leaf="">。</span></p>
</section>
</section>
```

### 尾图留页

```html
<section style="margin:0 0 39px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="560" height="190" alt="最后一个画框" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.9;color:#375C62;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">收尾帧占位</span></p>
</section><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;text-align:center;margin-top:7px;"><span leaf="">为</span><span leaf="" style="background-color:#DCEAE6;color:#2D3838;font-weight:700;padding:1px 4px;border-radius:3px;">安静的收束</span><span leaf="">留出画面。</span></p>
</section>
```

### 观后记

```html
<section style="margin:0 0 39px;">
<section style="padding:14px;background-color:#EEF4F2;border-radius:2px;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;letter-spacing:0.05em;"><span leaf="">署名</span></p><h3 style="margin:0;color:#375C62;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">观察者说明</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;"><span leaf="">用</span><span leaf="" style="font-weight:700;">观察位置</span><span leaf="">补充署名。</span></p>
</section>
</section>
```

### 观察图版

```html
<section style="margin:0 0 39px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="470" height="220" alt="观察占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.9;color:#375C62;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">观察图注占位</span></p>
</section>
</section>
```

### 图目对照表

```html
<section style="margin:0 0 39px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th scope="col" style="border-bottom:1px solid #D4E1DD;padding:8px 7px;text-align:left;background-color:#EEF4F2;color:#375C62;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">画幅</span></th><th scope="col" style="border-bottom:1px solid #D4E1DD;padding:8px 7px;text-align:left;background-color:#EEF4F2;color:#375C62;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">视角</span></th><th scope="col" style="border-bottom:1px solid #D4E1DD;padding:8px 7px;text-align:left;background-color:#EEF4F2;color:#375C62;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">条件</span></th></tr></thead><tbody><tr><td style="border-bottom:1px solid #D4E1DD;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2D3838;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">图甲</span></td><td style="border-bottom:1px solid #D4E1DD;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2D3838;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">近处</span></td><td style="border-bottom:1px solid #D4E1DD;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2D3838;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">侧光</span></td></tr><tr><td style="border-bottom:1px solid #D4E1DD;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2D3838;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">图乙</span></td><td style="border-bottom:1px solid #D4E1DD;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2D3838;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">远处</span></td><td style="border-bottom:1px solid #D4E1DD;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2D3838;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">散射光</span></td></tr></tbody></table>
</section>
```

### 图目元数据

```html
<section style="margin:0 0 39px;">
<section style="padding:12px 13px;border-left:2px solid #735949;border-radius:2px;background-color:#375C62;">
<p style="margin:0;font-size:13px;line-height:1.9;color:#FFFFFF;font-weight:650;margin-bottom:7px;"><span leaf="">图目元数据</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">frame = {"view": "near"}</span></p>
</section>
</section>
```

### 图像清单

```html
<section style="margin:0 0 39px;">
<section style="padding:12px 13px;border-left:2px solid #735949;border-radius:2px;background-color:#EEF4F2;">
<p style="margin:0;font-size:13px;line-height:1.9;color:#2D3838;font-weight:650;margin-bottom:7px;"><span leaf="">图像清单</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#2D3838;overflow-wrap:break-word;">sequence: ["wide", "detail"]</span></p>
</section>
</section>
```

### 引用来源页

```html
<section style="margin:0 0 39px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #D4E1DD;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;letter-spacing:0.05em;"><span leaf="">资料</span></p><h3 style="margin:0;color:#375C62;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">图像和文字参考</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;"><span leaf="">列出</span><span leaf="" style="background-color:#DCEAE6;color:#2D3838;font-weight:700;padding:1px 4px;border-radius:3px;">确实使用的出处</span><span leaf="">。</span></p>
</section>
</section>
```

### 图注改写对照

```html
<section style="margin:0 0 39px;">
<section style="padding:10px 14px;border-top:1px solid #D4E1DD;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">修订</span></p><h3 style="margin:0;color:#375C62;font-size:18px;line-height:1.45;font-weight:700;text-align:center;margin:5px 0;"><span leaf="">更短的说明</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;text-align:center;"><span leaf="">留下</span><span leaf="" style="font-weight:700;">照片自行提供不了的信息</span><span leaf="">。</span></p>
</section>
</section>
```

### 尾页作者注

```html
<section style="margin:0 0 39px;">
<section style="padding:10px 14px;border-top:1px solid #D4E1DD;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#375C62;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">署名</span></p><h3 style="margin:0;color:#375C62;font-size:18px;line-height:1.45;font-weight:700;text-align:center;margin:5px 0;"><span leaf="">摄影与文字占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D3838;font-weight:400;text-align:center;"><span leaf="">署上</span><span leaf="" style="background-color:#DCEAE6;color:#2D3838;font-weight:700;padding:1px 4px;border-radius:3px;">实际整理者</span><span leaf="">。</span></p>
</section>
</section>
```

## 3. 文章骨架

统一使用[图记共享骨架与文章配方](theme-photo-notes.md)。

## 4. 文章类型 → 组件配方

统一使用[图记共享骨架与文章配方](theme-photo-notes.md)。

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 文章标题 / front matter title | 开场图版 |
| 二级或三级标题 | 用「观感短记」的左对齐小标题。标题与原图成组时可用「章节图版」。 |
| 普通段落 | 观感短记 |
| 正文引用 / 引言 | 片段引用 |
| 加粗、关键词下划线、关键词高亮 | 两种关键词强调。按语义保留原作者的强调 |
| 代码围栏 | 原稿是多行代码或命令时用「图目元数据」。逐行保留原代码。 |
| 行内代码 | 同段使用主题等宽 leaf，沿用段落字号和原字符。 |
| 图片 / GIF / 图注 | 按原位置用「开场图版」「章节图版」或「尾图留页」，已有图注时可用「独立图注」。 |
| 表格 | 图目对照表 |
| 无序 / 有序 / 勾选列表 | 按第四节配方选条目区，保留原顺序、缩进和完成状态 |
| 分隔线 / 引导标签 | 章节图版的风格，保持章节之间留白 |
| 链接或参考材料 | 保留来源名称和与原稿的对应关系，按排版规范处理链接 |
| 作者、来源与结尾 | 章节图版 |
