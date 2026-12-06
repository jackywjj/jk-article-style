# 图记 · 叶光

图先于文。用白底、深绿标题、居中图注和图间留白串起从全景到局部的观看顺序。适用于自然观察、摄影图文与户外随笔。

[确认样稿](../article-style-demo/leaflight-photo-notes.html) · [一键复制](../article-style-demo/leaflight-photo-notes-copy.html) · [48 个区块样张](../article-style-demo/theme-previews/theme-leaflight-photo-notes.html)

按[图记共享骨架](theme-photo-notes.md)选型，本页提供叶光配色的组件和样式。

## 1. 设计变量速查表

| 项目 | 值 | 用途 |
| --- | --- | --- |
| 主色 | `#054204` | 主标题、小标题、引文 |
| 浅底 | `#F7FBEE` | 浅色信息卡 |
| 点睛色 | `#79B425` | 双色短线亮绿段 |
| 原图浅叶绿 | `#C0DE7B` | 双色短线浅绿段 |
| 原图叶面绿 | `#1D6517` | 眉题、图注和来源 |
| 原图天蓝 | `#55A6C3` | 引文侧线 |
| 引文浅底 | `#E4F1F5` | 引文容器 |
| 关键词浅底 | `#E5F1C8` | 单篇唯一的关键词底色，文字用 `#25342A` |
| 正文色 | `#25342A` | 白底正文、普通粗体 |
| 分隔线 | `#D0DFCE` | 题头下缘与尾部署名 |
| 页面底色 | `#FFFFFF` | 白色版心 |
| 字体栈 | `-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif` | 系统黑体 |
| 正文 | `17px / 1.9`，字距 `0.5px` | 左对齐 |
| 标题和图注 | 标题 `24px / 700`，小标题 `20px / 700`，图注 `13px` | 主标题和图注居中，小标题左对齐 |
| 版心与内距 | `677px / 22px 20px 28px` | 桌面上限，手机端同序收缩 |
| 圆角与特效 | `2px`，无阴影和渐变 | 图版、引文和关键词 |

浅色由主色系混白，墨绿正文降低饱和度。开场图版、居中图注与尾图保持单列，双色短线与浅蓝引文提示阅读转场。

## 2. 组件 HTML

把占位文字换成原稿，保留已知图源和图文顺序。缺少可选材料时省略对应组件。图片区使用原稿图片地址、宽高和替代文字。

### 两种关键词强调

```html
<span leaf="" style="background-color:#E5F1C8;color:#25342A;font-weight:700;padding:1px 4px;border-radius:2px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 开场图版

首图放在主标题之前，图注紧接画幅。用实际原图宽高和替代文字。

```html
<section style="margin:0 0 27px;">
  <span leaf=""><img src="{{图片地址}}" width="{{原图宽}}" height="{{原图高}}" alt="{{替代文字}}" style="display:block;max-width:100%;height:auto;margin:0 auto;border-radius:2px;"></span>
  <p style="margin:7px 0 0;font-size:13px;line-height:1.6;color:#1D6517;text-align:center;"><span leaf="">{{开场图注}}</span></p>
</section>
```

### 短题地图

主标题居中。栏目与单句导读按原稿保留，缺少时省略对应段落。双色短线置于题头末尾。

```html
<section style="margin:0 0 35px;padding:16px 10px 21px;border-bottom:1px solid #D0DFCE;text-align:center;">
  <p style="margin:0 0 10px;font-size:13px;line-height:1.55;color:#1D6517;font-weight:650;letter-spacing:0.10em;"><span leaf="">{{栏目名}}</span></p>
  <h1 style="margin:0 0 9px;color:#054204;font-size:24px;line-height:1.45;font-weight:700;letter-spacing:0.08em;"><span leaf="">{{文章标题}}</span></h1>
  <p style="margin:0;font-size:17px;line-height:1.9;"><span leaf="">{{单句导读}}</span></p>
  <section style="width:27px;height:3px;margin:14px auto 0;border-left:13px solid #C0DE7B;background-color:#79B425;font-size:0;line-height:0;"><span leaf=""><br></span></section>
