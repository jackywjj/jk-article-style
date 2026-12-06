# 蓝线观察报告

由结论、对照证据和统计口径贯穿的数据报告。适用于数据复盘、横向测评、行业观察。

[查看全部 48 个样张](../article-style-demo/theme-previews/theme-classic-blue-report.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#173E68` |
| 浅底 | `#F0F2F4` |
| 点睛色 | `#805900` |
| 正文色 | `#202832` |
| 分隔线 | `#D2D9E1` |
| 页面底色 | `#FFFFFF` |
| 反白色 | `#FFFFFF` |
| 关键词浅底 | `#DCE6F0` |
| 浅底关键词文字 | `#202832` |
| 字体栈 | `-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif` |
| 正文 | `17px / 1.8` |
| 版心与内距 | `677px / 22px 20px 16px` |
| 常规圆角 | `2px` |
| 字距 | `0.5px` |

## 2. 组件 HTML

示例用来确认阅读层级。按来稿替换示例文字、数据和图片地址，保留内联布局与 leaf；没有的栏目按配方省略。组件顺序以第三、四节为准。

### 两种关键词强调

浅底只给决定读者理解或操作的重点。其他要点可用纯粗体，沿用所在段落文字色。

```html
<span leaf="" style="background-color:#DCE6F0;color:#202832;font-weight:700;padding:1px 4px;border-radius:3px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 结论式报头

```html
<section style="margin:0 0 22px;">
<section style="padding:16px 17px;background-color:#173E68;border-top:4px solid #805900;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#FFFFFF;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">结论先读</span></p><p style="margin:0;font-size:24px;line-height:1.45;color:#FFFFFF;font-weight:700;"><span leaf="">报告标题占位</span></p><p style="margin:0;font-size:14px;line-height:1.8;color:#FFFFFF;font-weight:400;margin-top:6px;"><span leaf="">结论与适用范围占位。</span></p>
</section>
</section>
```

### 研究题名与范围

```html
<section style="margin:0 0 22px;">
<section style="padding:9px 0;border-bottom:2px solid #173E68;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#173E68;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">观察范围　｜　样本说明</span></p><p style="margin:0;font-size:24px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">观察主题占位</span></p><p style="margin:0;font-size:14px;line-height:1.8;color:#173E68;font-weight:400;margin-top:4px;"><span leaf="">时间范围占位　｜　版本占位</span></p>
</section>
</section>
```

### 一页摘要

```html
<section style="margin:0 0 22px;">
<section style="padding:12px 14px;background-color:#F0F2F4;border-top:2px solid #173E68;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#173E68;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">摘要</span></p><p style="margin:0;font-size:21px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">核心发现占位</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;margin-top:5px;"><span leaf="">用</span><span leaf="" style="font-weight:700;">发现摘要</span><span leaf="">交代范围，再指出对照维度。</span></p>
</section>
</section>
```

### 证据导航

```html
<section style="margin:0 0 22px;">
<section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">主要发现</span></p><p style="margin:0;font-size:14px;line-height:1.8;color:#173E68;font-weight:400;"><span leaf="">关键结论占位</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D2D9E1;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">数据对照</span></p><p style="margin:0;font-size:14px;line-height:1.8;color:#173E68;font-weight:400;"><span leaf="">核心指标占位</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D2D9E1;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">口径附注</span></p><p style="margin:0;font-size:14px;line-height:1.8;color:#173E68;font-weight:400;"><span leaf="">样本与单位占位</span></p>
</section>
</section>
```

### 头图趋势

```html
<section style="margin:0 0 22px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="560" height="190" alt="报告趋势图占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.8;color:#173E68;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">趋势头图和统计范围占位</span></p>
</section>
</section>
```

### 单项总指标

```html
<section style="margin:0 0 22px;">
<section style="background-color:#F0F2F4;padding:12px 13px;border-bottom:2px solid #173E68;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#173E68;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">主要指标占位</span></p><p style="margin:0;font-size:24px;line-height:1.45;color:#173E68;font-weight:700;font-variant-numeric:tabular-nums;"><span leaf="">７２％</span></p><p style="margin:0;font-size:14px;line-height:1.8;color:#173E68;font-weight:400;"><span leaf="">样例数值　｜　对象与单位占位</span></p>
</section>
</section>
```

### 基准与本期

```html
<section style="margin:0 0 22px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#F0F2F4;color:#173E68;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">指标</span></th><th style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#F0F2F4;color:#173E68;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">基准期</span></th><th style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#F0F2F4;color:#173E68;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">本期</span></th></tr></thead><tbody><tr><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">项甲</span></td><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">６０％</span></td><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">７２％</span></td></tr><tr><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">项乙</span></td><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">４０％</span></td><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">４２％</span></td></tr></tbody></table>
</section>
```

### 结论与证据行

```html
<section style="margin:0 0 22px;">
<section style="padding:9px 0 9px 13px;border-left:2px solid #D2D9E1;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#173E68;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">观察发现</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">这一期观察到</span><span leaf="" style="font-weight:700;">指标变化</span><span leaf="">。</span></p><p style="margin:0;font-size:14px;line-height:1.8;color:#173E68;font-weight:400;margin-top:5px;"><span leaf="">来源与行号占位</span></p>
</section>
</section>
```

### 变化量单独报数

```html
<section style="margin:0 0 22px;">
<section style="padding:10px 12px;border-bottom:1px solid #D2D9E1;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#173E68;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">变化量占位</span></p><p style="margin:0;font-size:23px;line-height:1.45;color:#805900;font-weight:700;"><span leaf="">＋１２ 个百分点</span></p><p style="margin:0;font-size:14px;line-height:1.8;color:#173E68;font-weight:400;"><span leaf="">差值口径　｜　样例区间</span></p>
</section>
</section>
```

### 分组观测矩阵

```html
<section style="margin:0 0 22px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#F0F2F4;color:#173E68;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">分组</span></th><th style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#F0F2F4;color:#173E68;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">样本数</span></th><th style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#F0F2F4;color:#173E68;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">表现</span></th><th style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#F0F2F4;color:#173E68;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">口径</span></th></tr></thead><tbody><tr><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">甲组</span></td><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">３６</span></td><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">较高</span></td><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">一致</span></td></tr><tr><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">乙组</span></td><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">２８</span></td><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">持平</span></td><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">一致</span></td></tr></tbody></table>
</section>
```

### 异常记录表

```html
<section style="margin:0 0 22px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#F0F2F4;color:#173E68;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">区段</span></th><th style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#F0F2F4;color:#173E68;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">情况</span></th><th style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#F0F2F4;color:#173E68;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">处理</span></th></tr></thead><tbody><tr><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">区段甲</span></td><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">缺一项</span></td><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">保留空值</span></td></tr><tr><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">区段乙</span></td><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">口径变动</span></td><td style="padding:8px 6px;border-bottom:1px solid #D2D9E1;background-color:#FFFFFF;color:#202832;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">另行说明</span></td></tr></tbody></table>
</section>
```

### 观察时间线

```html
<section style="margin:0 0 22px;">
<section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">观测前</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">记录</span><span leaf="" style="font-weight:700;">原始口径</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D2D9E1;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">观测中</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">登记</span><span leaf="" style="background-color:#DCE6F0;color:#202832;font-weight:700;padding:1px 4px;border-radius:3px;">变化节点</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D2D9E1;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">观测后</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">统一</span><span leaf="" style="font-weight:700;">校验结果</span><span leaf="">。</span></p>
</section>
</section>
```

### 来源原话

```html
<section style="margin:0 0 22px;">
<section style="padding:9px 0 9px 13px;border-left:2px solid #D2D9E1;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#173E68;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">来源摘引</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">这里摘录</span><span leaf="" style="font-weight:700;">观察材料原话</span><span leaf="">。</span></p><p style="margin:0;font-size:14px;line-height:1.8;color:#173E68;font-weight:400;margin-top:5px;"><span leaf="">摘录出处或编号占位</span></p>
</section>
</section>
```

### 样本偏差警示

```html
<section style="margin:0 0 22px;">
<section style="padding:10px 12px;border-left:3px solid #805900;background-color:#F0F2F4;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#805900;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">数据边界</span></p><p style="margin:0;font-size:18px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">留意样本可比性</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">口径变化使</span><span leaf="" style="background-color:#DCE6F0;color:#202832;font-weight:700;padding:1px 4px;border-radius:3px;">跨期比较</span><span leaf="">只能作为参考。</span></p>
</section>
</section>
```

### 图表与图注

```html
<section style="margin:0 0 22px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="470" height="220" alt="静态数据图占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.8;color:#173E68;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">示意图　｜　统计范围和单位占位</span></p>
</section>
</section>
```

### 上下对照图

```html
<section style="margin:0 0 22px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="300" height="220" alt="基准图占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.8;color:#173E68;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">基准图占位</span></p>
</section><section>
<span leaf=""><img src="{图片地址2}" width="300" height="220" alt="本期图占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.8;color:#173E68;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">本期图占位</span></p>
</section>
</section>
```

### 深底统计片段

```html
<section style="margin:0 0 22px;">
<section style="padding:12px 14px;background-color:#173E68;border-left:2px solid #805900;border-radius:2px;">
<p style="margin:0;font-size:13px;line-height:1.8;color:#FFFFFF;font-weight:650;margin-bottom:6px;"><span leaf="">统计片段</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.7;color:#FFFFFF;overflow-wrap:break-word;">scores = [60, 72]</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.7;color:#FFFFFF;overflow-wrap:break-word;">delta = scores[1] - scores[0]</span></p>
</section>
</section>
```

### 证据强度对照

```html
<section style="margin:0 0 22px;">
<section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">直接证据</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">收录</span><span leaf="" style="background-color:#DCE6F0;color:#202832;font-weight:700;padding:1px 4px;border-radius:3px;">同口径记录</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D2D9E1;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">间接证据</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">保留</span><span leaf="" style="background-color:#DCE6F0;color:#202832;font-weight:700;padding:1px 4px;border-radius:3px;">旁证说明</span><span leaf="">。</span></p>
</section>
</section>
```

### 事实与解释

```html
<section style="margin:0 0 22px;">
<section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">已观察到</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">写明</span><span leaf="" style="background-color:#DCE6F0;color:#202832;font-weight:700;padding:1px 4px;border-radius:3px;">直接观测结果</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D2D9E1;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">可能原因</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">保留</span><span leaf="" style="background-color:#DCE6F0;color:#202832;font-weight:700;padding:1px 4px;border-radius:3px;">解释依据和待核验项</span><span leaf="">。</span></p>
</section>
</section>
```

### 口径复核清单

```html
<section style="margin:0 0 22px;">
<section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">□　范围</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">核对</span><span leaf="" style="font-weight:700;">样本边界</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D2D9E1;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">□　单位</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">核对</span><span leaf="" style="font-weight:700;">数据量纲</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D2D9E1;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">□　来源</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">核对</span><span leaf="" style="background-color:#DCE6F0;color:#202832;font-weight:700;padding:1px 4px;border-radius:3px;">原始记录</span><span leaf="">。</span></p>
</section>
</section>
```

### 读数问答

```html
<section style="margin:0 0 22px;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#173E68;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">问　两个比率能直接比较吗？</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">先确认</span><span leaf="" style="font-weight:700;">分母含义</span><span leaf="">及有效样本是否一致。</span></p>
</section>
```

### 未解问题

```html
<section style="margin:0 0 22px;">
<section style="padding:9px 0 9px 13px;border-left:2px solid #D2D9E1;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#173E68;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">待复核</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">仍缺少</span><span leaf="" style="background-color:#DCE6F0;color:#202832;font-weight:700;padding:1px 4px;border-radius:3px;">下一期观测</span><span leaf="">。</span></p><p style="margin:0;font-size:14px;line-height:1.8;color:#173E68;font-weight:400;margin-top:5px;"><span leaf="">补充材料占位</span></p>
</section>
</section>
```

### 来源与口径脚注

```html
<section style="margin:0 0 22px;">
<section style="padding:8px 0;border-top:1px solid #D2D9E1;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#173E68;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">来源和口径</span></p><p style="margin:0;font-size:14px;line-height:1.8;color:#173E68;font-weight:400;"><span leaf="">数据来源、转换依据与计算方法占位</span></p>
</section>
</section>
```

### 三行结语

```html
<section style="margin:0 0 22px;">
<section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">已知</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">回扣</span><span leaf="" style="font-weight:700;">主要发现</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D2D9E1;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">待证</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">保留</span><span leaf="" style="font-weight:700;">待核验问题</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D2D9E1;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#173E68;font-weight:700;"><span leaf="">接下来</span></p><p style="margin:0;font-size:17px;line-height:1.8;color:#202832;font-weight:400;"><span leaf="">跟踪</span><span leaf="" style="background-color:#DCE6F0;color:#202832;font-weight:700;padding:1px 4px;border-radius:3px;">后续变化</span><span leaf="">。</span></p>
</section>
</section>
```

## 3. 文章骨架

结论式报头 → 一页摘要与单项指标 → 基准和本期 → 分组证据与事实解释 → 局限和统计口径 → 后续观察。

高密度证据报告。系统黑体、蓝色横向信号线、矩形指标和行式对照。读者先看到主要发现，再顺着可比数据、证据来源和口径判断结论。 可见导读按来稿保留，通常随题头或第一组区块出现。使用对应的文章配方替换骨架中的占位段落，并安排可选区块。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:22px 20px 16px;background-color:#FFFFFF;color:#202832;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.8;letter-spacing:0.5px;overflow-wrap:break-word;">
  <p style="margin:0;"><span leaf="">文章区块占位</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 数据复盘 | 一页摘要、单项总指标、基准与本期、来源与口径脚注 | 变化量单独报数、口径复核清单 |
| 横向测评 | 研究题名与范围、分组观测矩阵、证据强度对照 | 上下对照图、样本偏差警示 |
| 行业观察 | 结论式报头、结论与证据行、事实与解释、三行结语 | 观察时间线、未解问题 |

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 文章标题 / front matter title | 结论式报头 |
| 二级或三级标题 | 用蓝线主题字级与主色分别排章节标题、次级标题。 |
| 普通段落 | 17px、1.8 行高的报告正文，按原稿逐段排。 |
| 原稿已有的发现摘要或导语 | 原稿提供核心发现与摘要时用「一页摘要」。普通导语独立成段。 |
| 正文引用 | 「来源原话」，保留引用位置和原有出处。 |
| 加粗、关键词下划线、关键词高亮 | 两种关键词强调。按语义保留原作者的强调 |
| 代码围栏 | 围栏用「深底统计片段」。逐行保留原代码。 |
| 行内代码 | 同段使用主题等宽 leaf，沿用段落字号和原字符。 |
| 图片 / GIF / 图注 | 原稿头图用「头图趋势」，正文图用「图表与图注」，成对对照图用「上下对照图」。无图注时省略图注。 |
| 表格 | 按字段用「基准与本期」「分组观测矩阵」或「异常记录表」。其他表格沿用主题表格样式和原稿列关系。 |
| 无序 / 有序 / 勾选列表 | 按第四节配方选条目区，保留原顺序、缩进和完成状态 |
| 分隔线 / 引导标签 | 一页摘要的风格，保持章节之间留白 |
| 链接或参考材料 | 保留来源名称和与原稿的对应关系，按排版规范处理链接 |
| 作者、来源与结尾 | 署名按原稿位置保留，统计来源与口径用「来源与口径脚注」。原稿结尾含已知、待证和后续观察时用「三行结语」，其余用主题正文收束。 |
