# 云白展陈

一屏只聚焦一项成果，沿成果、拆解和反馈展开。适用于作品发布、设计案例、单项成果。

[查看全部 48 个样张](../article-style-demo/theme-previews/theme-cloud-showcase.html)

## 1. 设计变量速查表

| 项目 | 值 |
| --- | --- |
| 主色（题头承载） | `#DFEBFE` |
| 标题色 | `#24486E` |
| 浅底 | `#F2F7FF` |
| 点睛色 | `#6A5295` |
| 正文色 | `#293241` |
| 分隔线 | `#C9D9EF` |
| 页面底色 | `#FFFFFF` |
| 反白色 | `#FFFFFF` |
| 关键词浅底 | `#E1ECFB` |
| 浅底关键词文字 | `#293241` |
| 字体栈 | `-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif` |
| 正文 | `17px / 1.85` |
| 版心与内距 | `677px / 22px 20px 16px` |
| 常规圆角 | `12px` |
| 字距 | `0.5px` |

## 2. 组件 HTML

示例用来确认阅读层级。按来稿替换示例文字、数据和图片地址，保留内联布局与 leaf；没有的栏目按配方省略。组件顺序以第三、四节为准。

### 两种关键词强调

浅底只给决定读者理解或操作的重点。其他要点可用纯粗体，沿用所在段落文字色。

```html
<span leaf="" style="background-color:#E1ECFB;color:#293241;font-weight:700;padding:1px 4px;border-radius:3px;">关键条件</span>
```

```html
<span leaf="" style="font-weight:700;">补充要点</span>
```

### 成果揭示页

```html
<section style="margin:0 0 42px;">
<section style="padding:32px 10px;background-color:#DFEBFE;border-radius:12px;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">作品展陈</span></p><h2 style="margin:0;color:#24486E;font-size:24px;line-height:1.45;font-weight:700;text-align:center;margin:6px 0 8px;"><span leaf="">只呈现一件作品</span></h2><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;"><span leaf="">导语先交代</span><span leaf="" style="font-weight:700;">成果价值</span><span leaf="">与它解决的问题。</span></p>
</section>
</section>
```

### 主视图

```html
<section style="margin:0 0 42px;">
<section style="padding:15px;background-color:#F2F7FF;border:1px solid #C9D9EF;border-radius:12px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="560" height="190" alt="主作品画幅占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.85;color:#24486E;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">作品视图说明占位</span></p>
</section><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;margin-top:9px;"><span leaf="">先看</span><span leaf="" style="background-color:#E1ECFB;color:#293241;font-weight:700;padding:1px 4px;border-radius:3px;">主要成果</span><span leaf="">，细节留到下一屏。</span></p>
</section>
</section>
```

### 一句价值陈述

```html
<section style="margin:0 0 42px;">
<section style="padding:21px 10px;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">核心表达</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;text-align:center;margin:4px 0;"><span leaf="">一句话成果</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;"><span leaf="">补充</span><span leaf="" style="background-color:#E1ECFB;color:#293241;font-weight:700;padding:1px 4px;border-radius:3px;">读者可感知的变化</span><span leaf="">。</span></p>
</section>
</section>
```

### 设计目标卡

```html
<section style="margin:0 0 42px;">
<section style="padding:22px 17px;background-color:#F2F7FF;border:1px solid #C9D9EF;border-radius:12px;box-shadow:0 3px 0 #C9D9EF;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">目标</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;text-align:center;margin:4px 0;"><span leaf="">这次要达成什么</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;"><span leaf="">明确</span><span leaf="" style="background-color:#E1ECFB;color:#293241;font-weight:700;padding:1px 4px;border-radius:3px;">作品目的</span><span leaf="">和使用范围。</span></p>
</section>
</section>
```

### 大留白章节

```html
<section style="margin:0 0 42px;">
<section style="padding:21px 10px;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">章间停顿</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;text-align:center;margin:4px 0;"><span leaf="">拆解成果的第一处细节</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;"><span leaf="">用</span><span leaf="" style="font-weight:700;">关键细节</span><span leaf="">进入下一层。</span></p>
</section>
</section>
```

### 成果局部构图

