# 新绿操作手册

由目标、步骤和验收条件贯穿的操作文档。适用于操作教程、工作流指南、排错手册。

[查看全部 48 个样张](../article-style-demo/theme-previews/theme-greenery-handbook.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#36562B` |
| 浅底 | `#F1F5EA` |
| 点睛色 | `#5E4A96` |
| 正文色 | `#20291F` |
| 分隔线 | `#D5DFCE` |
| 页面底色 | `#FFFFFF` |
| 反白色 | `#FFFFFF` |
| 关键词浅底 | `#DFEACF` |
| 浅底关键词文字 | `#20291F` |
| 字体栈 | `-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif` |
| 正文 | `17px / 1.85` |
| 版心与内距 | `677px / 22px 20px 16px` |
| 常规圆角 | `8px` |
| 字距 | `0.5px` |

## 2. 组件 HTML

示例用来确认阅读层级。按来稿替换示例文字、数据和图片地址，保留内联布局与 leaf；没有的栏目按配方省略。组件顺序以第三、四节为准。

### 两种关键词强调

浅底只给决定读者理解或操作的重点。其他要点可用纯粗体，沿用所在段落文字色。

```html
<span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 任务页封面

```html
<section style="margin:0 0 23px;">
<section style="padding:17px;background-color:#F1F5EA;border-radius:8px;border-top:3px solid #36562B;">
<p style="margin:0;font-size:13px;line-height:1.85;color:#20291F;font-weight:650;margin-bottom:7px;"><span leaf="" style="display:inline-block;padding:3px 10px;border:1px solid #D5DFCE;border-radius:14px;color:#36562B;">操作手册</span></p><p style="margin:0;font-size:24px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">任务名称占位</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;margin-top:8px;"><span leaf="">完成后得到</span><span leaf="" style="font-weight:700;">预期交付物</span><span leaf="">，并按以下步骤核验。</span></p>
</section>
</section>
```

### 简明任务抬头

```html
<section style="margin:0 0 23px;">
<section style="padding-left:13px;border-left:3px solid #36562B;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#36562B;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">指南入口</span></p><p style="margin:0;font-size:20px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">任务名称占位</span></p>
</section>
</section>
```

### 三段任务索引

```html
<section style="margin:0 0 23px;">
<section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">准备</span></p><p style="margin:0;font-size:14px;line-height:1.85;color:#36562B;font-weight:400;"><span leaf="">输入材料占位</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D5DFCE;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">执行</span></p><p style="margin:0;font-size:14px;line-height:1.85;color:#36562B;font-weight:400;"><span leaf="">核心步骤占位</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D5DFCE;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">核验</span></p><p style="margin:0;font-size:14px;line-height:1.85;color:#36562B;font-weight:400;"><span leaf="">完成条件占位</span></p>
</section>
</section>
```

### 成果预览

```html
<section style="margin:0 0 23px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="560" height="190" alt="任务成果横图占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.85;color:#36562B;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">任务结果示意图占位</span></p>
</section>
</section>
```

### 准备材料清单

```html
<section style="margin:0 0 23px;">
<section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">□　材料</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">准备</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">输入文件</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D5DFCE;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">□　环境</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">确认</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">可用权限</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D5DFCE;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">□　输出</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">确认</span><span leaf="" style="font-weight:700;">保存位置</span><span leaf="">。</span></p>
</section>
</section>
```

### 编号步骤

```html
<section style="margin:0 0 23px;">
<section style="padding:9px 0 9px 14px;border-left:3px solid #36562B;">
<p style="margin:0;font-size:13px;line-height:1.85;color:#20291F;font-weight:650;margin-bottom:7px;"><span leaf="" style="display:inline-block;padding:3px 10px;border:1px solid #D5DFCE;border-radius:14px;color:#36562B;">步骤　一</span></p><p style="margin:0;font-size:20px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">执行动作占位</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;margin-top:4px;"><span leaf="">先处理</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">第一项输入</span><span leaf="">，再确认操作结果。</span></p>
</section>
</section>
```

### 并行分支

```html
<section style="margin:0 0 23px;">
<section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">条件甲</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">遇到</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">常规输入</span><span leaf="">时走默认步骤。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D5DFCE;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">条件乙</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">遇到</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">缺字段输入</span><span leaf="">时先补材料。</span></p>
</section>
</section>
```

### 顺序总览

```html
<section style="margin:0 0 23px;">
<section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">一　准备</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">整理</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">前置材料</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D5DFCE;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">二　执行</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">进行</span><span leaf="" style="font-weight:700;">主要操作</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D5DFCE;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">三　核验</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">记录</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">核验结果</span><span leaf="">。</span></p>
</section>
</section>
```

### 等待节点时间线

```html
<section style="margin:0 0 23px;">
<section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">开始前</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">检查</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">当前状态</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D5DFCE;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">变化时</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">记录</span><span leaf="" style="font-weight:700;">状态结果</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D5DFCE;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">完成后</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">保存</span><span leaf="" style="font-weight:700;">验收记录</span><span leaf="">。</span></p>
</section>
</section>
```

### 步骤正文

```html
<section style="margin:0 0 23px;">
<p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">在同一段中标明</span><span leaf="" style="font-weight:700;">输入条件</span><span leaf="">与</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">执行对象</span><span leaf="">，让读者能直接定位。</span></p>
</section>
```

### 命令代码块

```html
<section style="margin:0 0 23px;">
<section style="padding:12px 14px;background-color:#36562B;border-left:2px solid #5E4A96;border-radius:8px;">
<p style="margin:0;font-size:13px;line-height:1.85;color:#FFFFFF;font-weight:650;margin-bottom:6px;"><span leaf="">命令示例</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.7;color:#FFFFFF;overflow-wrap:break-word;">verify --dry-run</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.7;color:#FFFFFF;overflow-wrap:break-word;">verify --output "result"</span></p>
</section>
</section>
```

### 浅底配置块

```html
<section style="margin:0 0 23px;">
<section style="padding:12px 14px;background-color:#F1F5EA;border-left:2px solid #5E4A96;border-radius:8px;">
<p style="margin:0;font-size:13px;line-height:1.85;color:#20291F;font-weight:650;margin-bottom:6px;"><span leaf="">配置示例</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.7;color:#20291F;overflow-wrap:break-word;">options:</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.7;color:#20291F;overflow-wrap:break-word;">　　strict: true</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.7;color:#20291F;overflow-wrap:break-word;">　　retries: 2</span></p>
</section>
</section>
```

### 参数表

```html
<section style="margin:0 0 23px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th style="padding:8px 6px;border-bottom:1px solid #D5DFCE;background-color:#F1F5EA;color:#36562B;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">字段</span></th><th style="padding:8px 6px;border-bottom:1px solid #D5DFCE;background-color:#F1F5EA;color:#36562B;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">必填</span></th><th style="padding:8px 6px;border-bottom:1px solid #D5DFCE;background-color:#F1F5EA;color:#36562B;text-align:left;font-weight:700;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">说明</span></th></tr></thead><tbody><tr><td style="padding:8px 6px;border-bottom:1px solid #D5DFCE;background-color:#FFFFFF;color:#20291F;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">输入项</span></td><td style="padding:8px 6px;border-bottom:1px solid #D5DFCE;background-color:#FFFFFF;color:#20291F;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">是</span></td><td style="padding:8px 6px;border-bottom:1px solid #D5DFCE;background-color:#FFFFFF;color:#20291F;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">原始材料</span></td></tr><tr><td style="padding:8px 6px;border-bottom:1px solid #D5DFCE;background-color:#FFFFFF;color:#20291F;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">开关项</span></td><td style="padding:8px 6px;border-bottom:1px solid #D5DFCE;background-color:#FFFFFF;color:#20291F;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">否</span></td><td style="padding:8px 6px;border-bottom:1px solid #D5DFCE;background-color:#FFFFFF;color:#20291F;text-align:left;font-weight:400;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">可选行为</span></td></tr></tbody></table>
</section>
```

### 引用说明

```html
<section style="margin:0 0 23px;">
<section style="padding:8px 0 8px 13px;border-left:2px solid #D5DFCE;">
<p style="margin:0;font-size:12px;line-height:1.5;color:#36562B;font-weight:650;letter-spacing:0.12em;margin-bottom:6px;"><span leaf="">原说明摘录</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">引用中的</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">关键语句</span><span leaf="">放在段内呈现。</span></p>
</section>
</section>
```

### 阻塞告警

```html
<section style="margin:0 0 23px;">
<section style="padding:15px;background-color:#36562B;border-left:4px solid #5E4A96;border-radius:8px;">
<p style="margin:0;font-size:19px;line-height:1.85;color:#FFFFFF;font-weight:700;"><span leaf="">缺少必填材料时先补齐。</span></p><p style="margin:0;font-size:14px;line-height:1.85;color:#FFFFFF;font-weight:400;margin-top:5px;"><span leaf="">按告警说明保留记录。</span></p>
</section>
</section>
```

### 成功回执

```html
<section style="margin:0 0 23px;">
<section style="padding:14px 16px;background-color:#F1F5EA;border-radius:8px;border-left:2px solid #5E4A96;">
<p style="margin:0;font-size:13px;line-height:1.85;color:#20291F;font-weight:650;margin-bottom:7px;"><span leaf="" style="display:inline-block;padding:3px 10px;border:1px solid #D5DFCE;border-radius:14px;color:#36562B;">已完成</span></p><p style="margin:0;font-size:18px;line-height:1.45;color:#36562B;font-weight:700;margin-bottom:5px;"><span leaf="">核验结果成立</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">检查</span><span leaf="" style="font-weight:700;">交付位置</span><span leaf="">及</span><span leaf="" style="font-weight:700;">结果完整性</span><span leaf="">。</span></p>
</section>
</section>
```

### 故障定位

```html
<section style="margin:0 0 23px;">
<section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">现象</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">出现</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">示例报错</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D5DFCE;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">检查</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">先核对</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">输入格式</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D5DFCE;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">恢复</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">使用</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">既有副本</span><span leaf="">重新执行。</span></p>
</section>
</section>
```

### 截图与标注

```html
<section style="margin:0 0 23px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="470" height="220" alt="步骤截图与标注说明占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.85;color:#36562B;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">步骤截图与标注说明占位</span></p>
</section>
</section>
```

### 前后截图

```html
<section style="margin:0 0 23px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="300" height="220" alt="执行前占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.85;color:#36562B;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">执行前占位</span></p>
</section><section>
<span leaf=""><img src="{图片地址2}" width="300" height="220" alt="执行后占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.85;color:#36562B;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">执行后占位</span></p>
</section>
</section>
```

### 验收勾选清单

```html
<section style="margin:0 0 23px;">
<section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">□　结构完整</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">检查</span><span leaf="" style="font-weight:700;">缺失内容</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D5DFCE;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">□　结果可复查</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">留存</span><span leaf="" style="font-weight:700;">验证记录</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D5DFCE;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">□　产物可定位</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">保存</span><span leaf="" style="font-weight:700;">交付路径</span><span leaf="">。</span></p>
</section>
</section>
```

### 常见问题组

```html
<section style="margin:0 0 23px;">
<section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">结果出现空项怎么办？</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">先检查</span><span leaf="" style="font-weight:700;">来源字段</span><span leaf="">。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D5DFCE;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">在哪里核对版本？</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">对照</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">附录版本表</span><span leaf="">。</span></p>
</section>
</section>
```

### 最小可重试片段

```html
<section style="margin:0 0 23px;">
<section style="padding:12px 14px;background-color:#F1F5EA;border-left:2px solid #5E4A96;border-radius:8px;">
<p style="margin:0;font-size:13px;line-height:1.85;color:#20291F;font-weight:650;margin-bottom:6px;"><span leaf="">重试示例</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.7;color:#20291F;overflow-wrap:break-word;">retry --from "checkpoint"</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.7;color:#20291F;overflow-wrap:break-word;">　　--verify</span></p>
</section>
</section>
```

### 交付复核卡

```html
<section style="margin:0 0 23px;">
<p style="margin:0;font-size:20px;line-height:1.45;color:#36562B;font-weight:700;padding-left:12px;border-left:3px solid #36562B;"><span leaf="">交付前再核一次</span></p><section style="padding:9px 0;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">□　结果</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">打开</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">交付产物</span><span leaf="">复查。</span></p>
</section>
<section style="padding:9px 0;border-top:1px solid #D5DFCE;">
<p style="margin:0;font-size:16px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">□　记录</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;"><span leaf="">附上</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">验证结果</span><span leaf="">。</span></p>
</section>
</section>
```

### 任务结尾摘要

```html
<section style="margin:0 0 23px;">
<p style="margin:0;font-size:19px;line-height:1.45;color:#36562B;font-weight:700;"><span leaf="">完成后保留哪些东西</span></p><p style="margin:0;font-size:17px;line-height:1.85;color:#20291F;font-weight:400;margin-top:5px;"><span leaf="">最少留存</span><span leaf="" style="background-color:#DFEACF;color:#20291F;font-weight:700;padding:1px 4px;border-radius:3px;">产物</span><span leaf="">、</span><span leaf="" style="font-weight:700;">过程记录</span><span leaf="">和</span><span leaf="" style="font-weight:700;">校验结果</span><span leaf="">。</span></p>
</section>
```

## 3. 文章骨架

任务封面与预期结果 → 准备／执行／核验索引 → 材料清单 → 编号步骤及条件分支 → 验收清单 → 排错与附录。

中高密度任务文档。系统黑体、左侧步骤竖轨、药丸标签和 8px 圆角。每一步交代条件、动作和结果，读者翻到单个步骤也能继续操作。 可见导读按来稿保留，通常随题头或第一组区块出现。使用对应的文章配方替换骨架中的占位段落，并安排可选区块。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:22px 20px 16px;background-color:#FFFFFF;color:#20291F;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.85;letter-spacing:0.5px;overflow-wrap:break-word;">
  <p style="margin:0;"><span leaf="">文章区块占位</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 操作教程 | 任务页封面、准备材料清单、编号步骤、验收勾选清单 | 截图与标注、浅底配置块 |
| 流程指南 | 三段任务索引、顺序总览、并行分支、交付复核卡 | 参数表、等待节点时间线 |
| 排错手册 | 阻塞告警、故障定位、最小可重试片段、成功回执 | 前后截图、常见问题组 |

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 文章标题 / front matter title | 任务页封面 |
| 二级或三级标题 | 用新绿主题字级与左侧竖线分别排章节标题、次级标题。原稿有准备、执行、核验导览时用「三段任务索引」。 |
| 普通段落 | 用主题正文逐段排，步骤说明用「步骤正文」。 |
| 正文引用 / 引言 | 引用说明 |
| 加粗、关键词下划线、关键词高亮 | 两种关键词强调。按语义保留原作者的强调 |
| 代码围栏 | 围栏命令用「命令代码块」，配置片段可用「浅底配置块」。逐行保留原代码。 |
| 行内代码 | 同段使用主题等宽 leaf，沿用段落字号和原字符。 |
| 图片 / GIF / 图注 | 成果图用「成果预览」，操作截图用「截图与标注」，成对比较图用「前后截图」。图注沿用原稿。 |
| 表格 | 参数表 |
| 无序 / 有序 / 勾选列表 | 按第四节配方选条目区，保留原顺序、缩进和完成状态 |
| 分隔线 / 引导标签 | 三段任务索引的风格，保持章节之间留白 |
| 链接或参考材料 | 保留来源名称和与原稿的对应关系，按排版规范处理链接 |
| 作者、来源与结尾 | 署名和来源按原稿位置保留。已有任务总结时用「任务结尾摘要」。 |
