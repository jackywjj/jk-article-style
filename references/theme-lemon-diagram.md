# 柠石图解

用定义、静态图解和实例讲清一个概念的作用机制。适用于原理科普、方法框架、课堂讲义。

[查看全部 48 个样张](../article-style-demo/theme-previews/theme-lemon-diagram.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色（题头承载） | `#EDBE24` |
| 标题色 | `#443300` |
| 浅底 | `#FFF8D9` |
| 点睛色 | `#786200` |
| 正文色 | `#282C32` |
| 分隔线 | `#E5DDB9` |
| 页面底色 | `#FFFFFF` |
| 反白色 | `#FFFFFF` |
| 关键词浅底 | `#F4E5A5` |
| 浅底关键词文字 | `#282C32` |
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
<span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 提问开篇

```html
<section style="margin:0 0 28px;">
<section style="padding:19px 15px 16px;background-color:#EDBE24;border-top:3px solid #443300;">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">换书日 · 原理小课</span></p><h2 style="margin:0 0 6px;color:#443300;font-size:24px;line-height:1.45;font-weight:700;"><span leaf="">为什么人不多，也会排长队？</span></h2><section style="width:30px;height:2px;font-size:0;line-height:0;background-color:#786200;margin:7px 0 10px;">
<span leaf=""><br></span>
</section><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">理解</span><span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">到达速度</span><span leaf="">和</span><span leaf="" style="font-weight:700;">处理速度</span><span leaf="">的关系，就能解释队伍什么时候变长。</span></p>
</section>
</section>
```

### 一句定义

```html
<section style="margin:0 0 28px;">
<section style="padding:11px 13px;background-color:#FFF8D9;border-radius:2px;border-left:1px solid #E5DDB9;">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">先定概念</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">瓶颈是什么？</span></h3><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">瓶颈是</span><span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">限制整体进度的环节</span><span leaf="">。其他环节快起来，整体也未必更快。</span></p>
</section>
</section>
```

### 因果图解

```html
<section style="margin:0 0 28px;">
<section style="">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">看三步</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">从到来到积压</span></h3><section style="padding:8px 12px;background-color:#FFF8D9;border-left:2px solid #786200;">
<p style="margin:0;color:#786200;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">一 · 到达</span></p><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">读者在短时间内</span><span leaf="" style="font-weight:700;">集中到达</span><span leaf="">。</span></p>
</section><p style="margin:0;color:#786200;font-size:16px;line-height:1.9;font-weight:700;margin:3px 0 3px 13px;"><span leaf="">↓</span></p><section style="padding:8px 12px;background-color:#FFF8D9;border-left:2px solid #786200;">
<p style="margin:0;color:#786200;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">二 · 处理</span></p><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">一本书要经过</span><span leaf="" style="font-weight:700;">核对与分类</span><span leaf="">。</span></p>
</section><p style="margin:0;color:#786200;font-size:16px;line-height:1.9;font-weight:700;margin:3px 0 3px 13px;"><span leaf="">↓</span></p><section style="padding:8px 12px;background-color:#FFF8D9;border-left:2px solid #786200;">
<p style="margin:0;color:#786200;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">三 · 等待</span></p><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">来的比办的快，</span><span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">未处理的人</span><span leaf="">才逐渐变多。</span></p>
</section>
</section>
</section>
```

### 从图到例

```html
<section style="margin:0 0 28px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E5DDB9;">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">回到现场</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">在这场换书里找三个节点</span></h3><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="" style="font-weight:700;">围到入口</span><span leaf="">是到达，</span><span leaf="" style="font-weight:700;">查书况</span><span leaf="">是处理，入口旁排起队则是等待。</span></p>
</section>
</section>
```

### 误解澄清

```html
<section style="margin:0 0 28px;">
<section style="padding:11px 13px;background-color:#FFF8D9;border-radius:2px;border-left:3px solid #786200;">
<p style="margin:0;color:#786200;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">容易误读</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">排队长，是否等于活动更热门？</span></h3><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">队伍长也可能源于</span><span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">入口处理偏慢</span><span leaf="">。先区分这一刻来了多少人，以及每分钟能接待多少人。</span></p>
</section>
</section>
```

### 适用边界

```html
<section style="margin:0 0 28px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E5DDB9;">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">判断范围</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">什么时候这个图不够用？</span></h3><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">当参与者分到</span><span leaf="" style="font-weight:700;">多个相互独立的入口</span><span leaf="">，要先分队观察。</span></p>
</section>
</section>
```

### 同层概念

```html
<section style="margin:0 0 28px;">
<section style="">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">名词放一起</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">三个词各管一件事</span></h3><section style="padding:8px 12px;background-color:#FFF8D9;border-left:2px solid #786200;">
<p style="margin:0;color:#786200;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">累计人数</span></p><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">统计</span><span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">一场活动的总到场数</span><span leaf="">。</span></p>
</section><p style="margin:0;color:#786200;font-size:16px;line-height:1.9;font-weight:700;margin:3px 0 3px 13px;"><span leaf="">↓</span></p><section style="padding:8px 12px;background-color:#FFF8D9;border-left:2px solid #786200;">
<p style="margin:0;color:#786200;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">到达率</span></p><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">观察</span><span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">一小段时间的新增到场数</span><span leaf="">。</span></p>
</section><p style="margin:0;color:#786200;font-size:16px;line-height:1.9;font-weight:700;margin:3px 0 3px 13px;"><span leaf="">↓</span></p><section style="padding:8px 12px;background-color:#FFF8D9;border-left:2px solid #786200;">
<p style="margin:0;color:#786200;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">处理率</span></p><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">观察</span><span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">一小段时间能办理多少人</span><span leaf="">。</span></p>
</section>
</section>
</section>
```

### 问题复述

```html
<section style="margin:0 0 28px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E5DDB9;">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">起点</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">用一句话复述难题</span></h3><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">把</span><span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">要解释的现象</span><span leaf="">和猜测分开。</span></p>
</section>
</section>
```

### 读图提示

```html
<section style="margin:0 0 28px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E5DDB9;">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">图例</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">先读主节点</span></h3><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">从</span><span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">编号一</span><span leaf="">向下读。</span></p>
</section>
</section>
```

### 对应练习

```html
<section style="margin:0 0 28px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E5DDB9;">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">练习</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">为现场动作找到节点</span></h3><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">把</span><span leaf="" style="font-weight:700;">上书架</span><span leaf="">和</span><span leaf="" style="font-weight:700;">入口接待</span><span leaf="">对应到正确位置。</span></p>
</section>
</section>
```

### 判断练习

```html
<section style="margin:0 0 28px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E5DDB9;">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">练习</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">什么时候队伍会缩短</span></h3><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">观察</span><span leaf="" style="font-weight:700;">来得更慢或办得更快</span><span leaf="">的情况。</span></p>
</section>
</section>
```

### 答案线索

```html
<section style="margin:0 0 28px;">
<section style="padding:11px 13px;background-color:#FFF8D9;border-radius:2px;border-left:1px solid #E5DDB9;">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">图三</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">比两种速度</span></h3><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">只比较</span><span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">同一时间段内</span><span leaf="">的数量。</span></p>
</section>
</section>
```

### 迁移示例

```html
<section style="margin:0 0 28px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E5DDB9;">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">换一处看</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">试着解释借伞排队</span></h3><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">重新找到</span><span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">办理环节</span><span leaf="">。</span></p>
</section>
</section>
```

### 术语注

```html
<section style="margin:0 0 28px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E5DDB9;">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">术语</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">不要把容量等同于速度</span></h3><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="" style="font-weight:700;">等待区容量</span><span leaf="">与办理次数含义不同。</span></p>
</section>
</section>
```

### 课后检查

```html
<section style="margin:0 0 28px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E5DDB9;">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">核对</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">能画一张三步图吗</span></h3><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">保留</span><span leaf="" style="font-weight:700;">到达、处理、等待</span><span leaf="">的顺序。</span></p>
</section>
</section>
```

### 概念对照表

```html
<section style="margin:0 0 28px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #E5DDB9;background-color:#FFF8D9;color:#443300;overflow-wrap:break-word;text-align:left;"><span leaf="">记录项</span></th><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #E5DDB9;background-color:#FFF8D9;color:#443300;overflow-wrap:break-word;text-align:left;"><span leaf="">如何查</span></th><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #E5DDB9;background-color:#FFF8D9;color:#443300;overflow-wrap:break-word;text-align:left;"><span leaf="">何时有用</span></th></tr></thead><tbody><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #E5DDB9;background-color:#FFFFFF;color:#282C32;overflow-wrap:break-word;text-align:left;"><span leaf="">新增到达</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #E5DDB9;background-color:#FFFFFF;color:#282C32;overflow-wrap:break-word;text-align:left;"><span leaf="">篇首条目</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #E5DDB9;background-color:#FFFFFF;color:#282C32;overflow-wrap:break-word;text-align:left;"><span leaf="">先确认</span></td></tr><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #E5DDB9;background-color:#FFFFFF;color:#282C32;overflow-wrap:break-word;text-align:left;"><span leaf="">入口办理</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #E5DDB9;background-color:#FFFFFF;color:#282C32;overflow-wrap:break-word;text-align:left;"><span leaf="">正文区块</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #E5DDB9;background-color:#FFFFFF;color:#282C32;overflow-wrap:break-word;text-align:left;"><span leaf="">需细读</span></td></tr><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #E5DDB9;background-color:#FFFFFF;color:#282C32;overflow-wrap:break-word;text-align:left;"><span leaf="">现场等待</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #E5DDB9;background-color:#FFFFFF;color:#282C32;overflow-wrap:break-word;text-align:left;"><span leaf="">末尾说明</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #E5DDB9;background-color:#FFFFFF;color:#282C32;overflow-wrap:break-word;text-align:left;"><span leaf="">再核对</span></td></tr></tbody></table>
</section>
```

### 相关插图

```html
<section style="margin:0 0 28px;">
<span leaf=""><img src="{{图片地址}}" width="470" height="160" alt="概念节点图示" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;color:#282C32;font-size:13px;line-height:1.9;font-weight:400;text-align:center;margin-top:7px;"><span leaf="">概念节点图示</span></p>
</section>
```

### 小图和图注

```html
<section style="margin:0 0 28px;">
<span leaf=""><img src="{{图片地址}}" width="190" height="102" alt="节点资料局部图示" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;color:#282C32;font-size:13px;line-height:1.9;font-weight:400;text-align:center;margin-top:7px;"><span leaf="">节点资料局部图示</span></p>
</section>
```

### 图片待补卡

```html
<section style="margin:0 0 28px;">
<section style="padding:11px 13px;background-color:#FFF8D9;border-radius:2px;border-left:1px solid #E5DDB9;">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">素材位</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">一处待确认的图像</span></h3><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">待补一张用于说明</span><span leaf="" style="font-weight:700;">新增到达</span><span leaf="">的图。</span></p>
</section>
</section>
```

### 点睛短引

```html
<section style="margin:0 0 28px;">
<section style="padding:11px 13px;background-color:#FFF8D9;border-left:2px solid #786200;">
<p style="margin:0;color:#786200;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">摘引</span></p><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">先把</span><span leaf="" style="font-weight:700;">新增到达</span><span leaf="">说清，再回答第二层问题。</span></p><p style="margin:0;color:#282C32;font-size:13px;line-height:1.9;font-weight:400;margin-top:6px;"><span leaf="">引语出处占位</span></p>
</section>
</section>
```

### 高密度正文

```html
<section style="margin:0 0 28px;">
<p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">同一段只保留</span><span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">新增到达</span><span leaf="">和</span><span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">入口办理</span><span leaf="">两处线索，其他说明写成短段。</span></p>
</section>
```

### 复查清单

```html
<section style="margin:0 0 28px;">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">交付前核对</span></p><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">□ 查过</span><span leaf="" style="font-weight:700;">新增到达</span><span leaf="">的范围。</span></p><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">□ 写清</span><span leaf="" style="font-weight:700;">现场等待</span><span leaf="">的说明。</span></p>
</section>
```

### 比率图

```html
<section style="margin:0 0 28px;">
<p style="margin:0;color:#786200;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">完成情况</span></p><section style="background-color:#E5DDB9;margin:6px 0;">
<section style="width:60%;height:6px;background-color:#786200;line-height:0;font-size:0;">
<span leaf=""><br></span>
</section>
</section><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">示意值为六成，指</span><span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">概念节点</span><span leaf="">的整理进度。</span></p>
</section>
```

### 代码摘录

```html
<section style="margin:0 0 28px;">
<section style="padding:10px 13px;background-color:#443300;border-left:2px solid #786200;border-radius:2px;">
<p style="margin:0;color:#FFFFFF;font-size:13px;line-height:1.9;font-weight:650;margin-bottom:7px;"><span leaf="">等宽摘录</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">label = "sample"</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">　　state = "ready"</span></p>
</section>
</section>
```

### 页尾收束

```html
<section style="margin:0 0 28px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #E5DDB9;">
<p style="margin:0;color:#443300;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">收尾</span></p><h3 style="margin:0 0 6px;color:#443300;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">读完记住一件事</span></h3><p style="margin:0;color:#282C32;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">先根据自己的情况确认</span><span leaf="" style="background-color:#F4E5A5;color:#282C32;font-weight:700;padding:1px 4px;border-radius:3px;">新增到达</span><span leaf="">。</span></p>
</section>
</section>
```

## 3. 文章骨架

一个问题 → 一句定义 → 三节点图解 → 实例映射 → 常见误解 → 适用边界。

从真实问题进入，先定术语，再用三个节点呈现因果。实例与节点共用编号，收束到误解与适用边界。 可见导读按来稿保留，通常随题头或第一组区块出现。使用对应的文章配方替换骨架中的占位段落，并安排可选区块。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:22px 20px 16px;background-color:#FFFFFF;color:#282C32;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.9;letter-spacing:0.5px;overflow-wrap:break-word;">
  <p style="margin:0;"><span leaf="">文章区块占位</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 原理科普 | 提问开篇、一句定义、因果图解、从图到例 | 误解澄清、比率图 |
| 框架讲解 | 一句定义、同层概念、迁移示例、适用边界 | 概念对照表、术语注 |
| 课堂讲义 | 问题复述、读图提示、对应练习、判断练习 | 答案线索、课后检查 |

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 文章标题 / front matter title | 提问开篇 |
| 二级或三级标题 | 按柠石主题排章节。「一句定义」承载原稿已有的定义。 |
| 普通段落 | 高密度正文 |
| 正文引用 / 引言 | 点睛短引 |
| 加粗、关键词下划线、关键词高亮 | 两种关键词强调。按语义保留原作者的强调 |
| 代码围栏 | 原稿是多行代码或命令时用「代码摘录」。逐行保留原代码。 |
| 行内代码 | 同段使用主题等宽 leaf，沿用段落字号和原字符。 |
| 图片 / GIF / 图注 | 相关插图 |
| 表格 | 概念对照表 |
| 无序 / 有序 / 勾选列表 | 按第四节配方选条目区，保留原顺序、缩进和完成状态 |
| 分隔线 / 引导标签 | 一句定义的风格，保持章节之间留白 |
| 链接或参考材料 | 保留来源名称和与原稿的对应关系，按排版规范处理链接 |
| 作者、来源与结尾 | 页尾收束 |