```html
<section style="margin:0 0 42px;">
<section style="padding:15px;background-color:#F2F7FF;border:1px solid #C9D9EF;border-radius:12px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="560" height="190" alt="局部画幅占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.85;color:#24486E;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">局部展示说明占位</span></p>
</section><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;margin-top:9px;"><span leaf="">让</span><span leaf="" style="background-color:#E1ECFB;color:#293241;font-weight:700;padding:1px 4px;border-radius:3px;">特征细部</span><span leaf="">在图中能被确认。</span></p>
</section>
</section>
```

### 方案一览

```html
<section style="margin:0 0 42px;">
<section style="padding:22px 17px;background-color:#F2F7FF;border:1px solid #C9D9EF;border-radius:12px;box-shadow:0 3px 0 #C9D9EF;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">方案</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;text-align:center;margin:4px 0;"><span leaf="">收拢选定的路线</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;"><span leaf="">描述</span><span leaf="" style="font-weight:700;">核心结构</span><span leaf="">和取舍。</span></p>
</section>
</section>
```

### 前代成果图页

```html
<section style="margin:0 0 42px;">
<section style="padding:15px;background-color:#F2F7FF;border:1px solid #C9D9EF;border-radius:12px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="560" height="190" alt="旧版画幅占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.85;color:#24486E;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">较早方案说明</span></p>
</section><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;margin-top:9px;"><span leaf="">指出</span><span leaf="" style="font-weight:700;">需要重新处理的区域</span><span leaf="">。</span></p>
</section>
</section>
```

### 定稿成果图页

```html
<section style="margin:0 0 42px;">
<section style="padding:15px;background-color:#F2F7FF;border:1px solid #C9D9EF;border-radius:12px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="560" height="190" alt="定稿画幅占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.85;color:#24486E;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">最终方案说明</span></p>
</section><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;margin-top:9px;"><span leaf="">指出</span><span leaf="" style="font-weight:700;">最终图的改动</span><span leaf="">。</span></p>
</section>
</section>
```

### 一个可验证的点

```html
<section style="margin:0 0 42px;">
<section style="padding:22px 17px;background-color:#F2F7FF;border:1px solid #C9D9EF;border-radius:12px;box-shadow:0 3px 0 #C9D9EF;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">证据</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;text-align:center;margin:4px 0;"><span leaf="">使用中的细节</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;"><span leaf="">用</span><span leaf="" style="font-weight:700;">验证依据</span><span leaf="">支撑作品表现。</span></p>
</section>
</section>
```

### 对照结论

```html
<section style="margin:0 0 42px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #C9D9EF;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;letter-spacing:0.05em;"><span leaf="">比较</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">两个阶段怎样不同</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;"><span leaf="">说清</span><span leaf="" style="background-color:#E1ECFB;color:#293241;font-weight:700;padding:1px 4px;border-radius:3px;">对照条件</span><span leaf="">及适用场景。</span></p>
</section>
</section>
```

### 正文陈述

```html
<section style="margin:0 0 42px;">
<section style="padding:8px 0;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;letter-spacing:0.05em;"><span leaf="">案例正文</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">原型观察</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;"><span leaf="">展开展示</span><span leaf="" style="font-weight:700;">过程细节</span><span leaf="">和记录条件。</span></p>
</section>
</section>
```

### 展项清单

```html
<section style="margin:0 0 42px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #C9D9EF;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;letter-spacing:0.05em;"><span leaf="">清点</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">本次展示内容</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;"><span leaf="">列出</span><span leaf="" style="font-weight:700;">要展示的作品位</span><span leaf="">。</span></p>
</section>
</section>
```

### 成果交付说明

```html
<section style="margin:0 0 42px;">
<section style="padding:22px 17px;background-color:#F2F7FF;border:1px solid #C9D9EF;border-radius:12px;box-shadow:0 3px 0 #C9D9EF;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">交付</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;text-align:center;margin:4px 0;"><span leaf="">观众看到的版本</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;"><span leaf="">区分</span><span leaf="" style="background-color:#E1ECFB;color:#293241;font-weight:700;padding:1px 4px;border-radius:3px;">预览素材</span><span leaf="">与定稿说明。</span></p>
</section>
</section>
```

### 署名展签

