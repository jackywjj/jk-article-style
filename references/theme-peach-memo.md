# 桃黄便笺

以时间盒、行动便签、勾选和复盘收拢短任务。适用于读书计划、个人周记、练习记录。

[查看全部 48 个样张](../article-style-demo/theme-previews/theme-peach-memo.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#7A3F58` |
| 浅底 | `#FFF7DD` |
| 点睛色 | `#9C4E2D` |
| 正文色 | `#3C2E33` |
| 分隔线 | `#EAD9BC` |
| 页面底色 | `#FFFFFF` |
| 反白色 | `#FFFFFF` |
| 关键词浅底 | `#F7E6B7` |
| 浅底关键词文字 | `#3C2E33` |
| 字体栈 | `'PingFang SC','Microsoft YaHei',sans-serif` |
| 正文 | `17px / 1.85` |
| 版心与内距 | `677px / 22px 20px 16px` |
| 常规圆角 | `10px` |
| 字距 | `0.5px` |

## 2. 组件 HTML

示例用来确认阅读层级。按来稿替换示例文字、数据和图片地址，保留内联布局与 leaf；没有的栏目按配方省略。组件顺序以第三、四节为准。

### 两种关键词强调

浅底只给决定读者理解或操作的重点。其他要点可用纯粗体，沿用所在段落文字色。

```html
<span leaf="" style="background-color:#F7E6B7;color:#3C2E33;font-weight:700;padding:1px 4px;border-radius:3px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 便笺扉页

```html
<section style="margin:0 0 25px;">
<section style="padding:17px 14px;background-color:#FFF7DD;border-radius:10px;border-top:4px solid #9C4E2D;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#7A3F58;font-weight:650;letter-spacing:0.05em;"><span leaf="">今日便笺</span></p><h2 style="margin:0;color:#7A3F58;font-size:24px;line-height:1.45;font-weight:700;margin:6px 0 8px;"><span leaf="">一页短任务占位</span></h2><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">开场记录</span><span leaf="" style="background-color:#F7E6B7;color:#3C2E33;font-weight:700;padding:1px 4px;border-radius:3px;">本次最想完成的动作</span><span leaf="">。</span></p>
</section>
</section>
```

### 本页行动卡

```html
<section style="margin:0 0 25px;">
<section style="padding:11px 13px;background-color:#FFF7DD;border-radius:10px;">
<p style="margin:0;font-size:13px;line-height:1.85;color:#3C2E33;font-weight:650;margin-bottom:7px;"><span leaf="" style="display:inline-block;padding:3px 10px;border:1px solid #EAD9BC;border-radius:14px;color:#7A3F58;">先做这一件</span></p><h3 style="margin:0;color:#7A3F58;font-size:18px;line-height:1.45;font-weight:700;margin:0 0 5px;"><span leaf="">一个可落地的行动</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">先圈出</span><span leaf="" style="font-weight:700;">可以马上完成的动作</span><span leaf="">。</span></p>
</section>
</section>
```

### 三项勾选

```html
<section style="margin:0 0 25px;">
<section style="padding:9px 0;border-bottom:1px solid #EAD9BC;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#7A3F58;font-weight:650;letter-spacing:0.05em;"><span leaf="">待做</span></p><h3 style="margin:0;color:#7A3F58;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">三个行动分类</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">把</span><span leaf="" style="background-color:#F7E6B7;color:#3C2E33;font-weight:700;padding:1px 4px;border-radius:3px;">优先任务</span><span leaf="">放前面。</span></p>
</section>
</section>
```

### 时段页签

```html
<section style="margin:0 0 25px;">
<section style="padding:11px 13px;background-color:#FFF7DD;border-radius:10px;">
<p style="margin:0;font-size:13px;line-height:1.85;color:#3C2E33;font-weight:650;margin-bottom:7px;"><span leaf="" style="display:inline-block;padding:3px 10px;border:1px solid #EAD9BC;border-radius:14px;color:#7A3F58;">晨间</span></p><h3 style="margin:0;color:#7A3F58;font-size:18px;line-height:1.45;font-weight:700;margin:0 0 5px;"><span leaf="">第一时段占位</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">留下</span><span leaf="" style="background-color:#F7E6B7;color:#3C2E33;font-weight:700;padding:1px 4px;border-radius:3px;">该时段的目标</span><span leaf="">。</span></p>
</section>
</section>
```

### 随手摘记

```html
<section style="margin:0 0 25px;">
<section style="margin-left:15px;padding:11px 11px 11px 14px;background-color:#FFF7DD;border-left:3px solid #9C4E2D;border-radius:0 10px 10px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#7A3F58;font-weight:650;letter-spacing:0.05em;"><span leaf="">临时记事</span></p><h3 style="margin:0;color:#7A3F58;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">一个刚想到的点子</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">把</span><span leaf="" style="background-color:#F7E6B7;color:#3C2E33;font-weight:700;padding:1px 4px;border-radius:3px;">新点子</span><span leaf="">写在同一张便笺。</span></p>
</section>
</section>
```

### 完成一项

```html
<section style="margin:0 0 25px;">
<section style="padding:9px 0;border-bottom:1px solid #EAD9BC;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#7A3F58;font-weight:650;letter-spacing:0.05em;"><span leaf="">☑　已做</span></p><h3 style="margin:0;color:#7A3F58;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">完成条件占位</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">用</span><span leaf="" style="background-color:#F7E6B7;color:#3C2E33;font-weight:700;padding:1px 4px;border-radius:3px;">实际完成的结果</span><span leaf="">作为凭证。</span></p>
</section>
</section>
```

### 摘句卡

```html
<section style="margin:0 0 25px;">
<section style="margin-left:15px;padding:11px 11px 11px 14px;background-color:#FFF7DD;border-left:3px solid #9C4E2D;border-radius:0 10px 10px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#7A3F58;font-weight:650;letter-spacing:0.05em;"><span leaf="">摘录</span></p><h3 style="margin:0;color:#7A3F58;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">一句想留下的话</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">记录</span><span leaf="" style="font-weight:700;">句子出处</span><span leaf="">和当下想到的小事。</span></p>
</section>
</section>
```

### 看得见的进展

```html
<section style="margin:0 0 25px;">
<section style="padding:11px 13px;background-color:#FFF7DD;border-radius:10px;">
<p style="margin:0;font-size:13px;line-height:1.85;color:#3C2E33;font-weight:650;margin-bottom:7px;"><span leaf="" style="display:inline-block;padding:3px 10px;border:1px solid #EAD9BC;border-radius:14px;color:#7A3F58;">进度</span></p><h3 style="margin:0;color:#7A3F58;font-size:18px;line-height:1.45;font-weight:700;margin:0 0 5px;"><span leaf="">今日已完成部分</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">把</span><span leaf="" style="font-weight:700;">完成结果</span><span leaf="">从方法里单独提出来。</span></p>
</section>
</section>
```

### 改期条

```html
<section style="margin:0 0 25px;">
<section style="margin-left:15px;padding:11px 11px 11px 14px;background-color:#FFF7DD;border-left:3px solid #9C4E2D;border-radius:0 10px 10px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#7A3F58;font-weight:650;letter-spacing:0.05em;"><span leaf="">改期</span></p><h3 style="margin:0;color:#7A3F58;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">推迟到下一时段的事</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">记下</span><span leaf="" style="background-color:#F7E6B7;color:#3C2E33;font-weight:700;padding:1px 4px;border-radius:3px;">改期条件</span><span leaf="">和预计查看时间。</span></p>
</section>
</section>
```

### 每周回顾

```html
<section style="margin:0 0 25px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#7A3F58;font-weight:650;letter-spacing:0.05em;"><span leaf="">回顾</span></p><h3 style="margin:0;color:#7A3F58;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">本周哪些事反复卡住</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">观察</span><span leaf="" style="background-color:#F7E6B7;color:#3C2E33;font-weight:700;padding:1px 4px;border-radius:3px;">出现频次最高的问题</span><span leaf="">。</span></p>
</section>
</section>
```

### 复盘记录

```html
<section style="margin:0 0 25px;">
<section style="margin-left:15px;padding:11px 11px 11px 14px;background-color:#FFF7DD;border-left:3px solid #9C4E2D;border-radius:0 10px 10px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#7A3F58;font-weight:650;letter-spacing:0.05em;"><span leaf="">发现</span></p><h3 style="margin:0;color:#7A3F58;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">一次小回顾</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">把</span><span leaf="" style="background-color:#F7E6B7;color:#3C2E33;font-weight:700;padding:1px 4px;border-radius:3px;">哪一步容易卡住</span><span leaf="">写明。</span></p>
</section>
</section>
```

### 拾遗清单

```html
<section style="margin:0 0 25px;">
<section style="padding:9px 0;border-bottom:1px solid #EAD9BC;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#7A3F58;font-weight:650;letter-spacing:0.05em;"><span leaf="">补项</span></p><h3 style="margin:0;color:#7A3F58;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">剩下的可补动作</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">优先处理</span><span leaf="" style="font-weight:700;">能独立完成的一项</span><span leaf="">。</span></p>
</section>
</section>
```

### 图片等位

```html
<section style="margin:0 0 25px;">
<section style="padding:11px 13px;background-color:#FFF7DD;border-radius:10px;">
<p style="margin:0;font-size:13px;line-height:1.85;color:#3C2E33;font-weight:650;margin-bottom:7px;"><span leaf="" style="display:inline-block;padding:3px 10px;border:1px solid #EAD9BC;border-radius:14px;color:#7A3F58;">素材</span></p><h3 style="margin:0;color:#7A3F58;font-size:18px;line-height:1.45;font-weight:700;margin:0 0 5px;"><span leaf="">要插入的便签图片</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">记录</span><span leaf="" style="font-weight:700;">待替换图片</span><span leaf="">的内容。</span></p>
</section>
</section>
```

### 延伸练习

```html
<section style="margin:0 0 25px;">
<section style="padding:11px 13px;background-color:#FFF7DD;border-radius:10px;">
<p style="margin:0;font-size:13px;line-height:1.85;color:#3C2E33;font-weight:650;margin-bottom:7px;"><span leaf="" style="display:inline-block;padding:3px 10px;border:1px solid #EAD9BC;border-radius:14px;color:#7A3F58;">下一页</span></p><h3 style="margin:0;color:#7A3F58;font-size:18px;line-height:1.45;font-weight:700;margin:0 0 5px;"><span leaf="">继续做一个小练习</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">挑选</span><span leaf="" style="font-weight:700;">可复用的动作</span><span leaf="">。</span></p>
</section>
</section>
```

### 补强办法

```html
<section style="margin:0 0 25px;">
<section style="margin-left:15px;padding:11px 11px 11px 14px;background-color:#FFF7DD;border-left:3px solid #9C4E2D;border-radius:0 10px 10px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#7A3F58;font-weight:650;letter-spacing:0.05em;"><span leaf="">调整</span></p><h3 style="margin:0;color:#7A3F58;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">下一次怎么更顺利</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">先改</span><span leaf="" style="background-color:#F7E6B7;color:#3C2E33;font-weight:700;padding:1px 4px;border-radius:3px;">阻塞最明显的一项</span><span leaf="">。</span></p>
</section>
</section>
```

### 末尾收勾

```html
<section style="margin:0 0 25px;">
<section style="padding:11px 13px;background-color:#FFF7DD;border-radius:10px;">
<p style="margin:0;font-size:13px;line-height:1.85;color:#3C2E33;font-weight:650;margin-bottom:7px;"><span leaf="" style="display:inline-block;padding:3px 10px;border:1px solid #EAD9BC;border-radius:14px;color:#7A3F58;">收尾</span></p><h3 style="margin:0;color:#7A3F58;font-size:18px;line-height:1.45;font-weight:700;margin:0 0 5px;"><span leaf="">把今日行动收拢</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">标记</span><span leaf="" style="font-weight:700;">已经结束和继续跟踪的事</span><span leaf="">。</span></p>
</section>
</section>
```

### 署名时段

```html
<section style="margin:0 0 25px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#7A3F58;font-weight:650;letter-spacing:0.05em;"><span leaf="">日记署名</span></p><h3 style="margin:0;color:#7A3F58;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">记录者和日期占位</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">写清</span><span leaf="" style="font-weight:700;">整理者</span><span leaf="">与适用时段。</span></p>
</section>
</section>
```

### 下次保留项

```html
<section style="margin:0 0 25px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #EAD9BC;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#7A3F58;font-weight:650;letter-spacing:0.05em;"><span leaf="">延续</span></p><h3 style="margin:0;color:#7A3F58;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">从哪一项重新开始</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">呈现</span><span leaf="" style="background-color:#F7E6B7;color:#3C2E33;font-weight:700;padding:1px 4px;border-radius:3px;">下一次的启动条件</span><span leaf="">。</span></p>
</section>
</section>
```

### 便笺图版

```html
<section style="margin:0 0 25px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="470" height="220" alt="便笺占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.85;color:#7A3F58;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">便笺图注占位</span></p>
</section>
</section>
```

### 计划与完成对照

```html
<section style="margin:0 0 25px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th scope="col" style="border-bottom:1px solid #EAD9BC;padding:8px 7px;text-align:left;background-color:#FFF7DD;color:#7A3F58;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">事项</span></th><th scope="col" style="border-bottom:1px solid #EAD9BC;padding:8px 7px;text-align:left;background-color:#FFF7DD;color:#7A3F58;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">计划</span></th><th scope="col" style="border-bottom:1px solid #EAD9BC;padding:8px 7px;text-align:left;background-color:#FFF7DD;color:#7A3F58;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">完成</span></th></tr></thead><tbody><tr><td style="border-bottom:1px solid #EAD9BC;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#3C2E33;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">练习甲</span></td><td style="border-bottom:1px solid #EAD9BC;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#3C2E33;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">一轮</span></td><td style="border-bottom:1px solid #EAD9BC;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#3C2E33;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">已勾选</span></td></tr><tr><td style="border-bottom:1px solid #EAD9BC;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#3C2E33;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">练习乙</span></td><td style="border-bottom:1px solid #EAD9BC;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#3C2E33;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">一轮</span></td><td style="border-bottom:1px solid #EAD9BC;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#3C2E33;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">待继续</span></td></tr></tbody></table>
</section>
```

### 行动勾选进度

```html
<section style="margin:0 0 25px;">
<section>
<h3 style="margin:0;color:#7A3F58;font-size:18px;line-height:1.45;font-weight:700;"><span leaf="">行动勾选进度</span></h3><section style="background-color:#EAD9BC;margin:5px 0;">
<section style="background-color:#9C4E2D;width:50%;height:5px;font-size:0;line-height:0;">
<span leaf=""><br></span>
</section>
</section><p style="margin:0;font-size:14px;line-height:1.85;color:#7A3F58;font-weight:400;"><span leaf="">按当天完成的动作计。</span></p>
</section>
</section>
```

### 计划片段

```html
<section style="margin:0 0 25px;">
<section style="padding:12px 13px;border-left:2px solid #9C4E2D;border-radius:10px;background-color:#7A3F58;">
<p style="margin:0;font-size:13px;line-height:1.85;color:#FFFFFF;font-weight:650;margin-bottom:7px;"><span leaf="">计划片段</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">next_task = "review"</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">　　done = False</span></p>
</section>
</section>
```

### 准备勾选条

```html
<section style="margin:0 0 25px;">
<section style="padding:9px 0;border-bottom:1px solid #EAD9BC;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#7A3F58;font-weight:650;letter-spacing:0.05em;"><span leaf="">准备</span></p><h3 style="margin:0;color:#7A3F58;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">今天的第一项</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">先完成</span><span leaf="" style="font-weight:700;">可立即核对的准备</span><span leaf="">。</span></p>
</section>
</section>
```

### 迟到的想法

```html
<section style="margin:0 0 25px;">
<section style="padding:11px 13px;background-color:#FFF7DD;border-radius:10px;">
<p style="margin:0;font-size:13px;line-height:1.85;color:#3C2E33;font-weight:650;margin-bottom:7px;"><span leaf="" style="display:inline-block;padding:3px 10px;border:1px solid #EAD9BC;border-radius:14px;color:#7A3F58;">后记</span></p><h3 style="margin:0;color:#7A3F58;font-size:18px;line-height:1.45;font-weight:700;margin:0 0 5px;"><span leaf="">额外说明占位</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#3C2E33;font-weight:400;"><span leaf="">将</span><span leaf="" style="background-color:#F7E6B7;color:#3C2E33;font-weight:700;padding:1px 4px;border-radius:3px;">来不及写入正文的补记</span><span leaf="">留在最后。</span></p>
</section>
</section>
```

## 3. 文章骨架

便笺扉页 → 本页行动 → 时间盒 → 勾选和摘记 → 小复盘 → 下次接续点。

时间盒与行动项。浅黄便笺、圆润标签、留档短句和勾选行。新绿操作手册适合固定程序，便笺可按当天状态调整执行顺序。 可见导读按来稿保留，通常随题头或第一组区块出现。使用对应的文章配方替换骨架中的占位段落，并安排可选区块。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:22px 20px 16px;background-color:#FFFFFF;color:#3C2E33;font-family:'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.85;letter-spacing:0.5px;overflow-wrap:break-word;">
  <p style="margin:0;"><span leaf="">文章区块占位</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 读书计划 | 便笺扉页、时段页签、三项勾选、末尾收勾 | 摘句卡、延伸练习 |
| 个人周记 | 本页行动卡、随手摘记、每周回顾、下次保留项 | 改期条、迟到的想法 |
| 练习记录 | 准备勾选条、看得见的进展、计划与完成对照、复盘记录 | 行动勾选进度、补强办法 |

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 文章标题 / front matter title | 便笺扉页 |
| 二级或三级标题 | 用「时段页签」的标题字级。原稿给出行动信息时可用「本页行动卡」。 |
| 普通段落 | 用「随手摘记」的 17px 正文逐段排。无时段或行动字段时省略标签。 |
| 正文引用 / 引言 | 摘句卡 |
| 加粗、关键词下划线、关键词高亮 | 两种关键词强调。按语义保留原作者的强调 |
| 代码围栏 | 原稿是多行代码或命令时用「计划片段」。逐行保留原代码。 |
| 行内代码 | 同段使用主题等宽 leaf，沿用段落字号和原字符。 |
| 图片 / GIF / 图注 | 便笺图版 |
| 表格 | 计划与完成对照 |
| 无序 / 有序 / 勾选列表 | 按第四节配方选条目区，保留原顺序、缩进和完成状态 |
| 分隔线 / 引导标签 | 本页行动卡的风格，保持章节之间留白 |
| 链接或参考材料 | 保留来源名称和与原稿的对应关系，按排版规范处理链接 |
| 作者、来源与结尾 | 署名时段 |
