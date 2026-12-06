# 朱线简报

摘要直入，左轴对齐，按优先级铺开独立条目。适用于资讯简报、政策条目、活动笔记。

[查看全部 48 个样张](../article-style-demo/theme-previews/theme-vermilion-brief.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#B52E48` |
| 浅底 | `#FCF3F5` |
| 点睛色 | `#8D2337` |
| 正文色 | `#2A2B32` |
| 分隔线 | `#E8CAD2` |
| 页面底色 | `#FFFFFF` |
| 反白色 | `#FFFFFF` |
| 关键词浅底 | `#F5DCE2` |
| 浅底关键词文字 | `#2A2B32` |
| 字体栈 | `-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif` |
| 正文 | `17px / 1.8` |
| 版心与内距 | `677px / 22px 20px 16px` |
| 常规圆角 | `0px` |
| 字距 | `0.5px` |

## 2. 组件 HTML

示例用来确认阅读层级。按来稿替换示例文字、数据和图片地址，保留内联布局与 leaf；没有的栏目按配方省略。组件顺序以第三、四节为准。

### 两种关键词强调

浅底只给决定读者理解或操作的重点。其他要点可用纯粗体，沿用所在段落文字色。

```html
<span leaf="" style="background-color:#F5DCE2;color:#2A2B32;font-weight:700;padding:1px 4px;border-radius:3px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 条线封报

```html
<section style="margin:0 0 22px;">
<section style="padding:10px 0 14px;border-top:5px solid #B52E48;border-bottom:2px solid #8D2337;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">专题简报</span></p><h2 style="margin:0;color:#B52E48;font-size:24px;line-height:1.45;font-weight:700;margin:6px 0 8px;"><span leaf="">本期主题占位</span></h2><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">开头用</span><span leaf="" style="background-color:#F5DCE2;color:#2A2B32;font-weight:700;padding:1px 4px;border-radius:3px;">核心动态</span><span leaf="">说明这份简报值得关注的原因。</span></p>
</section>
</section>
```

### 一屏要点

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">优先阅读</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">最重要的三件事</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">依次列出</span><span leaf="" style="font-weight:700;">首要事项</span><span leaf="">、</span><span leaf="" style="background-color:#F5DCE2;color:#2A2B32;font-weight:700;padding:1px 4px;border-radius:3px;">紧随事项</span><span leaf="">和相关行动。</span></p>
</section>
</section>
```

### 条目导航

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">阅读顺序</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">动态、影响、待办</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">用</span><span leaf="" style="background-color:#F5DCE2;color:#2A2B32;font-weight:700;padding:1px 4px;border-radius:3px;">条目名称</span><span leaf="">帮助读者快速定位。</span></p>
</section>
</section>
```

### 新闻导语

```html
<section style="margin:0 0 22px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">事实概要</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">发生了什么</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">交代</span><span leaf="" style="background-color:#F5DCE2;color:#2A2B32;font-weight:700;padding:1px 4px;border-radius:3px;">主体</span><span leaf="">和</span><span leaf="" style="background-color:#F5DCE2;color:#2A2B32;font-weight:700;padding:1px 4px;border-radius:3px;">已经发生的变动</span><span leaf="">。</span></p>
</section>
</section>
```

### 紧急变动

```html
<section style="margin:0 0 22px;">
<section style="background-color:#FCF3F5;padding:11px 14px;border-left:3px solid #8D2337;border-radius:0px;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">置顶事项</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">优先级变化</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">说明</span><span leaf="" style="background-color:#F5DCE2;color:#2A2B32;font-weight:700;padding:1px 4px;border-radius:3px;">调整事项</span><span leaf="">、适用范围和生效条件。</span></p>
</section>
</section>
```

### 普通条目

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">条目甲</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">事项目题占位</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">每条保留</span><span leaf="" style="font-weight:700;">事实</span><span leaf="">和一条可判断的影响。</span></p>
</section>
</section>
```

### 续篇条目

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">条目乙</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">补充动态占位</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">单列</span><span leaf="" style="background-color:#F5DCE2;color:#2A2B32;font-weight:700;padding:1px 4px;border-radius:3px;">补充信息</span><span leaf="">便于扫读。</span></p>
</section>
</section>
```

### 短句原话

```html
<section style="margin:0 0 22px;">
<section style="padding:10px 12px;background-color:#FCF3F5;border-left:2px solid #8D2337;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">原文摘引</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;margin:3px 0;"><span leaf="">在简报内摘录</span><span leaf="" style="font-weight:700;">最必要的表述</span><span leaf="">。</span></p><p style="margin:0;font-size:14px;line-height:1.8;color:#B52E48;font-weight:400;"><span leaf="">发言出处占位</span></p>
</section>
</section>
```

### 细分轴标题

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">分类</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">下一组条目</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">标题下第一句明确</span><span leaf="" style="font-weight:700;">分类边界</span><span leaf="">。</span></p>
</section>
</section>
```

### 来源时点

```html
<section style="margin:0 0 22px;">
<section style="padding:8px 0;border-top:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">出处</span></p><h3 style="margin:0;color:#B52E48;font-size:18px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">时间范围占位</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">写清</span><span leaf="" style="font-weight:700;">来源时点</span><span leaf="">与公开范围。</span></p>
</section>
</section>
```

### 受影响对象

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">范围</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">影响谁</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">把</span><span leaf="" style="font-weight:700;">适用对象</span><span leaf="">放在句首。</span></p>
</section>
</section>
```

### 版本追记

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">更正</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">修订点占位</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">写明</span><span leaf="" style="font-weight:700;">旧信息</span><span leaf="">与修订后口径。</span></p>
</section>
</section>
```

### 并列线索

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">其余动态</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">简短列表</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">每一条用</span><span leaf="" style="font-weight:700;">独立主题</span><span leaf="">开头。</span></p>
</section>
</section>
```

### 截止次序

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">办理节点</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">节点清单占位</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">记录</span><span leaf="" style="background-color:#F5DCE2;color:#2A2B32;font-weight:700;padding:1px 4px;border-radius:3px;">到期顺序</span><span leaf="">和执行主体。</span></p>
</section>
</section>
```

### 追踪缺项

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">仍待更新</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">待跟事项</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">列出</span><span leaf="" style="background-color:#F5DCE2;color:#2A2B32;font-weight:700;padding:1px 4px;border-radius:3px;">缺失事实</span><span leaf="">并注明预计补齐条件。</span></p>
</section>
</section>
```

### 两项轻对照

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">比对</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">变化条件</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">用</span><span leaf="" style="background-color:#F5DCE2;color:#2A2B32;font-weight:700;padding:1px 4px;border-radius:3px;">适用范围</span><span leaf="">区分两项动态。</span></p>
</section>
</section>
```

### 公开范围附记

```html
<section style="margin:0 0 22px;">
<section style="padding:8px 0;border-top:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">口径</span></p><h3 style="margin:0;color:#B52E48;font-size:18px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">阅读边界</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">交代</span><span leaf="" style="font-weight:700;">公开部分</span><span leaf="">的事实范围。</span></p>
</section>
</section>
```

### 读者行动

```html
<section style="margin:0 0 22px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">行动</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">读者能做什么</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">给出</span><span leaf="" style="font-weight:700;">可执行的一步</span><span leaf="">。</span></p>
</section>
</section>
```

### 简报收尾

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">本期回看</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">最后三行</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">以</span><span leaf="" style="background-color:#F5DCE2;color:#2A2B32;font-weight:700;padding:1px 4px;border-radius:3px;">重点动态</span><span leaf="">和</span><span leaf="" style="font-weight:700;">后续动向</span><span leaf="">结束。</span></p>
</section>
</section>
```

### 出处清单

```html
<section style="margin:0 0 22px;">
<section style="padding:8px 0;border-top:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">出处</span></p><h3 style="margin:0;color:#B52E48;font-size:18px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">材料索引</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">逐项列出</span><span leaf="" style="background-color:#F5DCE2;color:#2A2B32;font-weight:700;padding:1px 4px;border-radius:3px;">材料标题</span><span leaf="">。</span></p>
</section>
</section>
```

### 简报图图版

```html
<section style="margin:0 0 22px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="470" height="220" alt="简报图占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.8;color:#B52E48;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">简报图图注占位</span></p>
</section>
</section>
```

### 条目变化表

```html
<section style="margin:0 0 22px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th scope="col" style="border-bottom:1px solid #E8CAD2;padding:8px 7px;text-align:left;background-color:#FCF3F5;color:#B52E48;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">事项</span></th><th scope="col" style="border-bottom:1px solid #E8CAD2;padding:8px 7px;text-align:left;background-color:#FCF3F5;color:#B52E48;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">旧状态</span></th><th scope="col" style="border-bottom:1px solid #E8CAD2;padding:8px 7px;text-align:left;background-color:#FCF3F5;color:#B52E48;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">新状态</span></th></tr></thead><tbody><tr><td style="border-bottom:1px solid #E8CAD2;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2A2B32;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">事项甲</span></td><td style="border-bottom:1px solid #E8CAD2;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2A2B32;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">待报</span></td><td style="border-bottom:1px solid #E8CAD2;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2A2B32;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">已报</span></td></tr><tr><td style="border-bottom:1px solid #E8CAD2;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2A2B32;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">事项乙</span></td><td style="border-bottom:1px solid #E8CAD2;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2A2B32;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">待查</span></td><td style="border-bottom:1px solid #E8CAD2;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#2A2B32;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">复核中</span></td></tr></tbody></table>
</section>
```

### 事件标记示例

```html
<section style="margin:0 0 22px;">
<section style="padding:12px 13px;border-left:2px solid #8D2337;border-radius:0px;background-color:#B52E48;">
<p style="margin:0;font-size:13px;line-height:1.8;color:#FFFFFF;font-weight:650;margin-bottom:7px;"><span leaf="">事件标记示例</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">priority = "high"</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">change_id = 2</span></p>
</section>
</section>
```

### 读者问答轴

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E8CAD2;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#B52E48;font-weight:650;letter-spacing:0.05em;"><span leaf="">问答</span></p><h3 style="margin:0;color:#B52E48;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">条目迟于汇总怎么办</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#2A2B32;font-weight:400;"><span leaf="">查看</span><span leaf="" style="background-color:#F5DCE2;color:#2A2B32;font-weight:700;padding:1px 4px;border-radius:3px;">更新时间</span><span leaf="">。</span></p>
</section>
</section>
```

## 3. 文章骨架

条线封报 → 三条要点 → 按优先级逐条写事实和影响 → 待办排序 → 更新和出处。

优先级条目。黑体左轴，直角、横线和短段。开头把讨论范围压缩成一屏要点，各条目自带时点与适用范围。 可见导读按来稿保留，通常随题头或第一组区块出现。使用对应的文章配方替换骨架中的占位段落，并安排可选区块。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:22px 20px 16px;background-color:#FFFFFF;color:#2A2B32;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.8;letter-spacing:0.5px;overflow-wrap:break-word;">
  <p style="margin:0;"><span leaf="">文章区块占位</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 资讯速读 | 条线封报、一屏要点、普通条目、来源时点 | 紧急变动、短句原话 |
| 通告梳理 | 新闻导语、受影响对象、截止次序、公开范围附记 | 两项轻对照、版本追记 |
| 活动笔记 | 条目导航、并列线索、读者行动、简报收尾 | 追踪缺项、出处清单 |

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 文章标题 / front matter title | 条线封报 |
| 二级或三级标题 | 细分轴标题 |
| 普通段落 | 用「普通条目」的 17px 正文逐段排。原稿有要点摘要时才用「一屏要点」。 |
| 正文引用 / 引言 | 用「短句原话」保留原引文和所在位置。出处随原文保留，缺出处时省略署名行。 |
| 加粗、关键词下划线、关键词高亮 | 两种关键词强调。按语义保留原作者的强调 |
| 代码围栏 | 原稿是多行代码或命令时用「事件标记示例」。逐行保留原代码。 |
| 行内代码 | 同段使用主题等宽 leaf，沿用段落字号和原字符。 |
| 图片 / GIF / 图注 | 简报图图版 |
| 表格 | 条目变化表 |
| 无序 / 有序 / 勾选列表 | 按第四节配方选条目区，保留原顺序、缩进和完成状态 |
| 分隔线 / 引导标签 | 细分轴标题的风格，保持章节之间留白 |
| 链接或参考材料 | 保留来源名称和与原稿的对应关系，按排版规范处理链接 |
| 作者、来源与结尾 | 出处清单 |
