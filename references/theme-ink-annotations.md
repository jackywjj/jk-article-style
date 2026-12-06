# 墨笺小集

以原文、训释、旁批与出处组织文本细读。适用于诗文导读、展品题记、文献释读。

[查看全部 48 个样张](../article-style-demo/theme-previews/theme-ink-annotations.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#2F463A` |
| 浅底 | `#F6F0DF` |
| 点睛色 | `#9D442A` |
| 正文色 | `#282C23` |
| 分隔线 | `#DDD4BE` |
| 页面底色 | `#FFFFFF` |
| 反白色 | `#FFFFFF` |
| 关键词浅底 | `#EDE1C5` |
| 浅底关键词文字 | `#282C23` |
| 字体栈 | `Kaiti SC,STKaiti,KaiTi,'Songti SC',serif` |
| 正文 | `17px / 1.9` |
| 版心与内距 | `677px / 22px 20px 16px` |
| 常规圆角 | `0px` |
| 字距 | `0.5px` |

## 2. 组件 HTML

示例用来确认阅读层级。按来稿替换示例文字、数据和图片地址，保留内联布局与 leaf；没有的栏目按配方省略。组件顺序以第三、四节为准。

### 两种关键词强调

浅底只给决定读者理解或操作的重点。其他要点可用纯粗体，沿用所在段落文字色。

```html
<span leaf="" style="background-color:#EDE1C5;color:#282C23;font-weight:700;padding:1px 4px;border-radius:3px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 笺首题签

```html
<section style="margin:0 0 31px;">
<section style="padding:16px;background-color:#F6F0DF;border-top:1px solid #2F463A;border-bottom:1px solid #2F463A;">
<p style="margin:0;font-size:13px;line-height:1.9;color:#282C23;font-weight:400;text-align:center;margin-bottom:8px;"><span leaf="" style="display:inline-block;padding:4px 6px;border:1px solid #9D442A;color:#9D442A;">读札</span></p><h2 style="margin:0;color:#2F463A;font-size:24px;line-height:1.45;font-weight:700;text-align:center;"><span leaf="">短题占位</span></h2><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;text-align:center;margin-top:8px;"><span leaf="">先选一处</span><span leaf="" style="font-weight:700;">原文</span><span leaf="">作为本页的阅读起点。</span></p>
</section>
</section>
```

### 原句初读

```html
<section style="margin:0 0 31px;">
<section style="padding:13px 11px;background-color:#F6F0DF;border-left:3px solid #2F463A;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#2F463A;font-weight:650;letter-spacing:0.05em;"><span leaf="">原句</span></p><h3 style="margin:0;color:#2F463A;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">原文句读占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">用</span><span leaf="" style="background-color:#EDE1C5;color:#282C23;font-weight:700;padding:1px 4px;border-radius:3px;">本次讨论的原句</span><span leaf="">确定注释对象。</span></p>
</section>
</section>
```

### 一字一释

```html
<section style="margin:0 0 31px;">
<section style="margin-left:16px;padding:8px 0 8px 10px;border-left:1px solid #DDD4BE;">
<p style="margin:0;font-size:13px;line-height:1.9;color:#9D442A;font-weight:400;"><span leaf="">训释</span></p><h3 style="margin:0;color:#2F463A;font-size:18px;line-height:1.45;font-weight:700;margin:3px 0;"><span leaf="">字词解释占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">交代</span><span leaf="" style="background-color:#EDE1C5;color:#282C23;font-weight:700;padding:1px 4px;border-radius:3px;">词义根据</span><span leaf="">以及在这一句里的用法。</span></p>
</section>
</section>
```

### 句读旁批

```html
<section style="margin:0 0 31px;">
<section style="margin-left:16px;padding:8px 0 8px 10px;border-left:1px solid #DDD4BE;">
<p style="margin:0;font-size:13px;line-height:1.9;color:#9D442A;font-weight:400;"><span leaf="">旁批</span></p><h3 style="margin:0;color:#2F463A;font-size:18px;line-height:1.45;font-weight:700;margin:3px 0;"><span leaf="">句读差异占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">把</span><span leaf="" style="font-weight:700;">断句位置</span><span leaf="">放在读者一眼可见的位置。</span></p>
</section>
</section>
```

### 五则札记索引

```html
<section style="margin:0 0 31px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DDD4BE;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#2F463A;font-weight:650;letter-spacing:0.05em;"><span leaf="">卷内索引</span></p><h3 style="margin:0;color:#2F463A;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">原文、训释、互证</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">以</span><span leaf="" style="background-color:#EDE1C5;color:#282C23;font-weight:700;padding:1px 4px;border-radius:3px;">札记章次</span><span leaf="">串联阅读线索。</span></p>
</section>
</section>
```

### 书写缘由

```html
<section style="margin:0 0 31px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#2F463A;font-weight:650;letter-spacing:0.05em;"><span leaf="">缘起</span></p><h3 style="margin:0;color:#2F463A;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">从哪一句开始</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">先讲</span><span leaf="" style="font-weight:700;">阅读动机</span><span leaf="">，再进入底本文句。</span></p>
</section>
</section>
```

### 引文主札

```html
<section style="margin:0 0 31px;">
<section style="padding:13px 11px;background-color:#F6F0DF;border-left:3px solid #2F463A;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#2F463A;font-weight:650;letter-spacing:0.05em;"><span leaf="">原文</span></p><h3 style="margin:0;color:#2F463A;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">引语专页占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">留存</span><span leaf="" style="background-color:#EDE1C5;color:#282C23;font-weight:700;padding:1px 4px;border-radius:3px;">原句次序</span><span leaf="">及相关出处。</span></p>
</section>
</section>
```

### 异文说明

```html
<section style="margin:0 0 31px;">
<section style="margin-left:16px;padding:8px 0 8px 10px;border-left:1px solid #DDD4BE;">
<p style="margin:0;font-size:13px;line-height:1.9;color:#9D442A;font-weight:400;"><span leaf="">异文</span></p><h3 style="margin:0;color:#2F463A;font-size:18px;line-height:1.45;font-weight:700;margin:3px 0;"><span leaf="">底本间的差别</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">解释</span><span leaf="" style="font-weight:700;">字词差异</span><span leaf="">怎样影响句意。</span></p>
</section>
</section>
```

### 文体辨读

```html
<section style="margin:0 0 31px;">
<section style="margin-left:16px;padding:8px 0 8px 10px;border-left:1px solid #DDD4BE;">
<p style="margin:0;font-size:13px;line-height:1.9;color:#9D442A;font-weight:400;"><span leaf="">体例</span></p><h3 style="margin:0;color:#2F463A;font-size:18px;line-height:1.45;font-weight:700;margin:3px 0;"><span leaf="">体例说明占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">区分</span><span leaf="" style="background-color:#EDE1C5;color:#282C23;font-weight:700;padding:1px 4px;border-radius:3px;">原文体式</span><span leaf="">和近代解释。</span></p>
</section>
</section>
```

### 旧注摘引

```html
<section style="margin:0 0 31px;">
<section style="padding:13px 11px;background-color:#F6F0DF;border-left:3px solid #2F463A;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#2F463A;font-weight:650;letter-spacing:0.05em;"><span leaf="">旧注</span></p><h3 style="margin:0;color:#2F463A;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">旧注题名占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">引述</span><span leaf="" style="font-weight:700;">旧注的解释</span><span leaf="">并标明出处。</span></p>
</section>
</section>
```

### 注释限定

```html
<section style="margin:0 0 31px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DDD4BE;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#2F463A;font-weight:650;letter-spacing:0.05em;"><span leaf="">边界</span></p><h3 style="margin:0;color:#2F463A;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">解释何处有疑</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">点出</span><span leaf="" style="background-color:#EDE1C5;color:#282C23;font-weight:700;padding:1px 4px;border-radius:3px;">材料不足的字句</span><span leaf="">。</span></p>
</section>
</section>
```

### 读音附记

```html
<section style="margin:0 0 31px;">
<section style="margin-left:16px;padding:8px 0 8px 10px;border-left:1px solid #DDD4BE;">
<p style="margin:0;font-size:13px;line-height:1.9;color:#9D442A;font-weight:400;"><span leaf="">音注</span></p><h3 style="margin:0;color:#2F463A;font-size:18px;line-height:1.45;font-weight:700;margin:3px 0;"><span leaf="">音值提示占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">说明</span><span leaf="" style="background-color:#EDE1C5;color:#282C23;font-weight:700;padding:1px 4px;border-radius:3px;">读音影响</span><span leaf="">。</span></p>
</section>
</section>
```

### 查阅清单

```html
<section style="margin:0 0 31px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DDD4BE;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#2F463A;font-weight:650;letter-spacing:0.05em;"><span leaf="">核读</span></p><h3 style="margin:0;color:#2F463A;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">需要看的底本</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">依次记录</span><span leaf="" style="font-weight:700;">初读底本</span><span leaf="">与对读材料。</span></p>
</section>
</section>
```

### 题跋单页

```html
<section style="margin:0 0 31px;">
<section style="padding:10px 0;border-bottom:1px solid #DDD4BE;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#2F463A;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">藏札</span></p><h3 style="margin:0;color:#2F463A;font-size:20px;line-height:1.45;font-weight:700;text-align:center;margin:4px 0;"><span leaf="">结语题跋占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;text-align:center;"><span leaf="">以</span><span leaf="" style="background-color:#EDE1C5;color:#282C23;font-weight:700;padding:1px 4px;border-radius:3px;">这个词落回全篇的读法</span><span leaf="">收束。</span></p>
</section>
</section>
```

### 原典出处

```html
<section style="margin:0 0 31px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#2F463A;font-weight:650;letter-spacing:0.05em;"><span leaf="">出处</span></p><h3 style="margin:0;color:#2F463A;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">篇题和版本占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">注明</span><span leaf="" style="background-color:#EDE1C5;color:#282C23;font-weight:700;padding:1px 4px;border-radius:3px;">篇名、卷次与页码</span><span leaf="">。</span></p>
</section>
</section>
```

### 题款图片注

```html
<section style="margin:0 0 31px;">
<section style="padding:13px 11px;background-color:#F6F0DF;border-left:3px solid #2F463A;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#2F463A;font-weight:650;letter-spacing:0.05em;"><span leaf="">图录</span></p><h3 style="margin:0;color:#2F463A;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">相关书影说明</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">说明</span><span leaf="" style="background-color:#EDE1C5;color:#282C23;font-weight:700;padding:1px 4px;border-radius:3px;">图像中标注的位置</span><span leaf="">。</span></p>
</section>
</section>
```

### 朱印小记

```html
<section style="margin:0 0 31px;">
<section style="padding:10px 0;border-bottom:1px solid #DDD4BE;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#2F463A;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">题记</span></p><h3 style="margin:0;color:#2F463A;font-size:20px;line-height:1.45;font-weight:700;text-align:center;margin:4px 0;"><span leaf="">篇末题签占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;text-align:center;"><span leaf="">收起</span><span leaf="" style="font-weight:700;">本札阅毕的提示</span><span leaf="">。</span></p>
</section>
</section>
```

### 署名笺页

```html
<section style="margin:0 0 31px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#2F463A;font-weight:650;letter-spacing:0.05em;"><span leaf="">撰写</span></p><h3 style="margin:0;color:#2F463A;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">整理者占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">写出</span><span leaf="" style="font-weight:700;">校读与整理分工</span><span leaf="">。</span></p>
</section>
</section>
```

### 存疑读法

```html
<section style="margin:0 0 31px;">
<section style="margin-left:16px;padding:8px 0 8px 10px;border-left:1px solid #DDD4BE;">
<p style="margin:0;font-size:13px;line-height:1.9;color:#9D442A;font-weight:400;"><span leaf="">存疑</span></p><h3 style="margin:0;color:#2F463A;font-size:18px;line-height:1.45;font-weight:700;margin:3px 0;"><span leaf="">一种尚待核对的读法</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">留出</span><span leaf="" style="font-weight:700;">参考材料待补位置</span><span leaf="">。</span></p>
</section>
</section>
```

### 题记图版

```html
<section style="margin:0 0 31px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="470" height="220" alt="题记占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.9;color:#2F463A;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">题记图注占位</span></p>
</section>
</section>
```

### 底本异文表

```html
<section style="margin:0 0 31px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th scope="col" style="border-bottom:1px solid #DDD4BE;padding:8px 7px;text-align:left;background-color:#F6F0DF;color:#2F463A;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">位置</span></th><th scope="col" style="border-bottom:1px solid #DDD4BE;padding:8px 7px;text-align:left;background-color:#F6F0DF;color:#2F463A;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">初本</span></th><th scope="col" style="border-bottom:1px solid #DDD4BE;padding:8px 7px;text-align:left;background-color:#F6F0DF;color:#2F463A;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">对读本</span></th></tr></thead><tbody><tr><td style="border-bottom:1px solid #DDD4BE;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#282C23;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">句首</span></td><td style="border-bottom:1px solid #DDD4BE;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#282C23;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">字甲</span></td><td style="border-bottom:1px solid #DDD4BE;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#282C23;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">字乙</span></td></tr><tr><td style="border-bottom:1px solid #DDD4BE;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#282C23;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">句尾</span></td><td style="border-bottom:1px solid #DDD4BE;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#282C23;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">词甲</span></td><td style="border-bottom:1px solid #DDD4BE;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#282C23;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">同初本</span></td></tr></tbody></table>
</section>
```

### 原文校读量

```html
<section style="margin:0 0 31px;">
<section>
<h3 style="margin:0;color:#2F463A;font-size:18px;line-height:1.45;font-weight:700;"><span leaf="">原文校读量</span></h3><section style="background-color:#DDD4BE;margin:5px 0;">
<section style="background-color:#9D442A;width:62%;height:5px;font-size:0;line-height:0;">
<span leaf=""><br></span>
</section>
</section><p style="margin:0;font-size:14px;line-height:1.9;color:#2F463A;font-weight:400;"><span leaf="">以已逐字核对的句数计。</span></p>
</section>
</section>
```

### 原文记录片

```html
<section style="margin:0 0 31px;">
<section style="padding:12px 13px;border-left:2px solid #9D442A;border-radius:0px;background-color:#2F463A;">
<p style="margin:0;font-size:13px;line-height:1.9;color:#FFFFFF;font-weight:650;margin-bottom:7px;"><span leaf="">原文记录片</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">entry = "line"</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">　　reviewed = True</span></p>
</section>
</section>
```

### 篇尾余札

```html
<section style="margin:0 0 31px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DDD4BE;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#2F463A;font-weight:650;letter-spacing:0.05em;"><span leaf="">续页</span></p><h3 style="margin:0;color:#2F463A;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">另一篇原文介绍</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#282C23;font-weight:400;"><span leaf="">保留</span><span leaf="" style="font-weight:700;">可继续查找的篇名</span><span leaf="">。</span></p>
</section>
</section>
```

## 3. 文章骨架

笺首题签 → 原句 → 一字一释与旁批 → 异文或旧注互证 → 题跋与出处。

逐句训释。楷体与宋体回退，细线、方印和内缩注释区分原句和新批注。版面围绕底本文句推进。 可见导读按来稿保留，通常随题头或第一组区块出现。使用对应的文章配方替换骨架中的占位段落，并安排可选区块。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:22px 20px 16px;background-color:#FFFFFF;color:#282C23;font-family:Kaiti SC,STKaiti,KaiTi,'Songti SC',serif;font-size:17px;line-height:1.9;letter-spacing:0.5px;overflow-wrap:break-word;">
  <p style="margin:0;"><span leaf="">文章区块占位</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 诗文导读 | 笺首题签、原句初读、一字一释、原典出处 | 读音附记、旧注摘引 |
| 文献释读 | 引文主札、句读旁批、异文说明、底本异文表 | 存疑读法、原文校读量 |
| 展品题记 | 书写缘由、题款图片注、题跋单页、署名笺页 | 朱印小记、篇尾余札 |

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 文章标题 / front matter title | 笺首题签 |
| 二级或三级标题 | 按墨笺主题的字级排原有章节。「笺首题签」用于有题签语义的篇首。 |
| 普通段落 | 用「书写缘由」的 17px 正文逐段排。待释读的底本文字单独用「原句初读」。 |
| 正文引用 / 引言 | 正文中的引文用「引文主札」或「旧注摘引」，保留出处。 |
| 加粗、关键词下划线、关键词高亮 | 两种关键词强调。按语义保留原作者的强调 |
| 代码围栏 | 原稿是多行代码或命令时用「原文记录片」。逐行保留原代码。 |
| 行内代码 | 同段使用主题等宽 leaf，沿用段落字号和原字符。 |
| 图片 / GIF / 图注 | 题记图版 |
| 表格 | 底本异文表 |
| 无序 / 有序 / 勾选列表 | 按第四节配方选条目区，保留原顺序、缩进和完成状态 |
| 分隔线 / 引导标签 | 笺首题签的风格，保持章节之间留白 |
| 链接或参考材料 | 保留来源名称和与原稿的对应关系，按排版规范处理链接 |
| 作者、来源与结尾 | 原典出处 |
