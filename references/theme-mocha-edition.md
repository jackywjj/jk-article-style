# 暖棕副刊

以场景、引语和页尾出处串起的低密度副刊。适用于书评、人物特写、人文随笔。

[查看全部 48 个样张](../article-style-demo/theme-previews/theme-mocha-edition.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#69483B` |
| 浅底 | `#FAF3EB` |
| 点睛色 | `#A84034` |
| 正文色 | `#29231F` |
| 分隔线 | `#E2D5CA` |
| 页面底色 | `#FFFFFF` |
| 反白色 | `#FFFFFF` |
| 关键词浅底 | `#EAD9CD` |
| 浅底关键词文字 | `#29231F` |
| 字体栈 | `'Songti SC',STSong,SimSun,serif` |
| 正文 | `17px / 1.9` |
| 版心与内距 | `677px / 22px 20px 16px` |
| 常规圆角 | `0` |
| 字距 | `0.5px` |

## 2. 组件 HTML

示例用来确认阅读层级。按来稿替换示例文字、数据和图片地址，保留内联布局与 leaf；没有的栏目按配方省略。组件顺序以第三、四节为准。

### 两种关键词强调

浅底只给决定读者理解或操作的重点。其他要点可用纯粗体，沿用所在段落文字色。

```html
<span leaf="" style="background-color:#EAD9CD;color:#29231F;font-weight:700;padding:1px 4px;border-radius:3px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 眉题刊头

```html
<section style="margin:0 0 30px;">
<section style="padding:20px 17px;background-color:#FAF3EB;border-top:3px solid #69483B;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#69483B;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">副刊·阅读</span></p><p style="margin:0;font-size:24px;line-height:1.45;color:#69483B;font-weight:700;margin-bottom:9px;"><span leaf="">主标题占位</span></p><section style="width:36px;height:2px;background-color:#A84034;font-size:0;line-height:0;margin-bottom:13px;">
<span leaf=""><br></span>
</section><p style="margin:0;font-size:17px;line-height:1.9;color:#29231F;font-weight:400;"><span leaf="">导语落在</span><span leaf="" style="font-weight:700;">故事切口</span><span leaf="">，其余信息留到正文展开。</span></p>
</section>
</section>
```

### 无图扉页

```html
<section style="margin:0 0 30px;">
<section style="padding:21px 0;border-bottom:1px solid #E2D5CA;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#69483B;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">长文扉页</span></p><p style="margin:0;font-size:24px;line-height:1.45;color:#69483B;font-weight:700;margin-bottom:9px;"><span leaf="">篇名与副标题占位</span></p><p style="margin:0;font-size:14px;line-height:1.9;color:#69483B;font-weight:400;"><span leaf="">作者署名　｜　专题栏目</span></p>
</section>
</section>
```

### 头图刊页

```html
<section style="margin:0 0 30px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="560" height="190" alt="横幅头图占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.9;color:#69483B;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">头图说明占位</span></p>
</section>
</section>
```

### 篇首提要

```html
<section style="margin:0 0 30px;">
<section style="padding:0 0 5px;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#69483B;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">篇首提要</span></p><p style="margin:0;font-size:17px;line-height:1.9;color:#29231F;font-weight:400;"><span leaf="">以</span><span leaf="" style="background-color:#EAD9CD;color:#29231F;font-weight:700;padding:1px 4px;border-radius:3px;">叙事线索</span><span leaf="">预告读者接下来会看到的变化。</span></p>
</section>
</section>
```

### 作者与栏目

```html
<section style="margin:0 0 30px;">
<section style="padding:11px 0;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#69483B;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">撰写</span></p><p style="margin:0;font-size:14px;line-height:1.9;color:#69483B;font-weight:400;"><span leaf="">作者署名占位</span></p>
</section>
<section style="padding:11px 0;border-top:1px solid #E2D5CA;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#69483B;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">栏目</span></p><p style="margin:0;font-size:14px;line-height:1.9;color:#69483B;font-weight:400;"><span leaf="">栏目归属占位</span></p>
</section>
</section>
```

### 场景开篇

```html
<section style="margin:0 0 30px;">
<p style="margin:0;font-size:17px;line-height:1.9;color:#29231F;font-weight:400;"><span leaf="">场景段落从</span><span leaf="" style="background-color:#EAD9CD;color:#29231F;font-weight:700;padding:1px 4px;border-radius:3px;">一个看得见的动作</span><span leaf="">起笔，下一句再交代人物和背景。</span></p>
</section>
```

### 短章竖题

```html
<section style="margin:0 0 30px;">
<section style="padding-left:13px;border-left:3px solid #69483B;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#69483B;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">叙事篇章</span></p><p style="margin:0;font-size:20px;line-height:1.45;color:#69483B;font-weight:700;"><span leaf="">场景标题占位</span></p>
</section>
</section>
```

### 转场留白

```html
<section style="margin:0 0 30px;">
<section style="padding:14px 0 7px;">
<section style="width:24px;height:2px;background-color:#A84034;font-size:0;line-height:0;margin-bottom:13px;">
<span leaf=""><br></span>
</section><p style="margin:0;font-size:12px;line-height:1.5;color:#69483B;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">下一处场景</span></p>
</section>
</section>
```

### 口述问句

```html
<section style="margin:0 0 30px;">
<section style="padding:7px 0;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#69483B;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">采访提问</span></p><p style="margin:0;font-size:17px;line-height:1.9;color:#29231F;font-weight:400;"><span leaf="">当时的</span><span leaf="" style="background-color:#EAD9CD;color:#29231F;font-weight:700;padding:1px 4px;border-radius:3px;">第一个细节</span><span leaf="">是什么？</span></p>
</section>
</section>
```

### 口述回答

```html
<section style="margin:0 0 30px;">
<p style="margin:0;font-size:17px;line-height:1.9;color:#29231F;font-weight:400;margin-left:12px;"><span leaf="" style="font-weight:700;">口述回忆</span><span leaf="">可以保留略长的句子，和前面的提问形成自然停顿。</span></p>
</section>
```

### 连续叙述

```html
<section style="margin:0 0 30px;">
<p style="margin:0;font-size:17px;line-height:1.9;color:#29231F;font-weight:400;"><span leaf="">在长段落中，用</span><span leaf="" style="background-color:#EAD9CD;color:#29231F;font-weight:700;padding:1px 4px;border-radius:3px;">人物的动作</span><span leaf="">和</span><span leaf="" style="font-weight:700;">发生的变化</span><span leaf="">提示读者回到叙事线。</span></p>
</section>
```

### 居中摘句

```html
<section style="margin:0 0 30px;">
<section style="padding:17px 13px;border-bottom:1px solid #E2D5CA;">
<section style="width:33px;height:2px;background-color:#A84034;font-size:0;line-height:0;margin-bottom:13px;">
<span leaf=""><br></span>
</section><p style="margin:0;font-size:21px;line-height:1.9;color:#69483B;font-weight:400;text-align:center;"><span leaf="">摘句占位，留给读者一次停顿。</span></p>
</section>
</section>
```

### 原文侧引

```html
<section style="margin:0 0 30px;">
<section style="padding:12px 15px;background-color:#FAF3EB;border-left:2px solid #A84034;">
<p style="margin:0;font-size:17px;line-height:1.9;color:#29231F;font-weight:400;"><span leaf="">在引用中保留</span><span leaf="" style="background-color:#EAD9CD;color:#29231F;font-weight:700;padding:1px 4px;border-radius:3px;">原文语气</span><span leaf="">，把来源放在下一行。</span></p><p style="margin:0;font-size:14px;line-height:1.9;color:#69483B;font-weight:400;margin-top:7px;"><span leaf="">引文署名或页码占位</span></p>
</section>
</section>
```

### 并列摘引

```html
<section style="margin:0 0 30px;">
<section style="padding:12px 15px;background-color:#FAF3EB;border-left:2px solid #A84034;">
<p style="margin:0;font-size:17px;line-height:1.9;color:#29231F;font-weight:400;"><span leaf="">第一段摘引交代</span><span leaf="" style="background-color:#EAD9CD;color:#29231F;font-weight:700;padding:1px 4px;border-radius:3px;">叙述者视角</span><span leaf="">。</span></p><p style="margin:0;font-size:14px;line-height:1.9;color:#69483B;font-weight:400;margin-top:7px;"><span leaf="">摘引甲</span></p>
</section><section style="padding:12px 15px;background-color:#FAF3EB;border-left:2px solid #A84034;">
<p style="margin:0;font-size:17px;line-height:1.9;color:#29231F;font-weight:400;"><span leaf="">第二段摘引呈现</span><span leaf="" style="background-color:#EAD9CD;color:#29231F;font-weight:700;padding:1px 4px;border-radius:3px;">说法差异</span><span leaf="">。</span></p><p style="margin:0;font-size:14px;line-height:1.9;color:#69483B;font-weight:400;margin-top:7px;"><span leaf="">摘引乙</span></p>
</section>
</section>
```

### 证言摘录

```html
<section style="margin:0 0 30px;">
<section style="padding:16px;background-color:#69483B;border-bottom:3px solid #A84034;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#FFFFFF;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">原声摘录</span></p><p style="margin:0;font-size:21px;line-height:1.9;color:#FFFFFF;font-weight:400;"><span leaf="">原声引语占位。</span></p><p style="margin:0;font-size:13px;line-height:1.9;color:#FFFFFF;font-weight:400;margin-top:7px;"><span leaf="">相关材料署名占位</span></p>
</section>
</section>
```

### 半页插图

```html
<section style="margin:0 0 30px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="300" height="220" alt="叙事插图占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.9;color:#69483B;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">插图说明占位</span></p>
</section>
</section>
```

### 小幅插图

```html
<section style="margin:0 0 30px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="200" height="116" alt="小幅细节插图占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.9;color:#69483B;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">小图原尺寸展示占位</span></p>
</section>
</section>
```

### 上下图版

```html
<section style="margin:0 0 30px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="300" height="220" alt="图版甲　｜　远景占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.9;color:#69483B;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">图版甲　｜　远景占位</span></p>
</section><section>
<span leaf=""><img src="{图片地址2}" width="300" height="220" alt="图版乙　｜　近景占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.9;color:#69483B;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">图版乙　｜　近景占位</span></p>
</section>
</section>
```

### 短注行内代码

```html
<section style="margin:0 0 30px;">
<p style="margin:0;font-size:17px;line-height:1.9;color:#29231F;font-weight:400;"><span leaf="">写作附注中用 </span><span leaf="" style="font-family:Consolas,monospace;background-color:#FAF3EB;padding:1px 4px;">title</span><span leaf=""> 表示</span><span leaf="" style="font-weight:700;">题名字段</span><span leaf="">。</span></p>
</section>
```

### 浅底文本摘录

```html
<section style="margin:0 0 30px;">
<section style="padding:12px 14px;background-color:#FAF3EB;border-left:2px solid #A84034;border-radius:0;">
<p style="margin:0;font-size:13px;line-height:1.9;color:#29231F;font-weight:650;margin-bottom:6px;"><span leaf="">结构片段</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.7;color:#29231F;overflow-wrap:break-word;">title: "sample"</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.7;color:#29231F;overflow-wrap:break-word;">note: "excerpt"</span></p>
</section>
</section>
```

### 版本对照表

```html
<section style="margin:0 0 30px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th style="padding:8px 6px;border-bottom:1px solid #E2D5CA;background-color:#FAF3EB;color:#69483B;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">条目</span></th><th style="padding:8px 6px;border-bottom:1px solid #E2D5CA;background-color:#FAF3EB;color:#69483B;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">初稿</span></th><th style="padding:8px 6px;border-bottom:1px solid #E2D5CA;background-color:#FAF3EB;color:#69483B;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">修订稿</span></th></tr></thead><tbody><tr><td style="padding:8px 6px;border-bottom:1px solid #E2D5CA;background-color:#FFFFFF;color:#29231F;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">引语位置</span></td><td style="padding:8px 6px;border-bottom:1px solid #E2D5CA;background-color:#FFFFFF;color:#29231F;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">篇首</span></td><td style="padding:8px 6px;border-bottom:1px solid #E2D5CA;background-color:#FFFFFF;color:#29231F;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">第二节</span></td></tr><tr><td style="padding:8px 6px;border-bottom:1px solid #E2D5CA;background-color:#FFFFFF;color:#29231F;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">资料附录</span></td><td style="padding:8px 6px;border-bottom:1px solid #E2D5CA;background-color:#FFFFFF;color:#29231F;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">合并</span></td><td style="padding:8px 6px;border-bottom:1px solid #E2D5CA;background-color:#FFFFFF;color:#29231F;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">独立</span></td></tr></tbody></table>
</section>
```

### 阅读回看清单

```html
<section style="margin:0 0 30px;">
<section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#69483B;font-weight:700;"><span leaf="">□　引文</span></p><p style="margin:0;font-size:17px;line-height:1.9;color:#29231F;font-weight:400;"><span leaf="">检查</span><span leaf="" style="font-weight:700;">摘引位置</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #E2D5CA;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#69483B;font-weight:700;"><span leaf="">□　出处</span></p><p style="margin:0;font-size:17px;line-height:1.9;color:#29231F;font-weight:400;"><span leaf="">核对</span><span leaf="" style="font-weight:700;">版本页码</span><span leaf="">。</span></p>
</section>
</section>
```

### 常见问答

```html
<section style="margin:0 0 30px;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#69483B;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">问　出处写在哪里？</span></p><p style="margin:0;font-size:17px;line-height:1.9;color:#29231F;font-weight:400;"><span leaf="">优先在</span><span leaf="" style="font-weight:700;">就近图注</span><span leaf="">或篇末书目列出。</span></p>
</section>
```

### 延伸篇目

```html
<section style="margin:0 0 30px;">
<p style="margin:0;font-size:18px;line-height:1.45;color:#69483B;font-weight:700;"><span leaf="">延伸篇目占位</span></p><section style="padding:11px 0;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#69483B;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">篇目甲</span></p><p style="margin:0;font-size:14px;line-height:1.9;color:#69483B;font-weight:400;"><span leaf="">同主题篇名占位</span></p>
</section>
<section style="padding:11px 0;border-top:1px solid #E2D5CA;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#69483B;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">篇目乙</span></p><p style="margin:0;font-size:14px;line-height:1.9;color:#69483B;font-weight:400;"><span leaf="">对应材料占位</span></p>
</section>
</section>
```

### 出处落款

```html
<section style="margin:0 0 30px;">
<section style="padding:12px 0;border-top:1px solid #E2D5CA;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#69483B;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">出处与版本</span></p><p style="margin:0;font-size:14px;line-height:1.9;color:#69483B;font-weight:400;"><span leaf="">书名　｜　作者　｜　版本　｜　页码</span></p>
</section>
</section>
```

### 篇尾照应

```html
<section style="margin:0 0 30px;">
<section style="padding:8px 0 12px;">
<section style="width:28px;height:2px;background-color:#A84034;font-size:0;line-height:0;margin-bottom:13px;">
<span leaf=""><br></span>
</section><p style="margin:0;font-size:19px;line-height:1.45;color:#69483B;font-weight:700;"><span leaf="">结尾标题占位</span></p><p style="margin:0;font-size:17px;line-height:1.9;color:#29231F;font-weight:400;"><span leaf="">篇末轻轻回到</span><span leaf="" style="font-weight:700;">篇首的场景</span><span leaf="">，为读者留下一点余味。</span></p>
</section>
</section>
```

### 阅后问句

```html
<section style="margin:0 0 30px;">
<section style="padding:13px 15px;background-color:#FAF3EB;">
<p style="margin:0;font-size:18px;line-height:1.45;color:#69483B;font-weight:700;"><span leaf="">你会记住哪一处细节？</span></p><p style="margin:0;font-size:17px;line-height:1.9;color:#29231F;font-weight:400;"><span leaf="">可以围绕</span><span leaf="" style="font-weight:700;">自己读到的片段</span><span leaf="">留言。</span></p>
</section>
</section>
```

## 3. 文章骨架

眉题刊头与署名 → 场景开篇 → 短章叙事 → 一处原声或原文摘引 → 回到篇首细节 → 出处与版本。

低密度叙事。宋体、刊头眉题、短章竖题和疏朗转场。篇首页先给读者一个场景，引用在叙事推进到相关位置时出现，出处放在页尾。 可见导读按来稿保留，通常随题头或第一组区块出现。使用对应的文章配方替换骨架中的占位段落，并安排可选区块。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:22px 20px 16px;background-color:#FFFFFF;color:#29231F;font-family:'Songti SC',STSong,SimSun,serif;font-size:17px;line-height:1.9;letter-spacing:0.5px;overflow-wrap:break-word;">
  <p style="margin:0;"><span leaf="">文章区块占位</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 书评 | [书评共用配方](book-review-recipe.md)，套用本主题的刊头、场景开篇和短章组件 | 版本对照表、延伸篇目 |
| 人物特写 | 作者与栏目、短章竖题、口述问句、口述回答、篇尾照应 | 半页插图、证言摘录 |
| 随笔 | 无图扉页、连续叙述、转场留白、篇尾照应 | 居中摘句、阅后问句 |

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 文章标题 / front matter title | 眉题刊头 |
| 二级或三级标题 | 短章竖题 |
| 普通段落 | 连续叙述 |
| 正文引用 / 引言 | 原文侧引 |
| 加粗、关键词下划线、关键词高亮 | 两种关键词强调。按语义保留原作者的强调 |
| 代码围栏 | 原稿是多行代码或命令时用「浅底文本摘录」。逐行保留原代码。 |
| 行内代码 | 同段使用主题等宽 leaf，沿用段落字号和原字符。 |
| 图片 / GIF / 图注 | 原稿头图用「头图刊页」，文中图用「半页插图」或「小幅插图」，两幅对照图用「上下图版」。 |
| 表格 | 版本对照表 |
| 无序 / 有序 / 勾选列表 | 按第四节配方选条目区，保留原顺序、缩进和完成状态 |
| 分隔线 / 引导标签 | 短章竖题的风格，保持章节之间留白 |
| 链接或参考材料 | 保留来源名称和与原稿的对应关系，按排版规范处理链接 |
| 作者、来源与结尾 | 篇尾照应 |