</section>
```

### 独立图注

紧随对应画幅。按原稿保留图号、出处或署名。

```html
<p style="margin:7px 0 0;font-size:13px;line-height:1.6;color:#1D6517;text-align:center;"><span leaf="">{{图注}}</span></p>
```

### 场景连拍页

```html
<section style="margin:0 0 39px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="560" height="190" alt="连续画幅" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.9;color:#1D6517;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">同一场景的另一瞬</span></p>
</section><p style="margin:0;font-size:17px;line-height:1.9;color:#25342A;font-weight:400;text-align:center;margin-top:7px;"><span leaf="">在</span><span leaf="" style="font-weight:700;">相邻画面</span><span leaf="">之间保持观看顺序。</span></p>
</section>
```

### 观感短记

小标题独立一行。正文保持左对齐，浅底留给影响理解的短语。

```html
<section style="margin:0 0 24px;">
  <h2 style="margin:0 0 8px;color:#054204;font-size:20px;line-height:1.5;font-weight:700;"><span leaf="">{{小标题}}</span></h2>
  <p style="margin:0;font-size:17px;line-height:1.9;"><span leaf="">{{正文前段}}</span><span leaf="" style="background-color:#E5F1C8;color:#25342A;font-weight:700;padding:1px 4px;border-radius:2px;">{{重点短语}}</span><span leaf="">{{正文后段}}</span></p>
</section>
```

### 光线小段

```html
<section style="margin:0 0 39px;">
<section style="padding:10px 14px;border-top:1px solid #D0DFCE;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#1D6517;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">光线</span></p><h3 style="margin:0;color:#054204;font-size:18px;line-height:1.45;font-weight:700;text-align:center;margin:5px 0;"><span leaf="">来自哪边的亮处</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#25342A;font-weight:400;text-align:center;"><span leaf="">说清</span><span leaf="" style="background-color:#E5F1C8;color:#25342A;font-weight:700;padding:1px 4px;border-radius:2px;">光亮与阴影的方向</span><span leaf="">。</span></p>
</section>
</section>
```

### 章节图版

分章时按原稿顺序呈现全景、局部或相邻画幅。

```html
<section style="margin:0 0 30px;">
  <span leaf=""><img src="{{图片地址}}" width="{{原图宽}}" height="{{原图高}}" alt="{{替代文字}}" style="display:block;max-width:100%;height:auto;margin:0 auto;border-radius:2px;"></span>
  <p style="margin:7px 0 0;font-size:13px;line-height:1.6;color:#1D6517;text-align:center;"><span leaf="">{{图注}}</span></p>
</section>
```

### 图序索引

```html
<section style="margin:0 0 39px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #D0DFCE;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#1D6517;font-weight:650;letter-spacing:0.05em;"><span leaf="">阅读路径</span></p><h3 style="margin:0;color:#054204;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">先看全景再看局部</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#25342A;font-weight:400;"><span leaf="">列出</span><span leaf="" style="background-color:#E5F1C8;color:#25342A;font-weight:700;padding:1px 4px;border-radius:2px;">图组次序</span><span leaf="">。</span></p>
</section>
</section>
```

### 局部放大标记

```html
<section style="margin:0 0 39px;">
<section style="padding:10px 14px;border-top:1px solid #D0DFCE;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#1D6517;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">细节</span></p><h3 style="margin:0;color:#054204;font-size:18px;line-height:1.45;font-weight:700;text-align:center;margin:5px 0;"><span leaf="">局部题记占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#25342A;font-weight:400;text-align:center;"><span leaf="">保留</span><span leaf="" style="background-color:#E5F1C8;color:#25342A;font-weight:700;padding:1px 4px;border-radius:2px;">细部特征</span><span leaf="">和原画面的关系。</span></p>
</section>
</section>
```

### 无图过渡

```html
<section style="margin:0 0 39px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#1D6517;font-weight:650;letter-spacing:0.05em;"><span leaf="">图间小记</span></p><h3 style="margin:0;color:#054204;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">图与图之间</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#25342A;font-weight:400;"><span leaf="">在</span><span leaf="" style="font-weight:700;">两段观看之间</span><span leaf="">给出一次停顿。</span></p>
</section>
</section>
```

### 拍摄条件注

```html
<section style="margin:0 0 39px;">
<section style="padding:10px 14px;border-top:1px solid #D0DFCE;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#1D6517;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">条件</span></p><h3 style="margin:0;color:#054204;font-size:18px;line-height:1.45;font-weight:700;text-align:center;margin:5px 0;"><span leaf="">图像的观察限制</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#25342A;font-weight:400;text-align:center;"><span leaf="">说明</span><span leaf="" style="background-color:#E5F1C8;color:#25342A;font-weight:700;padding:1px 4px;border-radius:2px;">光线或距离</span><span leaf="">对观察的影响。</span></p>
</section>
</section>
```

### 色阶并列

```html
<section style="margin:0 0 39px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #D0DFCE;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#1D6517;font-weight:650;letter-spacing:0.05em;"><span leaf="">对照</span></p><h3 style="margin:0;color:#054204;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">两个画面的色阶</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#25342A;font-weight:400;"><span leaf="">根据</span><span leaf="" style="background-color:#E5F1C8;color:#25342A;font-weight:700;padding:1px 4px;border-radius:2px;">同一观察范围</span><span leaf="">做比较。</span></p>
</section>
</section>
```

### 片段引用

浅天蓝背景配天蓝侧线。保留原文及其署名，省略来源不明的题签。

```html
<section style="margin:0 0 34px;padding:15px 16px;background-color:#E4F1F5;border-left:3px solid #55A6C3;border-radius:2px;text-align:center;">
  <p style="margin:0 0 4px;font-size:13px;line-height:1.55;color:#1D6517;font-weight:650;letter-spacing:0.08em;"><span leaf="">{{引文题签或署名}}</span></p>
  <p style="margin:0;color:#054204;font-size:17px;line-height:1.9;"><span leaf="">{{原文摘句}}</span></p>
