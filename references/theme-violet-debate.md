# 紫刊论场

用命题、证据、异议与回应组织观点文章。适用于观点、评论、专栏。

[查看全部 48 个样张](../article-style-demo/theme-previews/theme-violet-debate.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#4D3774` |
| 浅底 | `#F3EFF9` |
| 点睛色 | `#A2452D` |
| 正文色 | `#2D2635` |
| 分隔线 | `#DED5EA` |
| 页面底色 | `#FFFFFF` |
| 反白色 | `#FFFFFF` |
| 关键词浅底 | `#E9DFF4` |
| 浅底关键词文字 | `#2D2635` |
| 字体栈 | `'Songti SC',STSong,SimSun,serif` |
| 正文 | `17px / 1.9` |
| 版心与内距 | `677px / 22px 20px 16px` |
| 常规圆角 | `0px` |
| 字距 | `0.5px` |

## 2. 组件 HTML

示例用来确认阅读层级。按来稿替换示例文字、数据和图片地址，保留内联布局与 leaf；没有的栏目按配方省略。组件顺序以第三、四节为准。

### 两种关键词强调

浅底只给决定读者理解或操作的重点。其他要点可用纯粗体，沿用所在段落文字色。

```html
<span leaf="" style="background-color:#E9DFF4;color:#2D2635;font-weight:700;padding:1px 4px;border-radius:3px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 命题刊头

```html
<section style="margin:0 0 28px;">
<section style="padding:18px 16px;background-color:#F3EFF9;border-top:4px solid #4D3774;border-bottom:1px solid #DED5EA;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">本期命题</span></p><h2 style="margin:0;color:#4D3774;font-size:24px;line-height:1.45;font-weight:700;margin:6px 0 8px;"><span leaf="">待讨论的主张占位</span></h2><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">先给出</span><span leaf="" style="font-weight:700;">核心命题</span><span leaf="">，随后说明争议在哪里。</span></p>
</section>
</section>
```

### 起首字引论

```html
<section style="margin:0 0 28px;">
<section style="padding:10px 0 13px;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">引论</span></p><h2 style="margin:0;color:#4D3774;font-size:24px;line-height:1.45;font-weight:700;border-left:3px solid #A2452D;padding-left:10px;margin:7px 0 3px;"><span leaf="">问</span></h2><p style="margin:0;font-size:14px;line-height:1.9;color:#4D3774;font-weight:400;margin-bottom:7px;"><span leaf="">从一个问题进入</span></p><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">用</span><span leaf="" style="background-color:#E9DFF4;color:#2D2635;font-weight:700;padding:1px 4px;border-radius:3px;">具体争议</span><span leaf="">建立问题的公共意义。</span></p>
</section>
</section>
```

### 争议地图

```html
<section style="margin:0 0 28px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DED5EA;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">导读</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">分歧来自两种假设</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">说明</span><span leaf="" style="background-color:#E9DFF4;color:#2D2635;font-weight:700;padding:1px 4px;border-radius:3px;">假设甲</span><span leaf="">与</span><span leaf="" style="background-color:#E9DFF4;color:#2D2635;font-weight:700;padding:1px 4px;border-radius:3px;">假设乙</span><span leaf="">分别在问什么。</span></p>
</section>
</section>
```

### 论点摘记

```html
<section style="margin:0 0 28px;">
<section style="background-color:#F3EFF9;padding:11px 14px;border-left:3px solid #A2452D;border-radius:0px;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">论点</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">一句话主张</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">将</span><span leaf="" style="background-color:#E9DFF4;color:#2D2635;font-weight:700;padding:1px 4px;border-radius:3px;">主张边界</span><span leaf="">放入同一段。</span></p>
</section>
</section>
```

### 立论章节

```html
<section style="margin:0 0 28px;">
<section style="padding:10px 0 10px 14px;border-left:1px solid #4D3774;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">立论</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">主张为什么成立</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">将</span><span leaf="" style="font-weight:700;">理由</span><span leaf="">和</span><span leaf="" style="font-weight:700;">前提</span><span leaf="">分开写。</span></p>
</section>
</section>
```

### 推理段落

```html
<section style="margin:0 0 28px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">推演</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">从前提到判断</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">用</span><span leaf="" style="background-color:#E9DFF4;color:#2D2635;font-weight:700;padding:1px 4px;border-radius:3px;">因果链</span><span leaf="">连接汇总结果与判断。</span></p>
</section>
</section>
```

### 证据段落

```html
<section style="margin:0 0 28px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DED5EA;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">材料</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">支持材料占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">说明</span><span leaf="" style="background-color:#E9DFF4;color:#2D2635;font-weight:700;padding:1px 4px;border-radius:3px;">观测事实</span><span leaf="">与命题的关系。</span></p>
</section>
</section>
```

### 异议压轴

```html
<section style="margin:0 0 28px;">
<section style="padding:10px 13px 10px 0;border-right:3px solid #A2452D;text-align:right;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;text-align:right;letter-spacing:0.05em;"><span leaf="">异议</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;text-align:right;margin:4px 0;"><span leaf="">一个有力的反例</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;text-align:right;"><span leaf="">先准确重述</span><span leaf="" style="font-weight:700;">反对理由</span><span leaf="">。</span></p>
</section>
</section>
```

### 回应段

```html
<section style="margin:0 0 28px;">
<section style="padding:10px 0 10px 13px;border-left:3px solid #4D3774;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">回应</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">反例改变了什么</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">说明</span><span leaf="" style="font-weight:700;">适用范围</span><span leaf="">如何因为反例缩小。</span></p>
</section>
</section>
```

### 反方引述

```html
<section style="margin:0 0 28px;">
<section style="padding:10px 13px 10px 0;border-right:3px solid #A2452D;text-align:right;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;text-align:right;letter-spacing:0.05em;"><span leaf="">保留原话</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;text-align:right;margin:4px 0;"><span leaf="">异议出处占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;text-align:right;"><span leaf="">保留</span><span leaf="" style="font-weight:700;">异议的限定词</span><span leaf="">。</span></p>
</section>
</section>
```

### 术语解释

```html
<section style="margin:0 0 28px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">定义</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">词义边界</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">把</span><span leaf="" style="font-weight:700;">关键术语</span><span leaf="">说得可以验证。</span></p>
</section>
</section>
```

### 认同部分

```html
<section style="margin:0 0 28px;">
<section style="background-color:#F3EFF9;padding:11px 14px;border-left:3px solid #A2452D;border-radius:0px;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">让步</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">双方共同承认的范围</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">用</span><span leaf="" style="font-weight:700;">共同事实</span><span leaf="">连接分歧前后的论证。</span></p>
</section>
</section>
```

### 局限检验

```html
<section style="margin:0 0 28px;">
<section style="padding:10px 13px 10px 0;border-right:3px solid #A2452D;text-align:right;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;text-align:right;letter-spacing:0.05em;"><span leaf="">局限</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;text-align:right;margin:4px 0;"><span leaf="">有哪些情况尚未覆盖</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;text-align:right;"><span leaf="">给出</span><span leaf="" style="background-color:#E9DFF4;color:#2D2635;font-weight:700;padding:1px 4px;border-radius:3px;">例外情形</span><span leaf="">。</span></p>
</section>
</section>
```

### 平行观点

```html
<section style="margin:0 0 28px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DED5EA;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">并列</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">两个角度看判断</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">简写</span><span leaf="" style="font-weight:700;">理论条件</span><span leaf="">与实际观察。</span></p>
</section>
</section>
```

### 相关现实

```html
<section style="margin:0 0 28px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">例证</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">情景材料占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">标出</span><span leaf="" style="background-color:#E9DFF4;color:#2D2635;font-weight:700;padding:1px 4px;border-radius:3px;">事实示例</span><span leaf="">和推导的距离。</span></p>
</section>
</section>
```

### 有条件的结论

```html
<section style="margin:0 0 28px;">
<section style="background-color:#F3EFF9;padding:11px 14px;border-left:3px solid #A2452D;border-radius:0px;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">限缩</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">哪一段判断成立</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">明确</span><span leaf="" style="font-weight:700;">适用前提</span><span leaf="">仍然有效。</span></p>
</section>
</section>
```

### 待检验命题

```html
<section style="margin:0 0 28px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">待证</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">仍值得观察的判断</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">描述</span><span leaf="" style="font-weight:700;">新增证据</span><span leaf="">将怎样改变结论。</span></p>
</section>
</section>
```

### 讨论结语

```html
<section style="margin:0 0 28px;">
<section style="padding:10px 0 10px 13px;border-left:3px solid #4D3774;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">结论</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">回到一开始的问题</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">给出</span><span leaf="" style="font-weight:700;">修订后的回答</span><span leaf="">。</span></p>
</section>
</section>
```

### 署名短注

```html
<section style="margin:0 0 28px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DED5EA;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">写作者</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">研究背景占位</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">交代</span><span leaf="" style="font-weight:700;">与话题相关的背景</span><span leaf="">。</span></p>
</section>
</section>
```

### 素材边界

```html
<section style="margin:0 0 28px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">取材</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">公开材料范围</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">描述</span><span leaf="" style="font-weight:700;">可引用部分</span><span leaf="">。</span></p>
</section>
</section>
```

### 论证示意图版

```html
<section style="margin:0 0 28px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="470" height="220" alt="论证示意占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.9;color:#4D3774;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">论证示意图注占位</span></p>
</section>
</section>
```

### 论点矩阵

```html
<section style="margin:0 0 28px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th scope="col" style="border-bottom:1px solid #DED5EA;padding:8px 7px;text-align:left;background-color:#F3EFF9;color:#4D3774;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">论点</span></th><th scope="col" style="border-bottom:1px solid #DED5EA;padding:8px 7px;text-align:left;background-color:#F3EFF9;color:#4D3774;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">必要前提</span></th><th scope="col" style="border-bottom:1px solid #DED5EA;padding:8px 7px;text-align:left;background-color:#F3EFF9;color:#4D3774;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">证据</span></th></tr></thead><tbody><tr><td style="border-bottom:1px solid #DED5EA;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2D2635;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">命题甲</span></td><td style="border-bottom:1px solid #DED5EA;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2D2635;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">边界持平</span></td><td style="border-bottom:1px solid #DED5EA;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2D2635;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">材料甲</span></td></tr><tr><td style="border-bottom:1px solid #DED5EA;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2D2635;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">命题乙</span></td><td style="border-bottom:1px solid #DED5EA;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2D2635;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">时段一致</span></td><td style="border-bottom:1px solid #DED5EA;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2D2635;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">材料乙</span></td></tr></tbody></table>
</section>
```

### 论证结构片段

```html
<section style="margin:0 0 28px;">
<section style="padding:12px 13px;border-left:2px solid #A2452D;border-radius:0px;background-color:#4D3774;">
<p style="margin:0;font-size:13px;line-height:1.9;color:#FFFFFF;font-weight:650;margin-bottom:7px;"><span leaf="">论证结构片段</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">claim = ["premise", "result"]</span></p>
</section>
</section>
```

### 复核三步

```html
<section style="margin:0 0 28px;">
<section style="padding:10px 0 10px 14px;border-left:1px solid #4D3774;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#4D3774;font-weight:650;letter-spacing:0.05em;"><span leaf="">检查</span></p><h3 style="margin:0;color:#4D3774;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">先看证据再看推导</span></h3><p style="margin:0;font-size:17px;line-height:1.9;color:#2D2635;font-weight:400;"><span leaf="">从</span><span leaf="" style="background-color:#E9DFF4;color:#2D2635;font-weight:700;padding:1px 4px;border-radius:3px;">来源核对</span><span leaf="">开始。</span></p>
</section>
</section>
```

## 3. 文章骨架

命题刊头 → 争议地图 → 立论与证据 → 异议 → 回应与让步 → 有条件的结论。

命题与反论证。在宋体长文中用独立起首字起题，异议靠右引线，回应靠左引线，段落留足论证空间。 可见导读按来稿保留，通常随题头或第一组区块出现。使用对应的文章配方替换骨架中的占位段落，并安排可选区块。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:22px 20px 16px;background-color:#FFFFFF;color:#2D2635;font-family:'Songti SC',STSong,SimSun,serif;font-size:17px;line-height:1.9;letter-spacing:0.5px;overflow-wrap:break-word;">
  <p style="margin:0;"><span leaf="">文章区块占位</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 观点长文 | 命题刊头、立论章节、证据段落、有条件的结论 | 术语解释、相关现实 |
| 正反评论 | 起首字引论、异议压轴、回应段、讨论结语 | 反方引述、认同部分 |
| 议题研判 | 争议地图、平行观点、局限检验、待检验命题 | 论点矩阵、复核三步 |

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 文章标题 / front matter title | 命题刊头 |
| 二级或三级标题 | 立论章节 |
| 普通段落 | 用「推理段落」的 17px 正文逐段排。「起首字引论」用于篇首原有的论题引入。 |
| 正文引用 / 引言 | 原文明示反方立场时用「反方引述」。一般引语和引言采用通用引用样式，保留出处。 |
| 加粗、关键词下划线、关键词高亮 | 两种关键词强调。按语义保留原作者的强调 |
| 代码围栏 | 原稿是多行代码或命令时用「论证结构片段」。逐行保留原代码。 |
| 行内代码 | 同段使用主题等宽 leaf，沿用段落字号和原字符。 |
| 图片 / GIF / 图注 | 论证示意图版 |
| 表格 | 论点矩阵 |
| 无序 / 有序 / 勾选列表 | 按第四节配方选条目区，保留原顺序、缩进和完成状态 |
| 分隔线 / 引导标签 | 立论章节的风格，保持章节之间留白 |
| 链接或参考材料 | 保留来源名称和与原稿的对应关系，按排版规范处理链接 |
| 作者、来源与结尾 | 讨论结语 |
