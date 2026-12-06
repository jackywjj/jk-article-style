# 紫藤专题地图

先给整篇地图，再按目标提供读者自己可选的路径。适用于知识导览、专题合集、资源目录。

[查看全部 48 个样张](../article-style-demo/theme-previews/theme-wisteria-map.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#3D336B` |
| 浅底 | `#F1EFFA` |
| 点睛色 | `#356453` |
| 正文色 | `#302B43` |
| 分隔线 | `#DFD9EF` |
| 页面底色 | `#FFFFFF` |
| 反白色 | `#FFFFFF` |
| 关键词浅底 | `#E5DDF4` |
| 浅底关键词文字 | `#302B43` |
| 字体栈 | `'Songti SC',STSong,SimSun,serif` |
| 正文 | `17px / 1.9` |
| 版心与内距 | `677px / 22px 20px 16px` |
| 常规圆角 | `8px` |
| 字距 | `0.5px` |

## 2. 组件 HTML

示例用来确认阅读层级。按来稿替换示例文字、数据和图片地址，保留内联布局与 leaf；没有的栏目按配方省略。组件顺序以第三、四节为准。

### 两种关键词强调

浅底只给决定读者理解或操作的重点。其他要点可用纯粗体，沿用所在段落文字色。

```html
<span leaf="" style="background-color:#E5DDF4;color:#302B43;font-weight:700;padding:1px 4px;border-radius:3px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 总图起页

```html
<section style="margin:0 0 27px;">
<section style="padding:24px 16px;background-color:#F1EFFA;border-radius:8px;border-top:3px solid #3D336B;text-align:center;">
<p style="margin:0;color:#3D336B;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">换书日 · 阅读地图</span></p><h2 style="margin:0 0 6px;color:#3D336B;font-size:24px;line-height:1.45;font-weight:700;"><span leaf="">选一条适合自己的路线</span></h2><section style="width:30px;height:2px;font-size:0;line-height:0;background-color:#356453;margin:7px 0 10px;">
<span leaf=""><br></span>
</section><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">从</span><span leaf="" style="background-color:#E5DDF4;color:#302B43;font-weight:700;padding:1px 4px;border-radius:3px;">参加一次</span><span leaf="">、布置一次或整理一次活动的经验开始。</span></p>
</section>
</section>
```

### 三路概览

```html
<section style="margin:0 0 27px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DFD9EF;">
<p style="margin:0;color:#3D336B;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">专题导航</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">三组内容各解决什么？</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="" style="font-weight:700;">入门</span><span leaf="">看读者须知，</span><span leaf="" style="background-color:#E5DDF4;color:#302B43;font-weight:700;padding:1px 4px;border-radius:3px;">实践</span><span leaf="">看现场分工，</span><span leaf="" style="font-weight:700;">深入</span><span leaf="">看归档与改进。</span></p>
</section>
</section>
```

### 入门路线

```html
<section style="margin:0 0 27px;">
<section style="padding:12px 14px;background-color:#F1EFFA;border-radius:8px;border-left:3px solid #3D336B;">
<p style="margin:0;color:#356453;font-size:13px;line-height:1.9;font-weight:650;margin-bottom:6px;"><span leaf="" style="display:inline-block;border:1px solid #DFD9EF;padding:2px 9px;border-radius:20px;">路线一 · 入门</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">只参加一次，读这组</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">先看</span><span leaf="" style="background-color:#E5DDF4;color:#302B43;font-weight:700;padding:1px 4px;border-radius:3px;">带书与取书规则</span><span leaf="">，再查到场路线。</span></p><p style="margin:0;color:#356453;font-size:14px;line-height:1.9;font-weight:650;margin-top:7px;"><span leaf="">起读 · 活动须知</span></p>
</section>
</section>
```

### 实践路线

```html
<section style="margin:0 0 27px;">
<section style="padding:12px 14px;background-color:#F1EFFA;border-radius:8px;border-left:3px solid #3D336B;">
<p style="margin:0;color:#356453;font-size:13px;line-height:1.9;font-weight:650;margin-bottom:6px;"><span leaf="" style="display:inline-block;border:1px solid #DFD9EF;padding:2px 9px;border-radius:20px;">路线二 · 实践</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">要帮忙布置，读这组</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">读</span><span leaf="" style="font-weight:700;">入口、交换桌与自由取阅区</span><span leaf="">三部分，然后对照分工。</span></p><p style="margin:0;color:#356453;font-size:14px;line-height:1.9;font-weight:650;margin-top:7px;"><span leaf="">起读 · 场地分区说明</span></p>
</section>
</section>
```

### 深入路线

```html
<section style="margin:0 0 27px;">
<section style="padding:12px 14px;background-color:#F1EFFA;border-radius:8px;border-left:3px solid #3D336B;">
<p style="margin:0;color:#356453;font-size:13px;line-height:1.9;font-weight:650;margin-bottom:6px;"><span leaf="" style="display:inline-block;border:1px solid #DFD9EF;padding:2px 9px;border-radius:20px;">路线三 · 深入</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">要整理经验，读这组</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">把</span><span leaf="" style="background-color:#E5DDF4;color:#302B43;font-weight:700;padding:1px 4px;border-radius:3px;">活动记录</span><span leaf="">与改进意见放一起看。</span></p><p style="margin:0;color:#356453;font-size:14px;line-height:1.9;font-weight:650;margin-top:7px;"><span leaf="">起读 · 活动观察记录</span></p>
</section>
</section>
```

### 起点资源卡

```html
<section style="margin:0 0 27px;">
<section style="padding:11px 13px;background-color:#F1EFFA;border-radius:8px;border-left:3px solid #356453;">
<p style="margin:0;color:#356453;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">读者入口</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">活动须知</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">从</span><span leaf="" style="font-weight:700;">带一本到活动完成</span><span leaf="">读完整路线，再按遇到的情况补充查阅。</span></p>
</section>
</section>
```

### 专题收束

```html
<section style="margin:0 0 27px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DFD9EF;">
<p style="margin:0;color:#3D336B;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">读完后</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">回到你一开始的目标</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">若已知道如何参加，可直接看</span><span leaf="" style="background-color:#E5DDF4;color:#302B43;font-weight:700;padding:1px 4px;border-radius:3px;">到场时段</span><span leaf="">。若要协作，再看实践路线。</span></p>
</section>
</section>
```

### 目标选择

```html
<section style="margin:0 0 27px;">
<section style="padding:12px 14px;background-color:#F1EFFA;border-radius:8px;border-left:3px solid #3D336B;">
<p style="margin:0;color:#356453;font-size:13px;line-height:1.9;font-weight:650;margin-bottom:6px;"><span leaf="" style="display:inline-block;border:1px solid #DFD9EF;padding:2px 9px;border-radius:20px;">选路</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">先问今天要完成什么</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">从</span><span leaf="" style="font-weight:700;">参加、协作或整理</span><span leaf="">择一。</span></p>
</section>
</section>
```

### 主题簇

```html
<section style="margin:0 0 27px;">
<section style="padding:12px 14px;background-color:#F1EFFA;border-radius:8px;border-left:3px solid #3D336B;">
<p style="margin:0;color:#356453;font-size:13px;line-height:1.9;font-weight:650;margin-bottom:6px;"><span leaf="" style="display:inline-block;border:1px solid #DFD9EF;padding:2px 9px;border-radius:20px;">组织</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">把办活动的材料放一组</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">整理</span><span leaf="" style="font-weight:700;">分区、分工和开场提示</span><span leaf="">。</span></p>
</section>
</section>
```

### 同组资源

```html
<section style="margin:0 0 27px;">
<section style="padding:12px 14px;background-color:#F1EFFA;border-radius:8px;border-left:3px solid #3D336B;">
<p style="margin:0;color:#356453;font-size:13px;line-height:1.9;font-weight:650;margin-bottom:6px;"><span leaf="" style="display:inline-block;border:1px solid #DFD9EF;padding:2px 9px;border-radius:20px;">材料</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">一组里先看哪项</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">首看</span><span leaf="" style="font-weight:700;">现场分区</span><span leaf="">，再看实际照片。</span></p>
</section>
</section>
```

### 辅助材料

```html
<section style="margin:0 0 27px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DFD9EF;">
<p style="margin:0;color:#3D336B;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">补读</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">只有需要才查的说明</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">包括</span><span leaf="" style="font-weight:700;">文字示意与辅助图注</span><span leaf="">。</span></p>
</section>
</section>
```

### 路线回看

```html
<section style="margin:0 0 27px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DFD9EF;">
<p style="margin:0;color:#3D336B;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">回望</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">当前在阅读地图哪一处</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">记住</span><span leaf="" style="font-weight:700;">所在分组</span><span leaf="">与下一步。</span></p>
</section>
</section>
```

### 阅读准备

```html
<section style="margin:0 0 27px;">
<section style="padding:11px 13px;background-color:#F1EFFA;border-radius:8px;border-left:1px solid #DFD9EF;">
<p style="margin:0;color:#3D336B;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">起点</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">提前知道三个区名</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">用</span><span leaf="" style="font-weight:700;">区名</span><span leaf="">对照现场告示。</span></p>
</section>
</section>
```

### 材料格式注

```html
<section style="margin:0 0 27px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DFD9EF;">
<p style="margin:0;color:#3D336B;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">格式</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">哪些适合收藏</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">把</span><span leaf="" style="background-color:#E5DDF4;color:#302B43;font-weight:700;padding:1px 4px;border-radius:3px;">整场说明</span><span leaf="">和示意图分开存。</span></p>
</section>
</section>
```

### 完读检查

```html
<section style="margin:0 0 27px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DFD9EF;">
<p style="margin:0;color:#3D336B;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">收束</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">完成这一组的判据</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">能根据</span><span leaf="" style="font-weight:700;">自己的目标</span><span leaf="">找到下一条材料。</span></p>
</section>
</section>
```

### 来源与整理者

```html
<section style="margin:0 0 27px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DFD9EF;">
<p style="margin:0;color:#3D336B;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">出处</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">资料从哪里来</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">逐条记录</span><span leaf="" style="font-weight:700;">材料来源</span><span leaf="">。</span></p>
</section>
</section>
```

### 资源选择对照

```html
<section style="margin:0 0 27px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DFD9EF;background-color:#F1EFFA;color:#3D336B;overflow-wrap:break-word;text-align:left;"><span leaf="">记录项</span></th><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DFD9EF;background-color:#F1EFFA;color:#3D336B;overflow-wrap:break-word;text-align:left;"><span leaf="">如何查</span></th><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DFD9EF;background-color:#F1EFFA;color:#3D336B;overflow-wrap:break-word;text-align:left;"><span leaf="">何时有用</span></th></tr></thead><tbody><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DFD9EF;background-color:#FFFFFF;color:#302B43;overflow-wrap:break-word;text-align:left;"><span leaf="">入门路线</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DFD9EF;background-color:#FFFFFF;color:#302B43;overflow-wrap:break-word;text-align:left;"><span leaf="">篇首条目</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DFD9EF;background-color:#FFFFFF;color:#302B43;overflow-wrap:break-word;text-align:left;"><span leaf="">先确认</span></td></tr><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DFD9EF;background-color:#FFFFFF;color:#302B43;overflow-wrap:break-word;text-align:left;"><span leaf="">实践路线</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DFD9EF;background-color:#FFFFFF;color:#302B43;overflow-wrap:break-word;text-align:left;"><span leaf="">正文区块</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DFD9EF;background-color:#FFFFFF;color:#302B43;overflow-wrap:break-word;text-align:left;"><span leaf="">需细读</span></td></tr><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DFD9EF;background-color:#FFFFFF;color:#302B43;overflow-wrap:break-word;text-align:left;"><span leaf="">深入路线</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DFD9EF;background-color:#FFFFFF;color:#302B43;overflow-wrap:break-word;text-align:left;"><span leaf="">末尾说明</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DFD9EF;background-color:#FFFFFF;color:#302B43;overflow-wrap:break-word;text-align:left;"><span leaf="">再核对</span></td></tr></tbody></table>
</section>
```

### 相关插图

```html
<section style="margin:0 0 27px;">
<span leaf=""><img src="{{图片地址}}" width="470" height="160" alt="专题路线图示" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;color:#302B43;font-size:13px;line-height:1.9;font-weight:400;text-align:center;margin-top:7px;"><span leaf="">专题路线图示</span></p>
</section>
```

### 小图和图注

```html
<section style="margin:0 0 27px;">
<span leaf=""><img src="{{图片地址}}" width="190" height="102" alt="材料目录局部图示" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;color:#302B43;font-size:13px;line-height:1.9;font-weight:400;text-align:center;margin-top:7px;"><span leaf="">材料目录局部图示</span></p>
</section>
```

### 图片待补卡

```html
<section style="margin:0 0 27px;">
<section style="padding:11px 13px;background-color:#F1EFFA;border-radius:8px;border-left:1px solid #DFD9EF;">
<p style="margin:0;color:#3D336B;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">素材位</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">一处待确认的图像</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">待补一张用于说明</span><span leaf="" style="font-weight:700;">入门路线</span><span leaf="">的图。</span></p>
</section>
</section>
```

### 点睛短引

```html
<section style="margin:0 0 27px;">
<section style="padding:11px 13px;background-color:#F1EFFA;border-left:2px solid #356453;">
<p style="margin:0;color:#356453;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">摘引</span></p><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">先把</span><span leaf="" style="background-color:#E5DDF4;color:#302B43;font-weight:700;padding:1px 4px;border-radius:3px;">入门路线</span><span leaf="">说清，再回答第二层问题。</span></p><p style="margin:0;color:#302B43;font-size:13px;line-height:1.9;font-weight:400;margin-top:6px;"><span leaf="">引语出处占位</span></p>
</section>
</section>
```

### 高密度正文

```html
<section style="margin:0 0 27px;">
<p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">同一段只保留</span><span leaf="" style="background-color:#E5DDF4;color:#302B43;font-weight:700;padding:1px 4px;border-radius:3px;">入门路线</span><span leaf="">和</span><span leaf="" style="background-color:#E5DDF4;color:#302B43;font-weight:700;padding:1px 4px;border-radius:3px;">实践路线</span><span leaf="">两处线索，其他说明写成短段。</span></p>
</section>
```

### 复查清单

```html
<section style="margin:0 0 27px;">
<p style="margin:0;color:#3D336B;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">交付前核对</span></p><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">□ 查过</span><span leaf="" style="font-weight:700;">入门路线</span><span leaf="">的范围。</span></p><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">□ 写清</span><span leaf="" style="background-color:#E5DDF4;color:#302B43;font-weight:700;padding:1px 4px;border-radius:3px;">深入路线</span><span leaf="">的说明。</span></p>
</section>
```

### 代码摘录

```html
<section style="margin:0 0 27px;">
<section style="padding:10px 13px;background-color:#3D336B;border-left:2px solid #356453;border-radius:8px;">
<p style="margin:0;color:#FFFFFF;font-size:13px;line-height:1.9;font-weight:650;margin-bottom:7px;"><span leaf="">等宽摘录</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">label = "sample"</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">　　state = "ready"</span></p>
</section>
</section>
```

### 页尾收束

```html
<section style="margin:0 0 27px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DFD9EF;">
<p style="margin:0;color:#3D336B;font-size:12px;line-height:1.9;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">收尾</span></p><h3 style="margin:0 0 6px;color:#3D336B;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">读完记住一件事</span></h3><p style="margin:0;color:#302B43;font-size:17px;line-height:1.9;font-weight:400;"><span leaf="">先根据自己的情况确认</span><span leaf="" style="font-weight:700;">入门路线</span><span leaf="">。</span></p>
</section>
</section>
```

## 3. 文章骨架

整体地图 → 按目标分路线 → 子主题分组 → 选定组内起点 → 补充和延伸。

用总地图展示分组关系。正文给出入门、实践和深入路径，每组包含目标、起点和可跳读材料。 可见导读按来稿保留，通常随题头或第一组区块出现。使用对应的文章配方替换骨架中的占位段落，并安排可选区块。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:22px 20px 16px;background-color:#FFFFFF;color:#302B43;font-family:'Songti SC',STSong,SimSun,serif;font-size:17px;line-height:1.9;letter-spacing:0.5px;overflow-wrap:break-word;">
  <p style="margin:0;"><span leaf="">文章区块占位</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 知识导览 | 总图起页、三路概览、入门路线、起点资源卡 | 路线回看、来源与整理者 |
| 专题合集 | 总图起页、实践路线、主题簇、专题收束 | 同组资源、辅助材料 |
| 学习目录 | 目标选择、深入路线、资源选择对照、阅读准备 | 材料格式注、完读检查 |

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 文章标题 / front matter title | 总图起页 |
| 二级或三级标题 | 按紫藤主题排章节。原稿给出多条学习或行动路线时可用「三路概览」。 |
| 普通段落 | 高密度正文 |
| 正文引用 / 引言 | 点睛短引 |
| 加粗、关键词下划线、关键词高亮 | 两种关键词强调。按语义保留原作者的强调 |
| 代码围栏 | 原稿是多行代码或命令时用「代码摘录」。逐行保留原代码。 |
| 行内代码 | 同段使用主题等宽 leaf，沿用段落字号和原字符。 |
| 图片 / GIF / 图注 | 相关插图 |
| 表格 | 资源选择对照 |
| 无序 / 有序 / 勾选列表 | 按第四节配方选条目区，保留原顺序、缩进和完成状态 |
| 分隔线 / 引导标签 | 三路概览的风格，保持章节之间留白 |
| 链接或参考材料 | 保留来源名称和与原稿的对应关系，按排版规范处理链接 |
| 作者、来源与结尾 | 专题收束 |