</section>
```

### 听觉短注

```html
<section style="margin:0 0 39px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#1D6517;font-weight:650;letter-spacing:0.05em;"><span leaf="">现场文字</span></p><h3 style="margin:0;color:#054204;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">画外的声音</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#25342A;font-weight:400;"><span leaf="">把</span><span leaf="" style="font-weight:700;">画面以外感受</span><span leaf="">与事实区分。</span></p>
</section>
</section>
```

### 复看问句

```html
<section style="margin:0 0 39px;">
<section style="padding:10px 14px;border-top:1px solid #D0DFCE;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#1D6517;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">提问</span></p><h3 style="margin:0;color:#054204;font-size:18px;line-height:1.45;font-weight:700;text-align:center;margin:5px 0;"><span leaf="">看完第二组图再问</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#25342A;font-weight:400;text-align:center;"><span leaf="">问问自己</span><span leaf="" style="font-weight:700;">视线在哪里停下</span><span leaf="">。</span></p>
</section>
</section>
```

### 尾图留页

可在最后一张图之前放结尾小标题和收束段；没有收束段时仅保留图和图注。

```html
<section style="margin:0 0 25px;">
  <h2 style="margin:0 0 8px;color:#054204;font-size:20px;line-height:1.5;font-weight:700;"><span leaf="">{{结尾小标题}}</span></h2>
  <p style="margin:0 0 16px;font-size:17px;line-height:1.9;"><span leaf="">{{收束段前文}}</span><span leaf="" style="font-weight:700;">{{普通重点}}</span><span leaf="">{{收束段后文}}</span></p>
  <span leaf=""><img src="{{图片地址}}" width="{{原图宽}}" height="{{原图高}}" alt="{{替代文字}}" style="display:block;max-width:100%;height:auto;margin:0 auto;border-radius:2px;"></span>
  <p style="margin:7px 0 0;font-size:13px;line-height:1.6;color:#1D6517;text-align:center;"><span leaf="">{{尾图图注}}</span></p>
