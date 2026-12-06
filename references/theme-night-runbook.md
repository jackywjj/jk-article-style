# 夜紫运行志

按时间和状态排布事件，归拢日志片段与验证证据。适用于系统变更、工程复盘、技术实验。

[查看全部 48 个样张](../article-style-demo/theme-previews/theme-night-runbook.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#C0B5F4` |
| 浅底 | `#EFECFA` |
| 点睛色 | `#CCE376` |
| 正文色 | `#ECEAF4` |
| 分隔线 | `#50476A` |
| 页面底色 | `#181524` |
| 暗卡底色 | `#252136` |
| 浅卡文字 | `#302740` |
| 关键词浅底 | `#E2DBF3` |
| 浅底关键词文字 | `#302740` |
| 字体栈 | `-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif` |
| 正文 | `17px / 1.8` |
| 版心与内距 | `677px / 22px 20px 16px` |
| 常规圆角 | `4px` |
| 字距 | `0.5px` |

## 2. 组件 HTML

示例用来确认阅读层级。按来稿替换示例文字、数据和图片地址，保留内联布局与 leaf；没有的栏目按配方省略。组件顺序以第三、四节为准。

### 两种关键词强调

浅底只给决定读者理解或操作的重点。其他要点可用纯粗体，沿用所在段落文字色。

```html
<span leaf="" style="background-color:#E2DBF3;color:#302740;font-weight:700;padding:1px 4px;border-radius:3px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 运行事件抬头

```html
<section style="margin:0 0 19px;">
<section style="padding:16px 14px;background-color:#252136;border-top:3px solid #CCE376;border-radius:4px;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#C0B5F4;font-weight:650;letter-spacing:0.05em;"><span leaf="">运行记录</span></p><h2 style="margin:0;color:#C0B5F4;font-size:24px;line-height:1.45;font-weight:700;margin:6px 0 8px;"><span leaf="">事件名称占位</span></h2><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">记录</span><span leaf="" style="background-color:#E2DBF3;color:#302740;font-weight:700;padding:1px 4px;border-radius:3px;">已观察到的状态</span><span leaf="">和本次时间范围。</span></p>
</section>
</section>
```

### 即时状态行

```html
<section style="margin:0 0 19px;">
<section style="padding:9px 12px;background-color:#252136;border-left:3px solid #CCE376;border-radius:4px;">
<p style="margin:0;font-size:13px;line-height:1.8;color:#CCE376;font-weight:700;font-family:Consolas,monospace;"><span leaf="">当前状态</span></p><h3 style="margin:0;color:#C0B5F4;font-size:18px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">记录状态占位</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">标明</span><span leaf="" style="font-weight:700;">状态生效时点</span><span leaf="">和可观察表现。</span></p>
</section>
</section>
```

### 首条时间记录

```html
<section style="margin:0 0 19px;">
<section style="padding:9px 0 10px 13px;border-left:2px solid #50476A;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#C0B5F4;font-weight:650;letter-spacing:0.05em;"><span leaf="">起点记录</span></p><h3 style="margin:0;color:#C0B5F4;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">变化首次出现</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">写清</span><span leaf="" style="background-color:#E2DBF3;color:#302740;font-weight:700;padding:1px 4px;border-radius:3px;">首个观察信号</span><span leaf="">。</span></p>
</section>
</section>
```

### 事件路由

```html
<section style="margin:0 0 19px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #50476A;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#C0B5F4;font-weight:650;letter-spacing:0.05em;"><span leaf="">索引</span></p><h3 style="margin:0;color:#C0B5F4;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">状态、时间、核验</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">先定位</span><span leaf="" style="background-color:#E2DBF3;color:#302740;font-weight:700;padding:1px 4px;border-radius:3px;">所处阶段</span><span leaf="">。</span></p>
</section>
</section>
```

### 第二条时间记录

```html
<section style="margin:0 0 19px;">
<section style="padding:9px 0 10px 13px;border-left:2px solid #50476A;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#C0B5F4;font-weight:650;letter-spacing:0.05em;"><span leaf="">后续事件</span></p><h3 style="margin:0;color:#C0B5F4;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">一次配置变化</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">注明</span><span leaf="" style="background-color:#E2DBF3;color:#302740;font-weight:700;padding:1px 4px;border-radius:3px;">动作记录</span><span leaf="">和条件。</span></p>
</section>
</section>
```

### 异常信号

```html
<section style="margin:0 0 19px;">
<section style="padding:9px 12px;background-color:#252136;border-left:3px solid #CCE376;border-radius:4px;">
<p style="margin:0;font-size:13px;line-height:1.8;color:#CCE376;font-weight:700;font-family:Consolas,monospace;"><span leaf="">需要观察</span></p><h3 style="margin:0;color:#C0B5F4;font-size:18px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">问题标记占位</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">突出</span><span leaf="" style="font-weight:700;">已记录的异常</span><span leaf="">及证据位置。</span></p>
</section>
</section>
```

### 恢复时间线

```html
<section style="margin:0 0 19px;">
<section style="padding:9px 0 10px 13px;border-left:2px solid #50476A;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#C0B5F4;font-weight:650;letter-spacing:0.05em;"><span leaf="">恢复记录</span></p><h3 style="margin:0;color:#C0B5F4;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">变化后的确认动作</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">记录</span><span leaf="" style="font-weight:700;">执行者的动作</span><span leaf="">。</span></p>
</section>
</section>
```

### 交班摘录

```html
<section style="margin:0 0 19px;">
<section style="padding:10px 12px;background-color:#EFECFA;border-radius:4px;">
<p style="margin:0;font-size:13px;line-height:1.8;color:#403267;font-weight:700;"><span leaf="">交接</span></p><h3 style="margin:0;color:#302740;font-size:18px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">接下来先看什么</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#302740;font-weight:400;"><span leaf="">交代</span><span leaf="" style="font-weight:700;">接手前的核对项</span><span leaf="">。</span></p>
</section>
</section>
```

### 环境记录

```html
<section style="margin:0 0 19px;">
<section style="padding:9px 0 10px 13px;border-left:2px solid #50476A;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#C0B5F4;font-weight:650;letter-spacing:0.05em;"><span leaf="">上下文</span></p><h3 style="margin:0;color:#C0B5F4;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">运行条件占位</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">记录</span><span leaf="" style="font-weight:700;">使用的配置范围</span><span leaf="">。</span></p>
</section>
</section>
```

### 手记正文

```html
<section style="margin:0 0 19px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#C0B5F4;font-weight:650;letter-spacing:0.05em;"><span leaf="">工程正文</span></p><h3 style="margin:0;color:#C0B5F4;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">事件影响描述</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">留存</span><span leaf="" style="background-color:#E2DBF3;color:#302740;font-weight:700;padding:1px 4px;border-radius:3px;">受影响情况</span><span leaf="">和观察依据。</span></p>
</section>
</section>
```

### 检查结果回执

```html
<section style="margin:0 0 19px;">
<section style="padding:9px 12px;background-color:#252136;border-left:3px solid #CCE376;border-radius:4px;">
<p style="margin:0;font-size:13px;line-height:1.8;color:#CCE376;font-weight:700;font-family:Consolas,monospace;"><span leaf="">检查通过</span></p><h3 style="margin:0;color:#C0B5F4;font-size:18px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">复验记录占位</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">用</span><span leaf="" style="font-weight:700;">复验条目</span><span leaf="">支撑状态。</span></p>
</section>
</section>
```

### 日志交叉验证

```html
<section style="margin:0 0 19px;">
<section style="padding:9px 0 10px 13px;border-left:2px solid #50476A;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#C0B5F4;font-weight:650;letter-spacing:0.05em;"><span leaf="">对照</span></p><h3 style="margin:0;color:#C0B5F4;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">两处记录如何对应</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">写清</span><span leaf="" style="font-weight:700;">相同事件编号</span><span leaf="">在哪里。</span></p>
</section>
</section>
```

### 回退说明

```html
<section style="margin:0 0 19px;">
<section style="padding:10px 12px;background-color:#EFECFA;border-radius:4px;">
<p style="margin:0;font-size:13px;line-height:1.8;color:#403267;font-weight:700;"><span leaf="">复核条件</span></p><h3 style="margin:0;color:#302740;font-size:18px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">是否需要重新验证</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#302740;font-weight:400;"><span leaf="">先查看</span><span leaf="" style="background-color:#E2DBF3;color:#302740;font-weight:700;padding:1px 4px;border-radius:3px;">回退条件记录</span><span leaf="">。</span></p>
</section>
</section>
```

### 排查过程

```html
<section style="margin:0 0 19px;">
<section style="padding:9px 0 10px 13px;border-left:2px solid #50476A;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#C0B5F4;font-weight:650;letter-spacing:0.05em;"><span leaf="">观察线索</span></p><h3 style="margin:0;color:#C0B5F4;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">核对先后顺序</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">从</span><span leaf="" style="background-color:#E2DBF3;color:#302740;font-weight:700;padding:1px 4px;border-radius:3px;">可重复的现象</span><span leaf="">开始。</span></p>
</section>
</section>
```

### 根因状态

```html
<section style="margin:0 0 19px;">
<section style="padding:9px 12px;background-color:#252136;border-left:3px solid #CCE376;border-radius:4px;">
<p style="margin:0;font-size:13px;line-height:1.8;color:#CCE376;font-weight:700;font-family:Consolas,monospace;"><span leaf="">原因暂定</span></p><h3 style="margin:0;color:#C0B5F4;font-size:18px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">当前解释占位</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">区分</span><span leaf="" style="font-weight:700;">已知事实</span><span leaf="">与解释。</span></p>
</section>
</section>
```

### 处理动作清单

```html
<section style="margin:0 0 19px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #50476A;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#C0B5F4;font-weight:650;letter-spacing:0.05em;"><span leaf="">动作</span></p><h3 style="margin:0;color:#C0B5F4;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">已执行的调整</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">分别注明</span><span leaf="" style="font-weight:700;">关键变化</span><span leaf="">和环境。</span></p>
</section>
</section>
```

### 证据列表

```html
<section style="margin:0 0 19px;">
<section style="padding:10px 12px;background-color:#EFECFA;border-radius:4px;">
<p style="margin:0;font-size:13px;line-height:1.8;color:#403267;font-weight:700;"><span leaf="">证据</span></p><h3 style="margin:0;color:#302740;font-size:18px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">可查的材料</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#302740;font-weight:400;"><span leaf="">留存</span><span leaf="" style="background-color:#E2DBF3;color:#302740;font-weight:700;padding:1px 4px;border-radius:3px;">操作记录</span><span leaf="">及采集时点。</span></p>
</section>
</section>
```

### 等待窗口

```html
<section style="margin:0 0 19px;">
<section style="padding:9px 0 10px 13px;border-left:2px solid #50476A;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#C0B5F4;font-weight:650;letter-spacing:0.05em;"><span leaf="">时间范围</span></p><h3 style="margin:0;color:#C0B5F4;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">等待后再验证</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">写明</span><span leaf="" style="background-color:#E2DBF3;color:#302740;font-weight:700;padding:1px 4px;border-radius:3px;">约定的复查条件</span><span leaf="">。</span></p>
</section>
</section>
```

### 值守署名

```html
<section style="margin:0 0 19px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #50476A;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#C0B5F4;font-weight:650;letter-spacing:0.05em;"><span leaf="">复核</span></p><h3 style="margin:0;color:#C0B5F4;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">撰写与核验占位</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">注明</span><span leaf="" style="background-color:#E2DBF3;color:#302740;font-weight:700;padding:1px 4px;border-radius:3px;">核验角色</span><span leaf="">。</span></p>
</section>
</section>
```

### 收束状态

```html
<section style="margin:0 0 19px;">
<section style="padding:9px 12px;background-color:#252136;border-left:3px solid #CCE376;border-radius:4px;">
<p style="margin:0;font-size:13px;line-height:1.8;color:#CCE376;font-weight:700;font-family:Consolas,monospace;"><span leaf="">结论</span></p><h3 style="margin:0;color:#C0B5F4;font-size:18px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">当前状态占位</span></h3><p style="margin:0;font-size:17px;line-height:1.8;color:#ECEAF4;font-weight:400;"><span leaf="">总结</span><span leaf="" style="font-weight:700;">已验证结果</span><span leaf="">和待跟问题。</span></p>
</section>
</section>
```

### 运行图图版

```html
<section style="margin:0 0 19px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="470" height="220" alt="运行图占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.8;color:#C0B5F4;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">运行图图注占位</span></p>
</section>
</section>
```

### 状态记录表

```html
<section style="margin:0 0 19px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th scope="col" style="border-bottom:1px solid #50476A;padding:8px 7px;text-align:left;background-color:#EFECFA;color:#28223A;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">记录</span></th><th scope="col" style="border-bottom:1px solid #50476A;padding:8px 7px;text-align:left;background-color:#EFECFA;color:#28223A;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">前态</span></th><th scope="col" style="border-bottom:1px solid #50476A;padding:8px 7px;text-align:left;background-color:#EFECFA;color:#28223A;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">后态</span></th></tr></thead><tbody><tr><td style="border-bottom:1px solid #50476A;padding:8px 7px;text-align:left;background-color:#181524;color:#ECEAF4;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">样本甲</span></td><td style="border-bottom:1px solid #50476A;padding:8px 7px;text-align:left;background-color:#181524;color:#ECEAF4;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">待观察</span></td><td style="border-bottom:1px solid #50476A;padding:8px 7px;text-align:left;background-color:#181524;color:#ECEAF4;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">已记录</span></td></tr><tr><td style="border-bottom:1px solid #50476A;padding:8px 7px;text-align:left;background-color:#181524;color:#ECEAF4;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">样本乙</span></td><td style="border-bottom:1px solid #50476A;padding:8px 7px;text-align:left;background-color:#181524;color:#ECEAF4;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">待核验</span></td><td style="border-bottom:1px solid #50476A;padding:8px 7px;text-align:left;background-color:#181524;color:#ECEAF4;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">已核验</span></td></tr></tbody></table>
</section>
```

### 终端样例

```html
<section style="margin:0 0 19px;">
<section style="padding:12px 13px;border-left:2px solid #CCE376;border-radius:4px;background-color:#252136;">
<p style="margin:0;font-size:13px;line-height:1.8;color:#ECEAF4;font-weight:650;margin-bottom:7px;"><span leaf="">终端样例</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#ECEAF4;overflow-wrap:break-word;">observe --sample "log"</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#ECEAF4;overflow-wrap:break-word;">　　--format text</span></p>
</section>
</section>
```

### 配置片段

```html
<section style="margin:0 0 19px;">
<section style="padding:12px 13px;border-left:2px solid #CCE376;border-radius:4px;background-color:#252136;">
<p style="margin:0;font-size:13px;line-height:1.8;color:#ECEAF4;font-weight:650;margin-bottom:7px;"><span leaf="">配置片段</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#ECEAF4;overflow-wrap:break-word;">state: "verified"</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#ECEAF4;overflow-wrap:break-word;">　　duration: 10</span></p>
</section>
</section>
```

## 3. 文章骨架

事件抬头 → 当前状态 → 时间线 → 证据与解释 → 复验结果 → 交接余项。

按时序追状态。暗场 `#181524` 承载状态条、事件轴和等宽日志，浅卡承载复核与交接。和蓝线观察报告相比，主线是事件发生顺序与状态的变化。 可见导读按来稿保留，通常随题头或第一组区块出现。使用对应的文章配方替换骨架中的占位段落，并安排可选区块。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:22px 20px 16px;background-color:#181524;color:#ECEAF4;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.8;letter-spacing:0.5px;overflow-wrap:break-word;">
  <p style="margin:0;"><span leaf="">文章区块占位</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 工程复盘 | 运行事件抬头、首条时间记录、异常信号、根因状态、收束状态 | 恢复时间线、证据列表 |
| 系统变更 | 即时状态行、第二条时间记录、配置片段、回退说明 | 终端样例、交班摘录 |
| 技术实验 | 环境记录、排查过程、日志交叉验证、检查结果回执 | 等待窗口、运行图图版 |

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 文章标题 / front matter title | 运行事件抬头 |
| 二级或三级标题 | 普通章节按夜紫主题标题字级排版。标题本身承担状态说明时才用「即时状态行」。 |
| 普通段落 | 手记正文 |
| 正文引用 / 引言 | 用夜紫主题字色与侧线保留引文。原稿有日志摘录或回执时再用相应组件。 |
| 加粗、关键词下划线、关键词高亮 | 两种关键词强调。按语义保留原作者的强调 |
| 代码围栏 | 原稿是多行代码或命令时用「终端样例」。逐行保留原代码。 |
| 行内代码 | 同段使用主题等宽 leaf，沿用段落字号和原字符。 |
| 图片 / GIF / 图注 | 运行图图版 |
| 表格 | 状态记录表 |
| 无序 / 有序 / 勾选列表 | 按第四节配方选条目区，保留原顺序、缩进和完成状态 |
| 分隔线 / 引导标签 | 即时状态行的风格，保持章节之间留白 |
| 链接或参考材料 | 保留来源名称和与原稿的对应关系，按排版规范处理链接 |
| 作者、来源与结尾 | 收束状态 |
