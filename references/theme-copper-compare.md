# 铜青双案

从同一维度读两个方案，最后按适用情境作选择。适用于工具选型、方案评估、前后对照。

[查看全部 48 个样张](../article-style-demo/theme-previews/theme-copper-compare.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#164E53` |
| 浅底 | `#EDF6F4` |
| 点睛色 | `#A94729` |
| 正文色 | `#24363A` |
| 分隔线 | `#CFDEDC` |
| 页面底色 | `#FFFFFF` |
| 反白色 | `#FFFFFF` |
| 关键词浅底 | `#D5E8E3` |
| 浅底关键词文字 | `#24363A` |
| 字体栈 | `-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif` |
| 正文 | `17px / 1.85` |
| 版心与内距 | `677px / 22px 20px 16px` |
| 常规圆角 | `0px` |
| 字距 | `0.5px` |

## 2. 组件 HTML

示例用来确认阅读层级。按来稿替换示例文字、数据和图片地址，保留内联布局与 leaf；没有的栏目按配方省略。组件顺序以第三、四节为准。

### 两种关键词强调

浅底只给决定读者理解或操作的重点。其他要点可用纯粗体，沿用所在段落文字色。

```html
<span leaf="" style="background-color:#D5E8E3;color:#24363A;font-weight:700;padding:1px 4px;border-radius:3px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 比较封页

```html
<section style="margin:0 0 24px;">
<section style="padding:16px 15px;border-top:3px solid #164E53;border-bottom:3px solid #A94729;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">换书日 · 两种入场方案</span></p><h2 style="margin:0 0 6px;color:#164E53;font-size:24px;line-height:1.45;font-weight:700;"><span leaf="">自由入场，还是分时入场？</span></h2><section style="width:30px;height:2px;font-size:0;line-height:0;background-color:#A94729;margin:7px 0 10px;">
<span leaf=""><br></span>
</section><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">两种方式都保留</span><span leaf="" style="font-weight:700;">自主换书</span><span leaf="">。区别在什么时候到、现场怎么等。</span></p>
</section>
</section>
```

### 相同前提

```html
<section style="margin:0 0 24px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #CFDEDC;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">可比条件</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">共同目标与限制</span></h3><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">比较采用</span><span leaf="" style="background-color:#D5E8E3;color:#24363A;font-weight:700;padding:1px 4px;border-radius:3px;">同一场地</span><span leaf="">、</span><span leaf="" style="font-weight:700;">同一场次人数</span><span leaf="">和相同交换数量。</span></p>
</section>
</section>
```

### 首组对照

```html
<section style="margin:0 0 24px;">
<section style="padding:8px 0 4px;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">维度一 · 到场弹性</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">读者什么时候来</span></h3><section style="padding:9px 13px;margin:7px 0;background-color:#EDF6F4;border-left:3px solid #164E53;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">甲｜自由入场</span></p><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">在</span><span leaf="" style="font-weight:700;">开放时段内</span><span leaf="">任意抵达，安排更灵活。</span></p>
</section><section style="padding:9px 13px;border:1px solid #CFDEDC;border-left:3px solid #A94729;">
<p style="margin:0;color:#A94729;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">乙｜分时入场</span></p><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">按</span><span leaf="" style="font-weight:700;">选定的半小时段</span><span leaf="">到场，时段更明确。</span></p>
</section>
</section>
</section>
```

### 吞吐对照

```html
<section style="margin:0 0 24px;">
<section style="padding:8px 0 4px;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">维度二 · 高峰处理</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">同一时间来了很多人</span></h3><section style="padding:9px 13px;margin:7px 0;background-color:#EDF6F4;border-left:3px solid #164E53;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">甲｜自由入场</span></p><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">高峰由</span><span leaf="" style="font-weight:700;">现场等候区</span><span leaf="">容纳。</span></p>
</section><section style="padding:9px 13px;border:1px solid #CFDEDC;border-left:3px solid #A94729;">
<p style="margin:0;color:#A94729;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">乙｜分时入场</span></p><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">用</span><span leaf="" style="font-weight:700;">每段入场量</span><span leaf="">分散集中到场。</span></p>
</section>
</section>
</section>
```

### 代价对照

```html
<section style="margin:0 0 24px;">
<section style="padding:8px 0 4px;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">维度三 · 准备成本</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">谁多做一步</span></h3><section style="padding:9px 13px;margin:7px 0;background-color:#EDF6F4;border-left:3px solid #164E53;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">甲｜自由入场</span></p><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">读者没有</span><span leaf="" style="background-color:#D5E8E3;color:#24363A;font-weight:700;padding:1px 4px;border-radius:3px;">提前登记</span><span leaf="">负担，组织者要准备现场引导。</span></p>
</section><section style="padding:9px 13px;border:1px solid #CFDEDC;border-left:3px solid #A94729;">
<p style="margin:0;color:#A94729;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">乙｜分时入场</span></p><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">读者要做</span><span leaf="" style="font-weight:700;">时段选择</span><span leaf="">，组织者也要处理取消和改期。</span></p>
</section>
</section>
</section>
```

### 人群选择

```html
<section style="margin:0 0 24px;">
<section style="padding:11px 13px;background-color:#EDF6F4;border-radius:0px;border-left:3px solid #A94729;">
<p style="margin:0;color:#A94729;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">选择规则</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">按你的限制决定</span></h3><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="" style="font-weight:700;">时间不确定</span><span leaf="">适合自由入场；</span><span leaf="" style="background-color:#D5E8E3;color:#24363A;font-weight:700;padding:1px 4px;border-radius:3px;">不想遇上峰值</span><span leaf="">可以选择分时入场。</span></p>
</section>
</section>
```

### 风险对照

```html
<section style="margin:0 0 24px;">
<section style="padding:8px 0 4px;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">风险 · 边界</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">哪种方式更依赖场地</span></h3><section style="padding:9px 13px;margin:7px 0;background-color:#EDF6F4;border-left:3px solid #164E53;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">甲｜自由入场</span></p><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">需要足够</span><span leaf="" style="font-weight:700;">等候空间</span><span leaf="">。</span></p>
</section><section style="padding:9px 13px;border:1px solid #CFDEDC;border-left:3px solid #A94729;">
<p style="margin:0;color:#A94729;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">乙｜分时入场</span></p><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">更依赖</span><span leaf="" style="font-weight:700;">时段兑现</span><span leaf="">。</span></p>
</section>
</section>
</section>
```

### 基线对照

```html
<section style="margin:0 0 24px;">
<section style="padding:8px 0 4px;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">基线</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">改变前后</span></h3><section style="padding:9px 13px;margin:7px 0;background-color:#EDF6F4;border-left:3px solid #164E53;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">原方案</span></p><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">按</span><span leaf="" style="background-color:#D5E8E3;color:#24363A;font-weight:700;padding:1px 4px;border-radius:3px;">开放时段</span><span leaf="">现场到场。</span></p>
</section><section style="padding:9px 13px;border:1px solid #CFDEDC;border-left:3px solid #A94729;">
<p style="margin:0;color:#A94729;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">调整后</span></p><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">增加</span><span leaf="" style="background-color:#D5E8E3;color:#24363A;font-weight:700;padding:1px 4px;border-radius:3px;">预约时段</span><span leaf="">以控制重叠。</span></p>
</section>
</section>
</section>
```

### 权衡卡

```html
<section style="margin:0 0 24px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #CFDEDC;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">取舍</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">优先看最难更改的约束</span></h3><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">用</span><span leaf="" style="font-weight:700;">场地限制</span><span leaf="">和读者时间灵活性确定取舍。</span></p>
</section>
</section>
```

### 边界说明

```html
<section style="margin:0 0 24px;">
<section style="padding:11px 13px;background-color:#EDF6F4;border-radius:0px;border-left:1px solid #CFDEDC;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">边界</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">适合什么规模</span></h3><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">只对</span><span leaf="" style="background-color:#D5E8E3;color:#24363A;font-weight:700;padding:1px 4px;border-radius:3px;">同一场地和人数范围</span><span leaf="">有效。</span></p>
</section>
</section>
```

### 证据对应

```html
<section style="margin:0 0 24px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #CFDEDC;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">依据</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">同条件观察</span></h3><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">把</span><span leaf="" style="background-color:#D5E8E3;color:#24363A;font-weight:700;padding:1px 4px;border-radius:3px;">峰值时间</span><span leaf="">与对应场地信息并排说明。</span></p>
</section>
</section>
```

### 差异说明

```html
<section style="margin:0 0 24px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #CFDEDC;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">差异</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">真正变的是到场顺序</span></h3><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">用</span><span leaf="" style="font-weight:700;">登记方式</span><span leaf="">标出变化。</span></p>
</section>
</section>
```

### 场景换位

```html
<section style="margin:0 0 24px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #CFDEDC;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">场景</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">换到更大的场地会怎样</span></h3><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">重新评估</span><span leaf="" style="background-color:#D5E8E3;color:#24363A;font-weight:700;padding:1px 4px;border-radius:3px;">等候空间</span><span leaf="">。</span></p>
</section>
</section>
```

### 决定记录

```html
<section style="margin:0 0 24px;">
<section style="padding:11px 13px;background-color:#EDF6F4;border-radius:0px;border-left:1px solid #CFDEDC;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">决策</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">写下选择依据</span></h3><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">保留</span><span leaf="" style="font-weight:700;">优先限制</span><span leaf="">和未选择原因。</span></p>
</section>
</section>
```

### 变化记录

```html
<section style="margin:0 0 24px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #CFDEDC;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">过程</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">两种方案怎样交接</span></h3><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">记录</span><span leaf="" style="background-color:#D5E8E3;color:#24363A;font-weight:700;padding:1px 4px;border-radius:3px;">切换条件</span><span leaf="">和对外说明。</span></p>
</section>
</section>
```

### 比较矩阵

```html
<section style="margin:0 0 24px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #CFDEDC;background-color:#EDF6F4;color:#164E53;overflow-wrap:break-word;text-align:left;"><span leaf="">记录项</span></th><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #CFDEDC;background-color:#EDF6F4;color:#164E53;overflow-wrap:break-word;text-align:left;"><span leaf="">如何查</span></th><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #CFDEDC;background-color:#EDF6F4;color:#164E53;overflow-wrap:break-word;text-align:left;"><span leaf="">何时有用</span></th></tr></thead><tbody><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #CFDEDC;background-color:#FFFFFF;color:#24363A;overflow-wrap:break-word;text-align:left;"><span leaf="">到场弹性</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #CFDEDC;background-color:#FFFFFF;color:#24363A;overflow-wrap:break-word;text-align:left;"><span leaf="">篇首条目</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #CFDEDC;background-color:#FFFFFF;color:#24363A;overflow-wrap:break-word;text-align:left;"><span leaf="">先确认</span></td></tr><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #CFDEDC;background-color:#FFFFFF;color:#24363A;overflow-wrap:break-word;text-align:left;"><span leaf="">现场等待</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #CFDEDC;background-color:#FFFFFF;color:#24363A;overflow-wrap:break-word;text-align:left;"><span leaf="">正文区块</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #CFDEDC;background-color:#FFFFFF;color:#24363A;overflow-wrap:break-word;text-align:left;"><span leaf="">需细读</span></td></tr><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #CFDEDC;background-color:#FFFFFF;color:#24363A;overflow-wrap:break-word;text-align:left;"><span leaf="">登记成本</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #CFDEDC;background-color:#FFFFFF;color:#24363A;overflow-wrap:break-word;text-align:left;"><span leaf="">末尾说明</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #CFDEDC;background-color:#FFFFFF;color:#24363A;overflow-wrap:break-word;text-align:left;"><span leaf="">再核对</span></td></tr></tbody></table>
</section>
```

### 相关插图

```html
<section style="margin:0 0 24px;">
<span leaf=""><img src="{{图片地址}}" width="470" height="160" alt="权衡维度图示" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;color:#24363A;font-size:13px;line-height:1.85;font-weight:400;text-align:center;margin-top:7px;"><span leaf="">权衡维度图示</span></p>
</section>
```

### 小图和图注

```html
<section style="margin:0 0 24px;">
<span leaf=""><img src="{{图片地址}}" width="190" height="102" alt="观察记录局部图示" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;color:#24363A;font-size:13px;line-height:1.85;font-weight:400;text-align:center;margin-top:7px;"><span leaf="">观察记录局部图示</span></p>
</section>
```

### 图片待补卡

```html
<section style="margin:0 0 24px;">
<section style="padding:11px 13px;background-color:#EDF6F4;border-radius:0px;border-left:1px solid #CFDEDC;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">素材位</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">一处待确认的图像</span></h3><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">待补一张用于说明</span><span leaf="" style="background-color:#D5E8E3;color:#24363A;font-weight:700;padding:1px 4px;border-radius:3px;">到场弹性</span><span leaf="">的图。</span></p>
</section>
</section>
```

### 点睛短引

```html
<section style="margin:0 0 24px;">
<section style="padding:11px 13px;background-color:#EDF6F4;border-left:2px solid #A94729;">
<p style="margin:0;color:#A94729;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">摘引</span></p><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">先把</span><span leaf="" style="background-color:#D5E8E3;color:#24363A;font-weight:700;padding:1px 4px;border-radius:3px;">到场弹性</span><span leaf="">说清，再回答第二层问题。</span></p><p style="margin:0;color:#24363A;font-size:13px;line-height:1.85;font-weight:400;margin-top:6px;"><span leaf="">引语出处占位</span></p>
</section>
</section>
```

### 高密度正文

```html
<section style="margin:0 0 24px;">
<p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">同一段只保留</span><span leaf="" style="background-color:#D5E8E3;color:#24363A;font-weight:700;padding:1px 4px;border-radius:3px;">到场弹性</span><span leaf="">和</span><span leaf="" style="background-color:#D5E8E3;color:#24363A;font-weight:700;padding:1px 4px;border-radius:3px;">现场等待</span><span leaf="">两处线索，其他说明写成短段。</span></p>
</section>
```

### 复查清单

```html
<section style="margin:0 0 24px;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">交付前核对</span></p><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">□ 查过</span><span leaf="" style="font-weight:700;">到场弹性</span><span leaf="">的范围。</span></p><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">□ 写清</span><span leaf="" style="background-color:#D5E8E3;color:#24363A;font-weight:700;padding:1px 4px;border-radius:3px;">登记成本</span><span leaf="">的说明。</span></p>
</section>
```

### 代码摘录

```html
<section style="margin:0 0 24px;">
<section style="padding:10px 13px;background-color:#164E53;border-left:2px solid #A94729;border-radius:0px;">
<p style="margin:0;color:#FFFFFF;font-size:13px;line-height:1.85;font-weight:650;margin-bottom:7px;"><span leaf="">等宽摘录</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">label = "sample"</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">　　state = "ready"</span></p>
</section>
</section>
```

### 页尾收束

```html
<section style="margin:0 0 24px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #CFDEDC;">
<p style="margin:0;color:#164E53;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">收尾</span></p><h3 style="margin:0 0 6px;color:#164E53;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">读完记住一件事</span></h3><p style="margin:0;color:#24363A;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">先根据自己的情况确认</span><span leaf="" style="font-weight:700;">到场弹性</span><span leaf="">。</span></p>
</section>
</section>
```

## 3. 文章骨架

交代选择问题 → 可比条件 → 逐维度读甲乙 → 权衡与限制 → 按情境选择。

先交代可比条件，正文按维度排列，每个维度下紧邻方案甲和乙。尾段给出依情境选择的建议。 可见导读按来稿保留，通常随题头或第一组区块出现。使用对应的文章配方替换骨架中的占位段落，并安排可选区块。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:22px 20px 16px;background-color:#FFFFFF;color:#24363A;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.85;letter-spacing:0.5px;overflow-wrap:break-word;">
  <p style="margin:0;"><span leaf="">文章区块占位</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 工具选型 | 比较封页、相同前提、首组对照、人群选择 | 代价对照、决定记录 |
| 方案评估 | 比较封页、吞吐对照、风险对照、边界说明 | 证据对应、比较矩阵 |
| 前后对照 | 基线对照、差异说明、场景换位 | 变化记录、相关插图 |

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 文章标题 / front matter title | 比较封页 |
| 二级或三级标题 | 按铜青主题字级排标题。原稿明确列出同一组比较前提时才用「相同前提」。 |
| 普通段落 | 高密度正文 |
| 正文引用 / 引言 | 点睛短引 |
| 加粗、关键词下划线、关键词高亮 | 两种关键词强调。按语义保留原作者的强调 |
| 代码围栏 | 原稿是多行代码或命令时用「代码摘录」。逐行保留原代码。 |
| 行内代码 | 同段使用主题等宽 leaf，沿用段落字号和原字符。 |
| 图片 / GIF / 图注 | 相关插图 |
| 表格 | 比较矩阵 |
| 无序 / 有序 / 勾选列表 | 按第四节配方选条目区，保留原顺序、缩进和完成状态 |
| 分隔线 / 引导标签 | 相同前提的风格，保持章节之间留白 |
| 链接或参考材料 | 保留来源名称和与原稿的对应关系，按排版规范处理链接 |
| 作者、来源与结尾 | 页尾收束 |