</section>
```

### 观后记

```html
<section style="margin:0 0 39px;">
<section style="padding:14px;background-color:#F7FBEE;border-radius:2px;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#1D6517;font-weight:650;letter-spacing:0.05em;"><span leaf="">署名</span></p><h3 style="margin:0;color:#054204;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">观察者说明</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#25342A;font-weight:400;"><span leaf="">用</span><span leaf="" style="font-weight:700;">观察位置</span><span leaf="">补充署名。</span></p>
</section>
</section>
```

### 观察图版

```html
<section style="margin:0 0 39px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="470" height="220" alt="观察占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.9;color:#1D6517;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">观察图注占位</span></p>
</section>
</section>
```

### 图目对照表

```html
<section style="margin:0 0 39px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th scope="col" style="border-bottom:1px solid #D0DFCE;padding:8px 7px;text-align:left;background-color:#F7FBEE;color:#054204;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">画幅</span></th><th scope="col" style="border-bottom:1px solid #D0DFCE;padding:8px 7px;text-align:left;background-color:#F7FBEE;color:#054204;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">视角</span></th><th scope="col" style="border-bottom:1px solid #D0DFCE;padding:8px 7px;text-align:left;background-color:#F7FBEE;color:#054204;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">条件</span></th></tr></thead><tbody><tr><td style="border-bottom:1px solid #D0DFCE;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#25342A;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">图甲</span></td><td style="border-bottom:1px solid #D0DFCE;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#25342A;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">近处</span></td><td style="border-bottom:1px solid #D0DFCE;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#25342A;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">侧光</span></td></tr><tr><td style="border-bottom:1px solid #D0DFCE;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#25342A;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">图乙</span></td><td style="border-bottom:1px solid #D0DFCE;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#25342A;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">远处</span></td><td style="border-bottom:1px solid #D0DFCE;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#25342A;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">散射光</span></td></tr></tbody></table>
</section>
```

### 图目元数据

```html
<section style="margin:0 0 39px;">
<section style="padding:12px 13px;border-left:2px solid #55A6C3;border-radius:2px;background-color:#054204;">
<p style="margin:0;font-size:13px;line-height:1.9;color:#FFFFFF;font-weight:650;margin-bottom:7px;"><span leaf="">图目元数据</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">frame = {"view": "near"}</span></p>
</section>
</section>
```

### 图像清单

```html
<section style="margin:0 0 39px;">
<section style="padding:12px 13px;border-left:2px solid #55A6C3;border-radius:2px;background-color:#F7FBEE;">
<p style="margin:0;font-size:13px;line-height:1.9;color:#25342A;font-weight:650;margin-bottom:7px;"><span leaf="">图像清单</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#25342A;overflow-wrap:break-word;">sequence: ["wide", "detail"]</span></p>
</section>
</section>
```

### 引用来源页

```html
<section style="margin:0 0 39px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #D0DFCE;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#1D6517;font-weight:650;letter-spacing:0.05em;"><span leaf="">资料</span></p><h3 style="margin:0;color:#054204;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">图像和文字参考</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#25342A;font-weight:400;"><span leaf="">列出</span><span leaf="" style="background-color:#E5F1C8;color:#25342A;font-weight:700;padding:1px 4px;border-radius:2px;">确实使用的出处</span><span leaf="">。</span></p>
</section>
</section>
```

### 尾页作者注

署名或图源置于尾图之后，居中单列。

```html
<section style="margin:0 0 38px;padding:10px 0;border-top:1px solid #D0DFCE;text-align:center;">
  <p style="margin:0;font-size:13px;line-height:1.65;color:#1D6517;"><span leaf="">{{摄影、文字或来源}}</span></p>
</section>
```

## 3. 文章骨架

统一使用[图记共享骨架与文章配方](theme-photo-notes.md)。

## 4. 文章类型 → 组件配方

统一使用[图记共享骨架与文章配方](theme-photo-notes.md)。

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 主标题与导读 | 短题地图 |
| 二级或三级标题 | 观感短记中的左对齐小标题 |
| 普通正文 | 观感短记中的 17px 段落 |
| 引用 | 片段引用，保留原来的署名与位置 |
| 加粗、关键词高亮 | 关键词浅底或纯粗体，整篇统一使用一个浅底色 |
| 代码围栏 | 原稿是多行代码或命令时用「图目元数据」。逐行保留原代码。 |
| 行内代码 | 同段使用主题等宽 leaf，沿用段落字号和原字符。 |
| 图片及图注 | 开场图版、章节图版、独立图注或尾图留页 |
| 表格 | 图目对照表，保留表头、单位和行序 |
| 有序、无序或勾选列表 | 图序索引或逐条段落，保留原顺序和状态 |
| 分隔线与题签 | 使用原稿需要的留白、双色短线或细分隔线 |
| 链接与参考资料 | 引用来源页，保留来源名称并按项目规范处理链接 |
| 作者与摄影署名 | 尾页作者注 |