```html
<section style="margin:0 0 42px;">
<section style="padding:21px 10px;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">作者</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;text-align:center;margin:4px 0;"><span leaf="">作品署名占位</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;"><span leaf="">列出</span><span leaf="" style="background-color:#E1ECFB;color:#293241;font-weight:700;padding:1px 4px;border-radius:3px;">作者与参与角色</span><span leaf="">。</span></p>
</section>
</section>
```

### 插图待补卡

```html
<section style="margin:0 0 42px;">
<section style="padding:22px 17px;background-color:#F2F7FF;border:1px solid #C9D9EF;border-radius:12px;box-shadow:0 3px 0 #C9D9EF;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">展示备注</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;text-align:center;margin:4px 0;"><span leaf="">插图区块占位</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;"><span leaf="">标明</span><span leaf="" style="font-weight:700;">将更换的图片</span><span leaf="">。</span></p>
</section>
</section>
```

### 尾声单句

```html
<section style="margin:0 0 42px;">
<section style="padding:21px 10px;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">结语</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;text-align:center;margin:4px 0;"><span leaf="">回到这件作品</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;"><span leaf="">重申</span><span leaf="" style="background-color:#E1ECFB;color:#293241;font-weight:700;padding:1px 4px;border-radius:3px;">最重要的改动</span><span leaf="">。</span></p>
</section>
</section>
```

### 成果图版

```html
<section style="margin:0 0 42px;">
<section>
<span leaf=""><img src="{{图片地址}}" width="470" height="220" alt="成果占位" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span><p style="margin:0;font-size:13px;line-height:1.85;color:#24486E;font-weight:400;text-align:center;margin-top:6px;"><span leaf="">成果图注占位</span></p>
</section>
</section>
```

### 成果对照矩阵

```html
<section style="margin:0 0 42px;">
<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><thead><tr><th scope="col" style="border-bottom:1px solid #C9D9EF;padding:8px 7px;text-align:left;background-color:#F2F7FF;color:#24486E;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">展项</span></th><th scope="col" style="border-bottom:1px solid #C9D9EF;padding:8px 7px;text-align:left;background-color:#F2F7FF;color:#24486E;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">原型</span></th><th scope="col" style="border-bottom:1px solid #C9D9EF;padding:8px 7px;text-align:left;background-color:#F2F7FF;color:#24486E;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">定稿</span></th></tr></thead><tbody><tr><td style="border-bottom:1px solid #C9D9EF;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#293241;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">作品甲</span></td><td style="border-bottom:1px solid #C9D9EF;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#293241;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">待完善</span></td><td style="border-bottom:1px solid #C9D9EF;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#293241;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">已确认</span></td></tr><tr><td style="border-bottom:1px solid #C9D9EF;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#293241;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">作品乙</span></td><td style="border-bottom:1px solid #C9D9EF;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#293241;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">示意</span></td><td style="border-bottom:1px solid #C9D9EF;padding:8px 7px;text-align:left;background-color:#FFFFFF;color:#293241;font-size:14px;line-height:1.55;overflow-wrap:break-word;"><span leaf="">有细节</span></td></tr></tbody></table>
</section>
```

### 展项字段示例

```html
<section style="margin:0 0 42px;">
<section style="padding:12px 13px;border-left:2px solid #6A5295;border-radius:12px;background-color:#24486E;">
<p style="margin:0;font-size:13px;line-height:1.85;color:#FFFFFF;font-weight:650;margin-bottom:7px;"><span leaf="">展项字段示例</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">version = "sample"</span></p><p style="margin:0"><span leaf="" style="font-family:Consolas,Menlo,monospace;font-size:14px;line-height:1.65;color:#FFFFFF;overflow-wrap:break-word;">　　stage = "review"</span></p>
</section>
</section>
```

### 作品反馈卡

```html
<section style="margin:0 0 42px;">
<section style="padding:22px 17px;background-color:#F2F7FF;border:1px solid #C9D9EF;border-radius:12px;box-shadow:0 3px 0 #C9D9EF;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">反馈</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;text-align:center;margin:4px 0;"><span leaf="">反馈摘要占位</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;"><span leaf="">摘录</span><span leaf="" style="font-weight:700;">明确指向成果的反馈</span><span leaf="">。</span></p>
</section>
</section>
```

