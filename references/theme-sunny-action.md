# 晴橙行动帖

在首屏说清对象和期限，全文收在一个真实的参与入口。适用于活动邀请、共创招募、征集公告。

[查看全部 48 个样张](../article-style-demo/theme-previews/theme-sunny-action.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色 | `#6F341C` |
| 浅底 | `#FFF3E5` |
| 点睛色 | `#B04412` |
| 正文色 | `#3D2D25` |
| 分隔线 | `#F0D8C4` |
| 页面底色 | `#FFFFFF` |
| 反白色 | `#FFFFFF` |
| 关键词浅底 | `#F5D8C0` |
| 浅底关键词文字 | `#3D2D25` |
| 字体栈 | `-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif` |
| 正文 | `17px / 1.85` |
| 版心与内距 | `677px / 22px 20px 16px` |
| 常规圆角 | `6px` |
| 字距 | `0.5px` |

## 2. 组件 HTML

示例用来确认阅读层级。按来稿替换示例文字、数据和图片地址，保留内联布局与 leaf；没有的栏目按配方省略。组件顺序以第三、四节为准。

### 两种关键词强调

浅底只给决定读者理解或操作的重点。其他要点可用纯粗体，沿用所在段落文字色。

```html
<span leaf="" style="background-color:#F5D8C0;color:#3D2D25;font-weight:700;padding:1px 4px;border-radius:3px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 邀请题头

```html
<section style="margin:0 0 25px;">
<section style="padding:19px 16px 17px;background-color:#FFF3E5;border-radius:6px;border-left:5px solid #B04412;">
<p style="margin:0;color:#6F341C;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">周六下午 · 社区换书</span></p><h2 style="margin:0 0 6px;color:#6F341C;font-size:24px;line-height:1.45;font-weight:700;"><span leaf="">带一本读过的书来交换</span></h2><section style="width:30px;height:2px;font-size:0;line-height:0;background-color:#B04412;margin:7px 0 10px;">
<span leaf=""><br></span>
</section><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">想给旧书找下一个读者，可以来</span><span leaf="" style="background-color:#F5D8C0;color:#3D2D25;font-weight:700;padding:1px 4px;border-radius:3px;">社区换书日</span><span leaf="">。第一次来也欢迎。</span></p>
</section>
</section>
```

### 首屏事实卡

```html
<section style="margin:0 0 25px;">
<section style="padding:12px 14px;background-color:#FFF3E5;border-radius:6px;border-top:2px solid #B04412;">
<p style="margin:0;color:#B04412;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">三项事实</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">谁来、何时、带什么</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="" style="font-weight:700;">周六下午</span><span leaf="">在社区阅读角活动；居民与邻友均可，带一本适合继续阅读的书。</span></p>
</section>
</section>
```

### 截止时间

```html
<section style="margin:0 0 25px;">
<section style="padding:12px 14px;background-color:#FFF3E5;border-radius:6px;border-top:2px solid #B04412;">
<p style="margin:0;color:#B04412;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">参与时限</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">报名到周五晚上</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">如果想加入本场，请在</span><span leaf="" style="font-weight:700;">周五晚上</span><span leaf="">前留下参与信息。</span></p><p style="margin:0;color:#B04412;font-size:13px;line-height:1.85;font-weight:700;margin-top:7px;"><span leaf="">志愿者共创时间与普通参加者分开确认</span></p>
</section>
</section>
```

### 适用对象

```html
<section style="margin:0 0 25px;">
<section style="padding:11px 13px;background-color:#FFF3E5;border-radius:6px;border-left:1px solid #F0D8C4;">
<p style="margin:0;color:#6F341C;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">参与条件</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">什么样的书适合交换？</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="" style="background-color:#F5D8C0;color:#3D2D25;font-weight:700;padding:1px 4px;border-radius:3px;">可正常阅读</span><span leaf="">的闲置书适合。请把缺页、霉斑或严重破损的书留在家里。</span></p>
</section>
</section>
```

### 现场怎么走

```html
<section style="margin:0 0 25px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #F0D8C4;">
<p style="margin:0;color:#6F341C;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">到场之后</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">三个动作就够</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">先到</span><span leaf="" style="font-weight:700;">接待桌</span><span leaf="">看分类 → 把书放到交换架 → 选一本喜欢的书。</span></p>
</section>
</section>
```

### 参与入口

```html
<section style="margin:0 0 25px;">
<section style="padding:14px 15px;background-color:#FFF3E5;border:2px solid #B04412;border-radius:6px;text-align:center;">
<p style="margin:0;color:#B04412;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">唯一参与入口</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">登记参加本场换书日</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">实际发稿可在这里加</span><span leaf="" style="font-weight:700;">一处已确认的报名方式</span><span leaf="">。</span></p>
</section>
</section>
```

### 入选确认

```html
<section style="margin:0 0 25px;">
<section style="padding:12px 14px;background-color:#FFF3E5;border-radius:6px;border-top:2px solid #B04412;">
<p style="margin:0;color:#B04412;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">结果确认</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">登记提交后怎么知道结果？</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">留意</span><span leaf="" style="background-color:#F5D8C0;color:#3D2D25;font-weight:700;padding:1px 4px;border-radius:3px;">组织方回复</span><span leaf="">，再按确认时段到场。</span></p>
</section>
</section>
```

### 参与角色

```html
<section style="margin:0 0 25px;">
<section style="padding:12px 14px;background-color:#FFF3E5;border-radius:6px;border-top:2px solid #B04412;">
<p style="margin:0;color:#B04412;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">角色</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">想做志愿者，可以帮什么</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">可负责</span><span leaf="" style="font-weight:700;">接待、分类或收尾</span><span leaf="">。</span></p>
</section>
</section>
```

### 如何交接

```html
<section style="margin:0 0 25px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #F0D8C4;">
<p style="margin:0;color:#6F341C;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">交接</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">接班时要确认的事</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">交接</span><span leaf="" style="font-weight:700;">在场人数和桌面状态</span><span leaf="">。</span></p>
</section>
</section>
```

### 贡献说明

```html
<section style="margin:0 0 25px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #F0D8C4;">
<p style="margin:0;color:#6F341C;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">共创</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">可以提供什么</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">优先征集</span><span leaf="" style="background-color:#F5D8C0;color:#3D2D25;font-weight:700;padding:1px 4px;border-radius:3px;">可重复使用的分类材料</span><span leaf="">。</span></p>
</section>
</section>
```

### 候补条件

```html
<section style="margin:0 0 25px;">
<section style="padding:11px 13px;background-color:#FFF3E5;border-radius:6px;border-left:1px solid #F0D8C4;">
<p style="margin:0;color:#6F341C;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">候补</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">满额时怎么办</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">可登记</span><span leaf="" style="background-color:#F5D8C0;color:#3D2D25;font-weight:700;padding:1px 4px;border-radius:3px;">候补联系</span><span leaf="">并等待通知。</span></p>
</section>
</section>
```

### 提交材料

```html
<section style="margin:0 0 25px;">
<section style="padding:12px 14px;background-color:#FFF3E5;border-radius:6px;border-top:2px solid #B04412;">
<p style="margin:0;color:#B04412;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">材料</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">报名只填哪几项</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">留下</span><span leaf="" style="font-weight:700;">参与时段与联系方式</span><span leaf="">。</span></p>
</section>
</section>
```

### 内容授权

```html
<section style="margin:0 0 25px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #F0D8C4;">
<p style="margin:0;color:#6F341C;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">授权</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">什么内容会被展示</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">公开内容以</span><span leaf="" style="background-color:#F5D8C0;color:#3D2D25;font-weight:700;padding:1px 4px;border-radius:3px;">参与者授权范围</span><span leaf="">为准。</span></p>
</section>
</section>
```

### 反馈说明

```html
<section style="margin:0 0 25px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #F0D8C4;">
<p style="margin:0;color:#6F341C;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">通知</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">修改登记如何处理</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">可告知</span><span leaf="" style="background-color:#F5D8C0;color:#3D2D25;font-weight:700;padding:1px 4px;border-radius:3px;">原登记时段</span><span leaf="">。</span></p>
</section>
</section>
```

### 到场路线

```html
<section style="margin:0 0 25px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #F0D8C4;">
<p style="margin:0;color:#6F341C;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">场地</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">从入口右侧进场</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">先找</span><span leaf="" style="font-weight:700;">接待桌的现场说明牌</span><span leaf="">。</span></p>
</section>
</section>
```

### 参与安排表

```html
<section style="margin:0 0 25px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #F0D8C4;background-color:#FFF3E5;color:#6F341C;overflow-wrap:break-word;text-align:left;"><span leaf="">记录项</span></th><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #F0D8C4;background-color:#FFF3E5;color:#6F341C;overflow-wrap:break-word;text-align:left;"><span leaf="">如何查</span></th><th scope="col" style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #F0D8C4;background-color:#FFF3E5;color:#6F341C;overflow-wrap:break-word;text-align:left;"><span leaf="">何时有用</span></th></tr></thead><tbody><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #F0D8C4;background-color:#FFFFFF;color:#3D2D25;overflow-wrap:break-word;text-align:left;"><span leaf="">到场时段</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #F0D8C4;background-color:#FFFFFF;color:#3D2D25;overflow-wrap:break-word;text-align:left;"><span leaf="">篇首条目</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #F0D8C4;background-color:#FFFFFF;color:#3D2D25;overflow-wrap:break-word;text-align:left;"><span leaf="">先确认</span></td></tr><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #F0D8C4;background-color:#FFFFFF;color:#3D2D25;overflow-wrap:break-word;text-align:left;"><span leaf="">书籍条件</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #F0D8C4;background-color:#FFFFFF;color:#3D2D25;overflow-wrap:break-word;text-align:left;"><span leaf="">正文区块</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #F0D8C4;background-color:#FFFFFF;color:#3D2D25;overflow-wrap:break-word;text-align:left;"><span leaf="">需细读</span></td></tr><tr><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #F0D8C4;background-color:#FFFFFF;color:#3D2D25;overflow-wrap:break-word;text-align:left;"><span leaf="">结果确认</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #F0D8C4;background-color:#FFFFFF;color:#3D2D25;overflow-wrap:break-word;text-align:left;"><span leaf="">末尾说明</span></td><td style="font-size:14px;line-height:1.55;padding:8px 6px;border-bottom:1px solid #F0D8C4;background-color:#FFFFFF;color:#3D2D25;overflow-wrap:break-word;text-align:left;"><span leaf="">再核对</span></td></tr></tbody></table>
</section>
```

### 相关插图

```html
<section style="margin:0 0 25px;">
<span leaf=""><img src="{{图片地址}}" width="470" height="160" alt="参与条件图示" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;color:#3D2D25;font-size:13px;line-height:1.85;font-weight:400;text-align:center;margin-top:7px;"><span leaf="">参与条件图示</span></p>
</section>
```

### 小图和图注

```html
<section style="margin:0 0 25px;">
<span leaf=""><img src="{{图片地址}}" width="190" height="102" alt="活动信息局部图示" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;color:#3D2D25;font-size:13px;line-height:1.85;font-weight:400;text-align:center;margin-top:7px;"><span leaf="">活动信息局部图示</span></p>
</section>
```

### 图片待补卡

```html
<section style="margin:0 0 25px;">
<section style="padding:11px 13px;background-color:#FFF3E5;border-radius:6px;border-left:1px solid #F0D8C4;">
<p style="margin:0;color:#6F341C;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">素材位</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">一处待确认的图像</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">待补一张用于说明</span><span leaf="" style="background-color:#F5D8C0;color:#3D2D25;font-weight:700;padding:1px 4px;border-radius:3px;">到场时段</span><span leaf="">的图。</span></p>
</section>
</section>
```

### 点睛短引

```html
<section style="margin:0 0 25px;">
<section style="padding:11px 13px;background-color:#FFF3E5;border-left:2px solid #B04412;">
<p style="margin:0;color:#B04412;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">摘引</span></p><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">先把</span><span leaf="" style="background-color:#F5D8C0;color:#3D2D25;font-weight:700;padding:1px 4px;border-radius:3px;">到场时段</span><span leaf="">说清，再回答第二层问题。</span></p><p style="margin:0;color:#3D2D25;font-size:13px;line-height:1.85;font-weight:400;margin-top:6px;"><span leaf="">引语出处占位</span></p>
</section>
</section>
```

### 高密度正文

```html
<section style="margin:0 0 25px;">
<p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">同一段只保留</span><span leaf="" style="background-color:#F5D8C0;color:#3D2D25;font-weight:700;padding:1px 4px;border-radius:3px;">到场时段</span><span leaf="">和</span><span leaf="" style="background-color:#F5D8C0;color:#3D2D25;font-weight:700;padding:1px 4px;border-radius:3px;">书籍条件</span><span leaf="">两处线索，其他说明写成短段。</span></p>
</section>
```

### 复查清单

```html
<section style="margin:0 0 25px;">
<p style="margin:0;color:#6F341C;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">交付前核对</span></p><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">□ 查过</span><span leaf="" style="background-color:#F5D8C0;color:#3D2D25;font-weight:700;padding:1px 4px;border-radius:3px;">到场时段</span><span leaf="">的范围。</span></p><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">□ 写清</span><span leaf="" style="background-color:#F5D8C0;color:#3D2D25;font-weight:700;padding:1px 4px;border-radius:3px;">结果确认</span><span leaf="">的说明。</span></p>
</section>
```

### 代码摘录

```html
<section style="margin:0 0 25px;">
<section style="padding:10px 13px;background-color:#6F341C;border-left:2px solid #B04412;border-radius:6px;">
<p style="margin:0;color:#FFFFFF;font-size:13px;line-height:1.85;font-weight:650;margin-bottom:7px;"><span leaf="">等宽摘录</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">label = "sample"</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">　　state = "ready"</span></p>
</section>
</section>
```

### 页尾收束

```html
<section style="margin:0 0 25px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #F0D8C4;">
<p style="margin:0;color:#6F341C;font-size:12px;line-height:1.85;font-weight:650;letter-spacing:0.07em;margin-bottom:6px;"><span leaf="">收尾</span></p><h3 style="margin:0 0 6px;color:#6F341C;font-size:19px;line-height:1.45;font-weight:700;"><span leaf="">读完记住一件事</span></h3><p style="margin:0;color:#3D2D25;font-size:17px;line-height:1.85;font-weight:400;"><span leaf="">先根据自己的情况确认</span><span leaf="" style="background-color:#F5D8C0;color:#3D2D25;font-weight:700;padding:1px 4px;border-radius:3px;">到场时段</span><span leaf="">。</span></p>
</section>
</section>
```

## 3. 文章骨架

对象与期限 → 参与动作 → 条件与材料 → 现场安排 → 唯一参与入口 → 确认方式。

先给活动、人群和时间，接着用参与者视角交代要做的事、条件限制、现场安排和唯一入口。 可见导读按来稿保留，通常随题头或第一组区块出现。使用对应的文章配方替换骨架中的占位段落，并安排可选区块。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:22px 20px 16px;background-color:#FFFFFF;color:#3D2D25;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.85;letter-spacing:0.5px;overflow-wrap:break-word;">
  <p style="margin:0;"><span leaf="">文章区块占位</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 活动邀请 | 邀请题头、截止时间、现场怎么走、参与入口 | 适用对象、到场路线 |
| 共创招募 | 邀请题头、参与角色、如何交接、入选确认 | 贡献说明、候补条件 |
| 征集公告 | 首屏事实卡、提交材料、截止时间、参与入口 | 内容授权、反馈说明 |

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 文章标题 / front matter title | 邀请题头 |
| 二级或三级标题 | 按晴橙主题排章节。「首屏事实卡」承载原稿明确给出的对象、期限或安排。 |
| 普通段落 | 高密度正文 |
| 正文引用 / 引言 | 点睛短引 |
| 加粗、关键词下划线、关键词高亮 | 两种关键词强调。按语义保留原作者的强调 |
| 代码围栏 | 原稿是多行代码或命令时用「代码摘录」。逐行保留原代码。 |
| 行内代码 | 同段使用主题等宽 leaf，沿用段落字号和原字符。 |
| 图片 / GIF / 图注 | 相关插图 |
| 表格 | 参与安排表 |
| 无序 / 有序 / 勾选列表 | 按第四节配方选条目区，保留原顺序、缩进和完成状态 |
| 分隔线 / 引导标签 | 首屏事实卡的风格，保持章节之间留白 |
| 链接或参考材料 | 保留来源名称和与原稿的对应关系，按排版规范处理链接 |
| 作者、来源与结尾 | 页尾收束 |
