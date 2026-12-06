# 石墨问答索引

每个问题先给一句答案，读者可以直接跳到自己的情况。适用于常见问题、规则说明、活动答疑。

[查看全部 48 个样张](../article-style-demo/theme-previews/theme-graphite-faq.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#525560` |
| 浅底 | `#F2F3F6` |
| 点睛色 | `#994628` |
| 正文色 | `#272C32` |
| 分隔线 | `#DADCE5` |
| 页面底色 | `#FFFFFF` |
| 反白色 | `#FFFFFF` |
| 关键词浅底 | `#E2E4EB` |
| 浅底关键词文字 | `#272C32` |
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
<span leaf="" style="background-color:#E2E4EB;color:#272C32;font-weight:700;padding:1px 4px;border-radius:3px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 问答刊头

```html
<section style="margin:0 0 22px;">
<section style="padding:18px 15px 16px;border-top:5px solid #525560;border-bottom:1px solid #DADCE5;background-color:#F2F3F6;">
<p style="margin:0;color:#525560;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">换书日 · 读者问答</span></p><h2 style="margin:0 0 6px;color:#525560;font-size:24px;line-height:1.45;font-weight:700;"><span leaf="">第一次来换书，先看这页</span></h2><section style="width:30px;height:2px;font-size:0;line-height:0;background-color:#994628;margin:7px 0 10px;">
<span leaf=""><br></span>
</section><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">先看</span><span leaf="" style="background-color:#E2E4EB;color:#272C32;font-weight:700;padding:1px 4px;border-radius:3px;">能带什么书</span><span leaf="">、能不能空手来、换书后是否需要归还。</span></p>
</section>
</section>
```

### 高频问题导读

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DADCE5;">
<p style="margin:0;color:#525560;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">先看这三题</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">遇到哪一类问题？</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="" style="font-weight:700;">带书要求</span><span leaf="">看第一组，</span><span leaf="" style="background-color:#E2E4EB;color:#272C32;font-weight:700;padding:1px 4px;border-radius:3px;">现场规则</span><span leaf="">看第二组，</span><span leaf="" style="background-color:#E2E4EB;color:#272C32;font-weight:700;padding:1px 4px;border-radius:3px;">离场后</span><span leaf="">看第三组。</span></p>
</section>
</section>
```

### 直接问答

```html
<section style="margin:0 0 22px;">
<section style="padding:8px 0 10px;border-bottom:1px solid #DADCE5;">
<p style="margin:0;color:#994628;font-size:13px;line-height:1.8;font-weight:650;margin-bottom:6px;"><span leaf="" style="display:inline-block;border:1px solid #DADCE5;padding:2px 9px;border-radius:20px;">问 · 书的条件</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">旧书有笔记可以带来吗？</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;padding:7px 10px;background-color:#F2F3F6;border-radius:4px;"><span leaf="">可以。只要不妨碍</span><span leaf="" style="background-color:#E2E4EB;color:#272C32;font-weight:700;padding:1px 4px;border-radius:3px;">正常阅读</span><span leaf="">，原先的笔记可以保留。</span></p><p style="margin:0;color:#525560;font-size:14px;line-height:1.8;font-weight:400;margin-top:7px;"><span leaf="">有缺页、霉斑或严重破损的书，请留在家里。</span></p>
</section>
</section>
```

### 条件组

```html
<section style="margin:0 0 22px;">
<section style="padding:8px 0 10px;border-bottom:1px solid #DADCE5;">
<p style="margin:0;color:#994628;font-size:13px;line-height:1.8;font-weight:650;margin-bottom:6px;"><span leaf="" style="display:inline-block;border:1px solid #DADCE5;padding:2px 9px;border-radius:20px;">问 · 现场资格</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">没有旧书，还能参加吗？</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;padding:7px 10px;background-color:#F2F3F6;border-radius:4px;"><span leaf="">可以先去</span><span leaf="" style="background-color:#E2E4EB;color:#272C32;font-weight:700;padding:1px 4px;border-radius:3px;">自由取阅区</span><span leaf="">。有余量时，每人可取一本。</span></p><p style="margin:0;color:#525560;font-size:14px;line-height:1.8;font-weight:400;margin-top:7px;"><span leaf="">交换桌和自由取阅区各有一张说明牌。</span></p>
</section>
</section>
```

### 例外条

```html
<section style="margin:0 0 22px;">
<section style="padding:11px 13px;background-color:#F2F3F6;border-radius:4px;border-left:3px solid #994628;">
<p style="margin:0;color:#994628;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">例外</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">少量书籍只供现场翻阅</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">贴有</span><span leaf="" style="font-weight:700;">现场阅览</span><span leaf="">标签的书留在桌上，不能带走。</span></p>
</section>
</section>
```

### 更新时间

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DADCE5;">
<p style="margin:0;color:#525560;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">时效</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">现场有调整怎么办？</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">当天变化写在</span><span leaf="" style="font-weight:700;">入口白板</span><span leaf="">，下次活动再更新常见问答。</span></p>
</section>
</section>
```

### 出处卡

```html
<section style="margin:0 0 22px;">
<section style="padding:11px 13px;background-color:#F2F3F6;border-radius:4px;border-left:1px solid #DADCE5;">
<p style="margin:0;color:#525560;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">出处</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">规则从哪里查？</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">以</span><span leaf="" style="font-weight:700;">本场活动说明</span><span leaf="">和入口告示为准。</span></p>
</section>
</section>
```

### 各类问答

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DADCE5;">
<p style="margin:0;color:#525560;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">问题分组</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">带书、交换、离场</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">先根据</span><span leaf="" style="background-color:#E2E4EB;color:#272C32;font-weight:700;padding:1px 4px;border-radius:3px;">你的疑问</span><span leaf="">选组。</span></p>
</section>
</section>
```

### 数量问答

```html
<section style="margin:0 0 22px;">
<section style="padding:8px 0 10px;border-bottom:1px solid #DADCE5;">
<p style="margin:0;color:#994628;font-size:13px;line-height:1.8;font-weight:650;margin-bottom:6px;"><span leaf="" style="display:inline-block;border:1px solid #DADCE5;padding:2px 9px;border-radius:20px;">问 · 次数</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">可以带好几本吗？</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;padding:7px 10px;background-color:#F2F3F6;border-radius:4px;"><span leaf="">每人</span><span leaf="" style="background-color:#E2E4EB;color:#272C32;font-weight:700;padding:1px 4px;border-radius:3px;">最多两本</span><span leaf="">进入交换架。</span></p>
</section>
</section>
```

### 连续问答

```html
<section style="margin:0 0 22px;">
<section style="padding:8px 0 10px;border-bottom:1px solid #DADCE5;">
<p style="margin:0;color:#994628;font-size:13px;line-height:1.8;font-weight:650;margin-bottom:6px;"><span leaf="" style="display:inline-block;border:1px solid #DADCE5;padding:2px 9px;border-radius:20px;">问 · 交换</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">可以换同类书吗？</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;padding:7px 10px;background-color:#F2F3F6;border-radius:4px;"><span leaf="">可以对照</span><span leaf="" style="background-color:#E2E4EB;color:#272C32;font-weight:700;padding:1px 4px;border-radius:3px;">书架标签</span><span leaf="">查找。</span></p>
</section>
</section>
```

### 适用条件

```html
<section style="margin:0 0 22px;">
<section style="padding:11px 13px;background-color:#F2F3F6;border-radius:4px;border-left:3px solid #994628;">
<p style="margin:0;color:#994628;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">范围</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">自主交换适用于谁？</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">这部分面向</span><span leaf="" style="font-weight:700;">到场交换</span><span leaf="">的读者。</span></p>
</section>
</section>
```

### 规则说法

```html
<section style="margin:0 0 22px;">
<section style="padding:11px 13px;background-color:#F2F3F6;border-radius:4px;border-left:1px solid #DADCE5;">
<p style="margin:0;color:#525560;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">规则</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">如何理解完好？</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">以</span><span leaf="" style="background-color:#E2E4EB;color:#272C32;font-weight:700;padding:1px 4px;border-radius:3px;">可翻阅且无明显缺损</span><span leaf="">为判断标准。</span></p>
</section>
</section>
```

### 反馈途径

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DADCE5;">
<p style="margin:0;color:#525560;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">反馈</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">哪里可以提出问题？</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">向</span><span leaf="" style="font-weight:700;">入口接待桌</span><span leaf="">说明遇到的情况。</span></p>
</section>
</section>
```

### 暂缺说明

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DADCE5;">
<p style="margin:0;color:#525560;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">待更新</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf=""> 还没列出的情况</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">尚未确认的内容列入</span><span leaf="" style="background-color:#E2E4EB;color:#272C32;font-weight:700;padding:1px 4px;border-radius:3px;">后续问题</span><span leaf="">。</span></p>
</section>
</section>
```

### 变更说明

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DADCE5;">
<p style="margin:0;color:#525560;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">更新</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">交换数量可能调整吗？</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">场地有变化时，会在</span><span leaf="" style="background-color:#E2E4EB;color:#272C32;font-weight:700;padding:1px 4px;border-radius:3px;">入口告示</span><span leaf="">注明原因。</span></p>
</section>
</section>
```

### 查询路线

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DADCE5;">
<p style="margin:0;color:#525560;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">导航</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">只想看离场说明</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">直接找到</span><span leaf="" style="font-weight:700;">离场后</span><span leaf="">这一组。</span></p>
</section>
</section>
```

### 引语出处

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DADCE5;">
<p style="margin:0;color:#525560;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">提示原文</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">现场阅览区摘录</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">用</span><span leaf="" style="font-weight:700;">标记和出处</span><span leaf="">区分现场说明与转述。</span></p>
</section>
</section>
```

### 名单

```html
<section style="margin:0 0 22px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#F2F3F6;color:#525560;overflow-wrap:break-word;text-align:left;"><span leaf="">记录项</span></th><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#F2F3F6;color:#525560;overflow-wrap:break-word;text-align:left;"><span leaf="">如何查</span></th><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#F2F3F6;color:#525560;overflow-wrap:break-word;text-align:left;"><span leaf="">何时有用</span></th></tr></thead><tbody><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#FFFFFF;color:#272C32;overflow-wrap:break-word;text-align:left;"><span leaf="">书况</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#FFFFFF;color:#272C32;overflow-wrap:break-word;text-align:left;"><span leaf="">篇首条目</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#FFFFFF;color:#272C32;overflow-wrap:break-word;text-align:left;"><span leaf="">先确认</span></td></tr><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#FFFFFF;color:#272C32;overflow-wrap:break-word;text-align:left;"><span leaf="">何时来</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#FFFFFF;color:#272C32;overflow-wrap:break-word;text-align:left;"><span leaf="">正文区块</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#FFFFFF;color:#272C32;overflow-wrap:break-word;text-align:left;"><span leaf="">需细读</span></td></tr><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#FFFFFF;color:#272C32;overflow-wrap:break-word;text-align:left;"><span leaf="">离场后</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#FFFFFF;color:#272C32;overflow-wrap:break-word;text-align:left;"><span leaf="">末尾说明</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#FFFFFF;color:#272C32;overflow-wrap:break-word;text-align:left;"><span leaf="">再核对</span></td></tr></tbody></table>
</section>
```

### 相关插图

```html
<section style="margin:0 0 22px;">
<span leaf=""><img src="{{图片地址}}" width="470" height="160" alt="常见疑问图示" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;color:#272C32;font-size:13px;line-height:1.8;font-weight:400;text-align:center;margin-top:7px;"><span leaf="">常见疑问图示</span></p>
</section>
```

### 小图和图注

```html
<section style="margin:0 0 22px;">
<span leaf=""><img src="{{图片地址}}" width="190" height="102" alt="书目局部图示" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;color:#272C32;font-size:13px;line-height:1.8;font-weight:400;text-align:center;margin-top:7px;"><span leaf="">书目局部图示</span></p>
</section>
```

### 图片待补卡

```html
<section style="margin:0 0 22px;">
<section style="padding:11px 13px;background-color:#F2F3F6;border-radius:4px;border-left:1px solid #DADCE5;">
<p style="margin:0;color:#525560;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">素材位</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">一处待确认的图像</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">待补一张用于说明</span><span leaf="" style="font-weight:700;">书况</span><span leaf="">的图。</span></p>
</section>
</section>
```

### 点睛短引

```html
<section style="margin:0 0 22px;">
<section style="padding:11px 13px;background-color:#F2F3F6;border-left:2px solid #994628;">
<p style="margin:0;color:#994628;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">摘引</span></p><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">先把</span><span leaf="" style="font-weight:700;">书况</span><span leaf="">说清，再回答第二层问题。</span></p><p style="margin:0;color:#272C32;font-size:13px;line-height:1.8;font-weight:400;margin-top:6px;"><span leaf="">引语出处占位</span></p>
</section>
</section>
```

### 高密度正文

```html
<section style="margin:0 0 22px;">
<p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">同一段只保留</span><span leaf="" style="font-weight:700;">书况</span><span leaf="">和</span><span leaf="" style="background-color:#E2E4EB;color:#272C32;font-weight:700;padding:1px 4px;border-radius:3px;">何时来</span><span leaf="">两处线索，其他说明写成短段。</span></p>
</section>
```

### 复查清单

```html
<section style="margin:0 0 22px;">
<p style="margin:0;color:#525560;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">交付前核对</span></p><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">□ 查过</span><span leaf="" style="background-color:#E2E4EB;color:#272C32;font-weight:700;padding:1px 4px;border-radius:3px;">书况</span><span leaf="">的范围。</span></p><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">□ 写清</span><span leaf="" style="background-color:#E2E4EB;color:#272C32;font-weight:700;padding:1px 4px;border-radius:3px;">离场后</span><span leaf="">的说明。</span></p>
</section>
```

### 代码摘录

```html
<section style="margin:0 0 22px;">
<section style="padding:10px 13px;background-color:#525560;border-left:2px solid #994628;border-radius:4px;">
<p style="margin:0;color:#FFFFFF;font-size:13px;line-height:1.8;font-weight:650;margin-bottom:7px;"><span leaf="">等宽摘录</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">label = "sample"</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">　　state = "ready"</span></p>
</section>
</section>
```

### 术语对照

```html
<section style="margin:0 0 22px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#F2F3F6;color:#525560;overflow-wrap:break-word;text-align:left;"><span leaf="">词条</span></th><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#F2F3F6;color:#525560;overflow-wrap:break-word;text-align:left;"><span leaf="">含义</span></th></tr></thead><tbody><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#FFFFFF;color:#272C32;overflow-wrap:break-word;text-align:left;"><span leaf="">书况</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#FFFFFF;color:#272C32;overflow-wrap:break-word;text-align:left;"><span leaf="">正文里的首项</span></td></tr><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#FFFFFF;color:#272C32;overflow-wrap:break-word;text-align:left;"><span leaf="">何时来</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #DADCE5;background-color:#FFFFFF;color:#272C32;overflow-wrap:break-word;text-align:left;"><span leaf="">下一层说明</span></td></tr></tbody></table>
</section>
```

### 页尾收束

```html
<section style="margin:0 0 22px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #DADCE5;">
<p style="margin:0;color:#525560;font-size:12px;line-height:1.8;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">收尾</span></p><h3 style="margin:0 0 6px;color:#525560;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">读完记住一件事</span></h3><p style="margin:0;color:#272C32;font-size:17px;line-height:1.8;font-weight:400;"><span leaf="">先根据自己的情况确认</span><span leaf="" style="font-weight:700;">书况</span><span leaf="">。</span></p>
</section>
</section>
```

## 3. 文章骨架

高频三问 → 按需求分组 → 一问一句答 → 展开条件与例外 → 时效与出处。

按读者问题组织全文。篇首放高频问题，后文每题包含一句答复、适用条件和例外，问题单独截取也能读懂。 可见导读按来稿保留，通常随题头或第一组区块出现。使用对应的文章配方替换骨架中的占位段落，并安排可选区块。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:22px 20px 16px;background-color:#FFFFFF;color:#272C32;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.8;letter-spacing:0.5px;overflow-wrap:break-word;">
  <p style="margin:0;"><span leaf="">文章区块占位</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 活动答疑 | 高频问题导读、直接问答、例外条、更新时间 | 条件组、反馈途径 |
| 规则说明 | 问答刊头、规则说法、适用条件、出处卡 | 连续问答、术语对照 |
| 服务指南 | 高频问题导读、各类问答、暂缺说明 | 变更说明、查询路线 |

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 文章标题 / front matter title | 问答刊头 |
| 二级或三级标题 | 按石墨主题排原有章节或问题标题。原稿有高频问题汇总时才用「高频问题导读」。 |
| 普通段落 | 高密度正文 |
| 正文引用 / 引言 | 点睛短引 |
| 加粗、关键词下划线、关键词高亮 | 两种关键词强调。按语义保留原作者的强调 |
| 代码围栏 | 原稿是多行代码或命令时用「代码摘录」。逐行保留原代码。 |
| 行内代码 | 同段使用主题等宽 leaf，沿用段落字号和原字符。 |
| 图片 / GIF / 图注 | 相关插图 |
| 表格 | 名单 |
| 无序 / 有序 / 勾选列表 | 按第四节配方选条目区，保留原顺序、缩进和完成状态 |
| 分隔线 / 引导标签 | 高频问题导读的风格，保持章节之间留白 |
| 链接或参考材料 | 保留来源名称和与原稿的对应关系，按排版规范处理链接 |
| 作者、来源与结尾 | 页尾收束 |