### 展示材料清单

```html
<section style="margin:0 0 42px;">
<section style="padding:7px 0 10px;border-bottom:1px solid #C9D9EF;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;letter-spacing:0.05em;"><span leaf="">材料</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;margin:4px 0;"><span leaf="">可交付素材</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;"><span leaf="">列出</span><span leaf="" style="background-color:#E1ECFB;color:#293241;font-weight:700;padding:1px 4px;border-radius:3px;">正式与说明素材</span><span leaf="">。</span></p>
</section>
</section>
```

### 结果复核卡

```html
<section style="margin:0 0 42px;">
<section style="padding:22px 17px;background-color:#F2F7FF;border:1px solid #C9D9EF;border-radius:12px;box-shadow:0 3px 0 #C9D9EF;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">验收</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;text-align:center;margin:4px 0;"><span leaf="">确认展示品版本</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;"><span leaf="">检查</span><span leaf="" style="background-color:#E1ECFB;color:#293241;font-weight:700;padding:1px 4px;border-radius:3px;">提交文件</span><span leaf="">与示意一致。</span></p>
</section>
</section>
```

### 下一件展品

```html
<section style="margin:0 0 42px;">
<section style="padding:21px 10px;">
<p style="margin:0;font-size:13px;line-height:1.55;color:#24486E;font-weight:650;text-align:center;letter-spacing:0.05em;"><span leaf="">预告</span></p><h3 style="margin:0;color:#24486E;font-size:20px;line-height:1.45;font-weight:700;text-align:center;margin:4px 0;"><span leaf="">相关后续成果</span></h3><p style="margin:0;font-size:17px;line-height:1.85;color:#293241;font-weight:400;text-align:center;"><span leaf="">简述</span><span leaf="" style="background-color:#E1ECFB;color:#293241;font-weight:700;padding:1px 4px;border-radius:3px;">相邻主题</span><span leaf="">。</span></p>
</section>
</section>
```

## 3. 文章骨架

成果揭示 → 主视图 → 目标和方案 → 关键细节 → 变化证据 → 展签、交付和尾声。

聚焦一个成果。居中大字、长留白和少量 12px 圆角卡片。视觉重心反复回到主成果，图记则把观看重心沿图组移动。 可见导读按来稿保留，通常随题头或第一组区块出现。使用对应的文章配方替换骨架中的占位段落，并安排可选区块。

```html
<section style="width:100%;max-width:677px;box-sizing:border-box;margin:0 auto;padding:22px 20px 16px;background-color:#FFFFFF;color:#293241;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:17px;line-height:1.85;letter-spacing:0.5px;overflow-wrap:break-word;">
  <p style="margin:0;"><span leaf="">文章区块占位</span></p>
</section>
```

## 4. 文章类型 → 组件配方

| 文章类型 | 核心组件 | 可选组件 |
| --- | --- | --- |
| 作品发布 | 成果揭示页、主视图、成果局部构图、署名展签 | 作品反馈卡、下一件展品 |
| 设计案例 | 设计目标卡、方案一览、前代成果图页、定稿成果图页 | 对照结论、成果对照矩阵 |
| 单项成果 | 一句价值陈述、一个可验证的点、成果交付说明、尾声单句 | 结果复核卡、展示材料清单 |

## 5. Markdown → 组件映射

| 输入 | 对应组件或规则 |
| --- | --- |
| 文章标题 / front matter title | 成果揭示页 |
| 二级或三级标题 | 大留白章节 |
| 普通段落 | 正文陈述 |
| 正文引用 / 引言 | 主视图 |
| 加粗、关键词下划线、关键词高亮 | 两种关键词强调。按语义保留原作者的强调 |
| 代码围栏 / 行内代码 | 展项字段示例 |
| 图片 / GIF / 图注 | 主视图 |
| 表格 | 成果对照矩阵 |
| 无序 / 有序 / 勾选列表 | 按第四节配方选条目区，保留原顺序、缩进和完成状态 |
| 分隔线 / 引导标签 | 大留白章节的风格，保持章节之间留白 |
| 链接或参考材料 | 保留来源名称和与原稿的对应关系，按排版规范处理链接 |
| 作者、来源与结尾 | 尾声单句 |
