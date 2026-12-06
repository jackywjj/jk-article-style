# gzh-design（公众号排版引擎）架构拆解与风格扩展指南

> **用途**：给 Agent 学习用。读完应能回答「这个 skill 为什么这样搭」「模仿它做一套新风格该怎么落文件、怎么定规则、怎么验收」「哪些事绝对不能做」。
>
> **拆解对象**：用户级 Skill `gzh-design` v1.0.0，marketplace 安装版，路径 `/Users/jacky/.workbuddy/skills/gzh-design/`。
> **核实日期**：2026-12-05。**方法**：逐文件读全文（SKILL.md + README + 12 个 references + 4 个 scripts + 预览模板 + 元数据），并实际运行 `component_lint.py` 与 `validate_gzh_html.py` 验证行为。
> **边界**：未真实粘贴微信公众号后台验证、未访问上游 GitHub 仓库、未验证预览页复制按钮在各浏览器的兼容性。这三项均在文中标为「未核实」。
>
> **标记法**：`【事实】` = 有文件行号或实测输出支撑；`【推测】` = 基于结构的判断；`【建议】` = 模仿时应采取的行动；`【未核实】` = 无法从本地材料验证。

---

## 0. 结论先行

1. **【事实】这个 skill 不是「一堆 CSS 模板」，而是一个六层架构**：流程决策在 `SKILL.md`，风格数据在 `references/theme-*.md`，平台硬约束在 `scripts/*.py`，交付外壳在 `assets/`。换风格只应改数据层；改流程或改红线属于改架构，不是换皮肤。
2. **【事实】它有两个工作流**：主流程「排版」（6 步，只读数据）与支流程「自定义主题生成」（3 步，**写入数据层**）。支流程是本 skill 能扩展风格的关键，也是最容易出错的地方。
3. **【建议】模仿做其他风格，正确顺序是：先定平台红线与校验脚本 → 再定主题库文件结构 → 再定题材→风格决策表 → 最后才生成 HTML 组件**。`theme-generator.md` 里反复强调「先推导主题结构模型，再生成区块库，禁止拿现成主题换配色」，这条是风格扩展的第一原则。
4. **【事实】最大风险不是技术，是文档漂移**：本地安装版里至少 13 条互相冲突或不符（详见 §9），包括默认主题三处三个值、主题数量 6 套 vs 7 套、docx 表格行为文档说留占位而脚本实际转成表格、`只此青绿` 库的映射表标题写成「摸鱼绿」、部分平台红线只写在纸面而脚本不检查。**模仿时必须把「单一来源」当硬约束执行，不要靠多份文档互相抄。**
5. **【事实】真正的架构精华是「确定性下沉脚本」**：`component_lint.py` 管组件库源头，`validate_gzh_html.py` 管最终产物，构成 `eval-cases.md` 定义的「改 → 验 → 修」闭环。这套机制与风格无关，换平台也要重建，换风格可直接复用。

---

## 1. 核实范围与方法

### 1.1 已读文件（全部）

| 类别 | 文件 |
|---|---|
| 入口 | `SKILL.md`（174 行）、`README.md`（318 行）、`_skillhub_meta.json` |
| 索引与决策 | `references/theme-index.md`、`references/eval-cases.md` |
| 主题库（7 套） | `theme-zhici-qinglv` / `moyu-green` / `red-white` / `graphite-minimal` / `zen-whitespace` / `moyu-ticket` / `olive-journal` |
| 全文精读的主题库 | `theme-moyu-green.md`（936 行）、`theme-graphite-minimal.md`（702 行）；其余 5 套核对章节结构与关键行 |
| 规则与通用资产 | `references/common-components.md`、`format-normalize.md`、`theme-generator.md`（352 行） |
| 脚本 | `scripts/component_lint.py`、`validate_gzh_html.py`、`wrap_preview.py`、`extract_docx.py` |
| 外壳 | `assets/preview-template.html` |

### 1.2 实际运行的验证（`【事实】`）

| 命令 | 结果 | 说明 |
|---|---|---|
| `python3 scripts/component_lint.py .` | 12 个库，9 干净，**ERROR×0，WARN×3**，退出码 **0** | 3 个 WARN 来自 `theme-moyu-green` / `olive-journal` / `zhici-qinglv` 的四周虚线框 |
| `validate_gzh_html.py --stdin`，输入「部分文字包 span leaf、部分不包」 | WARNING×1（未被包裹），退出码 **0** | 证明部分漏包裹**不阻断交付** |
| `validate_gzh_html.py assets/preview-template.html` | **ERROR×8**，退出码 **1** | 证明预览外壳绝不能进校验/复制范围 |

### 1.3 未核实项

- **【未核实】** 上游仓库是否包含 `LICENSE` / `CONTRIBUTING.md` / `assets/sample-article.md` / `assets/theme-previews/` / `docs/gallery/`。`README.md` 引用了它们（:161-180、:209、:57），但本地安装版目录里**不存在**。`README.md` 是上游 6 套版本残留的可能性高，但不能断言。
- **【未核实】** 微信编辑器对 `<svg>`、`<h4>`、`nodeleaf=""`、>24px 字号的实际容忍度。
- **【未核实】** `document.execCommand('copy')` 在目标浏览器的可用性（`wrap_preview.py` / 预览模板使用）。

---

## 2. 架构总览：六层

| 层 | 承载文件 | 职责 | 换风格时 | 换平台时 |
|---|---|---|---|---|
| L1 入口/触发 | `SKILL.md` frontmatter `description`、`eval-cases.md` 正/反例 | 决定「什么时候该用这个 skill」 | 微调触发词 | 重写 |
| L2 流程与决策 | `SKILL.md` 工作流 0–6 步、Gotchas、智能处理、视觉层级 | 只写**决策和规则**，不写具体 HTML | 基本不动 | 大改 |
| L3 风格数据（权威主稿） | `references/theme-{id}.md` ×7 + `references/theme-index.md` + `common-components.md` | 色板、组件 HTML、骨架、配方表、映射表 | **主要重写对象** | 重写 |
| L4 输入归一化 | `format-normalize.md` + `extract_docx.py` | 万物先转 Markdown | 不动 | 可能重写 |
| L5 确定性校验 | `component_lint.py`（源头）、`validate_gzh_html.py`（产物） | 把平台红线从「模型自觉」变成「脚本兜底」 | 不动 | **必须重写** |
| L6 交付外壳 | `wrap_preview.py` + `assets/preview-template.html` | 生成带复制按钮的预览页 | 不动 | 重写 |

### 2.1 数据流（文字版）

```
非 Markdown 输入
   └─ L4 归一化 → Markdown 草稿 → 结构确认
Markdown
   └─ L2 解析结构 → 判定文章类型
        └─ 查 theme-index.md（L3，单一来源）→ 选定主题
             └─ 读 theme-{id}.md + common-components.md（L3，两份）
                  └─ 查配方表 → 按骨架装配 → 生成纯 <section> 正文
                       └─ L5 validate_gzh_html.py（ERROR 清零）
                            └─ L6 wrap_preview.py → 干净正文 + 预览页
```

第二条链（写入数据层）：

```
用户要新风格 → theme-generator.md 收集偏好 → 推导主题结构模型
   → 生成 45~75 Block 预览 HTML（assets/theme-previews/{id}.html）
   → 用户整页确认 → 转换 + 补 span leaf + 去 id + 补齐五章节
   → 写 references/theme-{id}.md → 登记 theme-index.md
   → L5 component_lint.py 0 ERROR → 成为常驻可选主题
```

### 2.2 四条设计思想（`README.md`:153-159、:184-190）

1. **约束优于自由**：预设色板 + 固定组件保住输出下限，不让模型现场发挥。
2. **确定性下沉脚本**：死规则交给校验脚本，模型只做内容判断。
3. **数据与决策分离**：`SKILL.md` 明确「具体 HTML 一律从组件库取，不要凭记忆手写」（`SKILL.md`:15、:49）。
4. **换模型不走样**：排版逻辑沉淀在组件库与脚本，不依赖某家模型能力。

---

## 3. 目录结构与文件职责（结构如何分布）

### 3.1 本地实际结构

```
gzh-design/
├── SKILL.md                       # L2 流程与规则（Agent 入口，不含 HTML 实现）
├── README.md                      # 给人看的宣传/说明（非权威，见 §9）
├── _skillhub_meta.json            # marketplace 安装元数据
├── references/                    # L3 数据层（12 个 .md）
│   ├── theme-index.md             # ★ 主题信息单一来源
│   ├── theme-{id}.md ×7           # ★ 每套主题的完整组件库
│   ├── common-components.md       # 跨主题通用增量库（代码块/图片/小标签）
│   ├── theme-generator.md         # 风格生成工作流 + 生成提示词
│   ├── format-normalize.md        # 输入归一化规则
│   └── eval-cases.md              # 触发/选择回归用例 + 可验证循环
├── scripts/
│   ├── component_lint.py          # L5 源头关：扫 references/*.md 的 ```html 块
│   ├── validate_gzh_html.py       # L5 产物关：扫最终 HTML
│   ├── extract_docx.py            # L4 docx → Markdown（零依赖）
│   └── wrap_preview.py            # L6 预览页生成
└── assets/
    └── preview-template.html      # L6 预览外壳模板（{{TITLE}} / <!--GZH_CONTENT-->）
```

### 3.2 三条结构纪律（`【建议】` 模仿时照搬）

1. **`SKILL.md` 只放流程与决策，不放 HTML 实现。** 组件库是唯一 HTML 来源；一旦 `SKILL.md` 里开始出现组件代码，就会出现两处主稿、必然漂移。
2. **`theme-index.md` 是主题元信息的唯一权威来源。** 它管：主题清单、主色、适用场景、组件库文件名、正文下划线 CSS、英文标识（`theme-index.md`:3-5、:25-27）。任何其它文件不得再抄一份色值表当权威。
3. **预览 HTML 与主题库是「刻意的两份主稿」，分工必须写死**：预览页保留 45~75 个全量 Block 供整页确认；正式主题库只精选 20~35 个核心组件（`theme-generator.md`:49）。二者不是重复维护，是「全量展示」与「可用实现」两种用途。

### 3.3 预览外壳与正文的隔离边界（关键）

`assets/preview-template.html` 本身**满含平台禁用项**：`<div>`、`class`、`id`、`<style>`、`<script>`、`<button>`、`position:fixed`、`@media`。实测对它跑 `validate_gzh_html.py` 得到 **ERROR×8、退出码 1**。

架构上靠两点保证不污染产物：

- `wrap_preview.py`:7-9 明确「校验请对原始 section 文件跑，本预览页含 script/style，不参与校验」。
- 复制按钮的 JS 只选中 `#gzh-content` 内的节点，按钮和脚本**不在被复制的 section 内**。

**【建议】** 模仿时把这条边界写成显式规则并加回归用例：预览页永远不参与产物校验，干净正文文件永远不含任何文档外壳。

---

## 4. 两条工作流

### 4.1 排版主流程（`SKILL.md`:17-101）

| 步 | 动作 | 关键约束 |
|---|---|---|
| 0 | 输入归一化 | 非 Markdown 先读 `format-normalize.md` 转草稿并做结构确认；「直接排/一键」进全自动模式，跳过提问但交付时补决策说明 |
| 1 | 选主题（自动推荐制） | 读 `theme-index.md`；据题材推荐 + 用户一步确认；用户已指定则不问；主题为空则停止，不许编造 |
| 2 | 读两份组件库 | 主题专属 `theme-{id}.md` **＋** 通用 `common-components.md`，缺一不可 |
| 3 | 解析结构 + 判定文章类型 | 识别 10 类 Markdown 元素；判定 7 类文章类型（教程/盘点/观点/访谈/数据/随笔/案例） |
| 4 | 按配方装配 | **先查配方表**定核心组件组合，再按主题骨架顺序装配；组件按语义匹配，不按编号；一篇文章只用一套主题 |
| 5 | 强制校验 | 跑 `validate_gzh_html.py`，ERROR 清零；半角标点 WARNING 也要修到 0 |
| 6 | 输出 | 纯 `<section>…</section>` 正文片段（无 DOCTYPE/html/head/body）＋ 带复制按钮的预览页 |

### 4.2 主题生成支流程（`SKILL.md`:151-160、`theme-generator.md`:11-62）

1. **收集偏好**：主题描述必填（或参考图），名称/ID/五色/字体/三类 TAG/圆角/阴影可空自动补全；**一次问全，不逐字段追问**。
2. **生成区块库 HTML**：用 `theme-generator.md` 末尾【生成提示词】原样执行，产出 45~75 个 Block，存 `assets/theme-previews/{theme-id}.html`，全部区块在同一页连续排布，用户**整页一次浏览**确认。
3. **转换 + 登记**：补 `<span leaf="">`、去掉预览用 `id`、补齐五章节、平台红线复查、登记 `theme-index.md`、跑 `component_lint.py` 到 0 ERROR。之后与内置主题完全同权。

### 4.3 二者的关系（`【事实】`）

支流程是**数据层的唯一写入口**。主流程永远只读 `references/`，不写。这条「读/写分离」决定了扩展风格不会破坏既有排版能力——也是模仿时最该保留的架构性质。

---

## 5. 主题库文件的标准结构（模仿时直接照抄）

### 5.1 规范最小集 vs 实现惯例

`SKILL.md`:162-172 规定新主题**必须**含 5 项：

1. 设计变量速查表
2. 各组件完整 HTML（内联样式 + `<span leaf="">`）
3. 完整文章模板骨架
4. 文章类型 → 组件组合配方表
5. Markdown → 组件映射规则表

`【事实】` 实测 7 套主题库**都**是 7 个区块（多两个）：头部说明块、视觉层级表。章节标题命名不统一（例：`theme-zen-whitespace.md`:484 写「视觉层级设计（3 层递进）」，其余写「视觉层级（3 层递进）」）。

`【建议】` 按 7 区块写，5 项是硬门槛、2 项是惯例；**章节标题统一成固定字符串**，便于脚本或 Agent 定位。

### 5.2 每个区块的作用（为什么不能省）

| 区块 | 作用 | 省掉的后果 |
|---|---|---|
| 头部说明 + WeChat 兼容铁律 | 写死该主题的平台注意事项（装饰性空元素要放 `<span leaf=""><br></span>`、不在 `<strong>` 上打 `font-size`、不混字号） | 组件被微信「自动纠正」后样式重写 |
| 设计变量速查表 | 主色/浅底/深字/标题色/正文色/分割线/字号/行高/最大宽度/边距/字体栈 | 换色无依据，通用增量库无法参数化 |
| 组件 HTML | 唯一可取用的实现；用 `{{占位}}` 标注可替换处，并附「可替换元素」说明与文案策略 | 模型只能凭记忆手写 HTML，风格飘忽 |
| 视觉层级（3 层） | 锚点层 ≤5 处 / 标记层每段 1–3 处 / 容器层按需 + 克制原则（配额） | 到处加粗等于没有重点 |
| 完整文章模板骨架 | 注释式装配顺序 + 「骨架铁律」（例：摸鱼绿目录必须紧跟封面之下；石墨极简引言卡在最前、导读在前言之后） | 跨主题套骨架，结构错乱 |
| 文章类型 → 配方表 | 7 类文章各给「核心组件组合 + 点缀组件」，点缀种类 ≤3，并写明「所有类型共用的固定结构」 | 逐段随机选组件，同类文章气质不稳（`SKILL.md`:70 明确点名） |
| Markdown → 映射表 | 每个 Markdown 元素对应哪个组件，含 `==高亮==`/`++下划线++`/`~~删除线~~` 等扩展语法 | 装配无依据，元素遗漏 |

### 5.3 可复制的文件骨架

````markdown
# 公众号排版组件库 —— {主题中文名}

> **使用说明** / **设计风格**（气质、密度、适用场景）
> **平台限制须知**：禁用项 / 可用项
> **WeChat 兼容铁律**：装饰性空元素、字号、position、空结构区

## 设计变量速查表
（纯文本色板 + 字号/行高/最大宽度/边距 + 字体栈）

## 组件 1 全局容器
```html
<section style="max-width:677px;...">…</section>
```
（以下组件 2…N，每个含完整 HTML + {{占位}} + 可替换元素说明 + 文案策略）

## 完整文章模板骨架
```html
<section …>
  <!-- 1. 封面 / 引言卡 -->
  <!-- 2. 目录 / 导读（明确相对位置） -->
  <!-- 3. 前言正文 -->
  <!-- 4. 第一章 … 第 N 章 -->
  <!-- 5. 结语章（编号变体） -->
  <!-- 6. END / 签名区（有且仅有一处） -->
</section>
```
**骨架铁律**：……

## 视觉层级（3 层递进）
| 层级 | 样式 | 用途 | 频率 |
（附克制原则与配色配额）

## 文章类型 → 组件组合配方
| 文章类型 | 核心组件组合 | 点缀组件 |
（7 类 + 「所有类型共用固定结构」一行）

## Markdown → {主题名}排版 映射规则
| Markdown 元素 | 对应组件 | 说明 |
````

### 5.4 三张表怎么填（`【建议】`）

- **配方表**：先列 7 类文章类型（与 `SKILL.md`:66 保持一致），每类 2–4 个核心组件；点缀组件 ≤3 种；最后写死共用固定结构。核心组件决定「主旋律」，点缀只按内容出现处使用。
- **映射表**：必须覆盖 `SKILL.md`:53-64 的全部 10 类元素 + 扩展标记；代码块/图片/GIF 一律指向 `common-components.md` 的 1a/1b/1c/2a/2b，除非本主题有等价语义组件（有则优先用主题库版本，保持气质一致）。
- **视觉层级表**：三层 + 明确配额。例：石墨极简把橙色 `#F97316` 全篇 ≤3 处写成硬配额，所有橙色用法共享（`theme-graphite-minimal.md`:642-647）；摸鱼绿把主色锚点 ≤5 处、黄色高亮每段 ≤2 处写成配额（`theme-moyu-green.md`:879-883）。

---

## 6. 模仿做新风格：完整 SOP

> 以下每一步都给「输入 / 动作 / 产物 / 验收」。`【建议】` 全部为模仿时的行动项。

| Step | 输入 | 动作 | 产物 | 验收 |
|---|---|---|---|---|
| 0 | 目标平台 | **先确认平台红线清单**，把它写成 `SKILL.md` 的「平台红线」+ 校验脚本。同平台换风格可复用现有两脚本；换平台必须重写 | 红线清单 + 脚本 | 脚本能对违规样本报 ERROR 且退出码非 0 |
| 1 | 一句风格描述或参考图 | 一次性收集偏好：名称/ID/描述/五色/字体/三类 TAG/圆角/阴影。只有描述（或图）必填 | 偏好表 | 一次问全，不逐字段追问 |
| 2 | 偏好表 | **先推导「主题结构模型」**：偏叙事/说明/目录/情绪/数据？高密度还是大留白？标题体系是刊头/栏目条/文档章节/标签索引/便签？媒体/流程/对比/数据/结尾各自的视觉语法？ | 结构模型（写在生成提示词内部，不落文件） | 能说清 4 类判断，不能回答「先拿 XX 主题改」 |
| 3 | 结构模型 | 按结构模型生成 45~75 个 Block 的区块库 HTML，元信息注释齐全，纯 inline style，占位文案必须是「结构占位 + 语义占位」，不写真实产品/品牌/城市/价格 | `assets/theme-previews/{id}.html` | 全量区块在同一页连续排布；整页一次确认，不逐块问 |
| 4 | 用户确认的预览 | 转换为标准主题库：补 `<span leaf="">`（装饰性空元素放 `<span leaf=""><br></span>`）、去掉预览用 `id`、`<a>` 改 `<span>`、`table` 只留真实表格语义、精选 20~35 个核心组件编组为组件族、补齐五章节 | `references/theme-{id}.md` | 逐条对照 §5.1 清单 |
| 5 | 新主题库 | 写「骨架铁律」「配方表」「映射表」「视觉层级配额」；下划线 CSS 从强调色/装饰色推导一条 `border-bottom` | 同上 | 7 区块齐全，配方表覆盖 7 类文章 |
| 6 | 主题元信息 | 在 `theme-index.md` 登记一行：主题名 / 主色 / 适用场景 / 组件库文件 / 正文下划线 CSS | `theme-index.md` | **同一信息只此一处**；ID 与已有主题不冲突 |
| 7 | 全套数据层 | 跑 `python3 scripts/component_lint.py .`；有 ERROR 回到 Step 4 | 检查报告 | ERROR=0；主题名/ID 冲突要提示换名或确认覆盖，不静默覆盖 |
| 8 | 生成产物 | 用新主题排一篇含代码块/图片/引言/多章节的真实文章，跑 `validate_gzh_html.py`；再跑 `eval-cases.md` 的触发与主题选择回归 | 干净正文 + 预览页 + 报告 | 两关全绿；回归用例全部通过 |

### 6.1 三条最容易做错的地方

1. **「换配色」不等于「新风格」**。`theme-generator.md`:75-91 反复禁止：不能选现成主题当母版改写；区块集合比例、命名、先后节奏、信息密度、容器形式、装饰语言都要体现主题差异；即使都必须覆盖通用语义类型，也不能变成「同一套区块换皮肤」。
2. **预览态与正式态是两套规则**。预览 HTML 允许 `id="block-*"`、`<a>`、更宽标签集；正式主题库**禁止 id**、`<a>` 改 `<span>`、字号 ≤24px（`theme-generator.md`:38-40、:53）。转换环节漏掉任一条，`component_lint.py` 会抓到（id 是 ERROR）。
3. **生成阶段与入库阶段的规范优先级**：`SKILL.md`:160 明确「生成阶段以提示词规则为准；转换进主题库阶段以本文件『平台红线』和『添加新主题的规范』为准，冲突时后者优先」。**入库后以平台红线为最高优先级。**

---

## 7. 规范清单（必须遵守）

### 7.1 单一来源与命名

| 规则 | 依据 | 违反后果 |
|---|---|---|
| 主题清单、主色、适用场景、组件库文件名、下划线 CSS 只在 `theme-index.md` 维护 | `theme-index.md`:3、:25-27 | 色值双轨、默认主题漂移（见 §9.1） |
| 英文标识 = 组件库文件名去掉 `theme-` 与 `.md` | `theme-index.md`:5 | 产物命名与引用错乱 |
| `THEME-ID` 以 `theme-` 开头，仅小写字母/数字/连字符，12–40 字符 | `theme-generator.md`:117-128 | 文件名非法、ID 冲突 |
| 主题名/ID/描述三者一致；冲突时提示换名或确认覆盖，不静默覆盖 | `theme-generator.md`:131、:62 | 覆盖既有主题 |

### 7.2 平台红线（正式产物 / 主题库组件）

`【事实】` `SKILL.md`:126-130 的完整口径：

- **禁止**：`<style>` / `<script>` / `<div>`；`class` / `id` 属性；`position:fixed/absolute/sticky`；`float`；`@media` / `@keyframes`；`display:grid`；CSS 变量；外部字体/CSS。
- **必须**：样式全部内联 `style`；**所有文字节点**用 `<span leaf="">文字</span>` 包裹；装饰性空元素内放 `<span leaf=""><br></span>`。
- **可用**：`display:flex`（有限）、`linear-gradient`、`border-radius`、`box-shadow`、`<section>/<p>/<span>/<strong>/<img>/<h3>`。
- 补充（`common-components.md`:7、`theme-generator.md`:261、:279）：字号 ≤24px；不用 `<svg>` / `video` / `form` / `button` / `iframe`；`table` 仅用于真实数据表格；纯静态，不依赖点击/悬停/脚本。

### 7.3 组件编写

- HTML 一律内联 + `<span leaf="">`；`{{占位}}` 标注可替换处；附「可替换元素」说明（`SKILL.md`:167、`theme-moyu-green.md`:163-169）。
- **不在 `<strong>` 上打 `font-size` / `border-bottom`；不在同一个 `<p>` 里混多个字号**——微信编辑器会「自动纠正」重写样式；拆成多个 `<p>`，高亮挂外层 `<span>`（`theme-moyu-green.md`:13、`theme-graphite-minimal.md`:14）。
- 代码块：每行一个 `<p style="margin:0">`，**绝不用 `white-space:pre`**；缩进只用全角空格 `　`，行距靠 `line-height:1.6`（`common-components.md`:33、`SKILL.md`:148）。
- 图片：`<img>` 一律 `max-width:100%;height:auto;display:block;margin:0 auto`，**不用 `width:100%`**；只有表格/封面卡/流程图等布局元素才用 `width:100%`（`SKILL.md`:139）。
- 通用增量库用红白色值做示例，换主题时按 `common-components.md`:123-127 的换色规则替换为主色/浅底/深字；无色块极简主题把竖条细化到 2–3px、去掉底色。
- 正文强调/小标题用左竖条或药丸标签，**不用四周虚线框 `dashed`**；唯一例外是主题库明确定义的虚线组件（摸鱼绿 quote-box / oneliner-card）和「待补素材居中板块」2c（`SKILL.md`:145、`common-components.md`:112）。

### 7.4 内容与文案

- 章节自动编号按 `##` 顺序 `01/02/03…`，结语变体只用于末章（`∞` / `///` / `THE END`，按主题库指定）。
- 每个正文段落主动标 1–3 个 4–15 字关键词下划线；即使原文无加粗也要标（`SKILL.md`:107）。
- 正文全角标点；生成时**直接写弯引号**，不事后替换；代码块/行内代码/URL/英文专名内保持半角（`SKILL.md`:116）。
- 署名**不写死人名**：用 `{{作者名}}` / `{{简介}}` 占位；原文末尾已有签名段则沿用并**并入唯一签名区**（`SKILL.md`:110-114、:137）。
- 目录是精选 3 个看点，不是全量章节列表；图片说明只有原文真有 alt 才生成，不硬造；无真实图片 URL 时整行删掉占位图，不留占位符（`SKILL.md`:138、:143-144）。
- 不增删原文实质内容；每个段落、每张图都要转换（`SKILL.md`:142）。

### 7.5 装配与校验

- 一篇文章只用所选主题 + 通用库的组件，**不跨主题混用**（`SKILL.md`:77、:140）。
- 组件按**语义**匹配，不套固定编号——各主题库编号不统一（`SKILL.md`:75）。
- 骨架顺序以所选主题库为准，不套其它主题骨架（`SKILL.md`:74）。
- 产物是纯 `<section>…</section>` 片段，**不包** `<!DOCTYPE>` / `<html>` / `<head>` / `<body>`（`SKILL.md`:93）。
- 生成后必跑 `validate_gzh_html.py`；ERROR 清零，半角 WARNING 也修到 0（`SKILL.md`:80-89）。
- 维护时按 `eval-cases.md`:67-77 的闭环：改 → `component_lint.py`（源头）→ 生成 → `validate_gzh_html.py`（产物）→ 任一关不过回到改。

---

## 8. 不能做（负面清单）

| # | 禁止 | 原因 / 证据 |
|---|---|---|
| 1 | 拿现成主题当母版，只换配色/圆角/字体 | `theme-generator.md`:75-91、:350 反复禁止；骨架必须来自偏好推导；不同主题不能是「同一套区块换皮肤」 |
| 2 | 在 `SKILL.md` 里手写组件 HTML、或凭记忆写组件 | `SKILL.md`:15、:49；会造成两处主稿 |
| 3 | 跨主题借组件、或一篇文章混两套主题 | `SKILL.md`:77、:140 |
| 4 | 把预览页的 `id` / `class` / `<a>` / `<script>` / `<style>` 带进正式主题库或正文 | 平台红线；实测预览外壳跑校验得 ERROR×8 |
| 5 | 把预览页交给 `validate_gzh_html.py` 校验，或把外壳一起复制进公众号 | `wrap_preview.py`:7-9；校验只对干净正文文件跑 |
| 6 | 跳过 `component_lint.py` / `validate_gzh_html.py` 直接交付 | `SKILL.md`:80、:157、:172；两关是硬门槛 |
| 7 | `theme-index` 为空时凭记忆编造主题 | `SKILL.md`:40、`eval-cases.md`:29；应停止并提示先加主题 |
| 8 | 写死作者名（如固定「甲木」）、硬造图片 URL / 图片说明、把 `{{占位}}` 留在产物里 | `SKILL.md`:110、:138、:143 |
| 9 | 用四周虚线框包标题做强调；用 `white-space:pre` 写代码块 | `SKILL.md`:145、:148；`component_lint.py` 对前者报 WARN、对后者报 ERROR |
| 10 | 把平台红线写成「靠模型记得住」而不是脚本检查 | 与整个架构思想相悖；`validate_gzh_html.py`:2-5 的立意 |
| 11 | 一份结论（色值、默认主题、主题数量、选择策略）在多处文档各写一遍 | §9 的 12 处漂移全部由此产生 |
| 12 | 复刻参考图里的具体文字、Logo、商标、人物、可识别版权主体或完整构图 | `theme-generator.md`:168；只做风格转译 |
| 13 | 生成真实产品页/落地页/App 界面感的占位文案 | `theme-generator.md`:226-235；只能写「结构占位 + 语义占位」 |
| 14 | 用 `table` 做卡片栅格/分栏/按钮排布等布局 | `theme-generator.md`:269、:282；`table` 仅真实表格语义 |
| 15 | 生成任何需要点击/悬停/脚本才成立的交互组件 | `theme-generator.md`:284、:298；必须纯静态成立 |
| 16 | 一端改了组件库、另一端不同步预览 HTML 与 `theme-index` | `theme-generator.md`:60；改主题要同步改两处并重跑 lint |

---

## 9. 实测发现的漂移与冲突（重点，模仿时必须避免）

> 全部为 `【事实】`，证据为本地文件行号或实测输出。`【建议】` 为处理方式。这一节是本次拆解最有价值的部分：**一个声明了「单一来源」的 skill，仍会因为文档互相抄写而产生 13 条漂移。**

### 9.1 数量与默认值不一致

| # | A 处 | B 处 | 冲突 | 证据 |
|---|---|---|---|---|
| 1 | `theme-index.md`:11 第一行 = **只此青绿**（共 7 套） | `SKILL.md`:37、`eval-cases.md`:26、:33 说「默认首选 theme-index 第一行（**摸鱼绿**）」 | 第一行不是摸鱼绿；主题数 7 不是 6 | `theme-index.md`:11-17 |
| 2 | `README.md`:9、:27、:82-89 说 **6 套**精选主题，名单无「只此青绿」 | `theme-index.md` 登记 **7 套**；`_skillhub_meta.json`:8 描述列了「只此青绿」 | 版本残留 | 三份文件对照 |
| 3 | `SKILL.md`:37 默认 = 第一行（摸鱼绿） | `format-normalize.md`:69 全自动默认 = **红白色系**；`theme-index.md`:22 全自动默认 = **第一行** | 三处三个默认值 | 三份文件对照 |
| 4 | `theme-index.md`:21「用户没指定时把全部主题列给用户选，**不替用户定**」 | `SKILL.md`:25-30、`eval-cases.md`:24-27「**自动推荐制**，据题材主动推荐再一步确认」 | 选择策略相反 | 三份文件对照 |

`【建议】` 模仿时：默认值、主题数量、选择策略只写在 `theme-index.md` 一个文件；其它文件只写「见 theme-index」，**不复述具体值**。第 1 条尤其典型：`SKILL.md` 把「第一行」和「摸鱼绿」两个事实绑在一句话里，索引表一改就错。

### 9.2 文档说一套、脚本做一套

| # | 文档 | 实现 | 证据 |
|---|---|---|---|
| 5 | `format-normalize.md`:22：docx「表格会留 `[表格：…]` 占位」；`extract_docx.py`:11-12 docstring 同 | `extract_docx.py`:96-111 把表格**转成 Markdown 表格**；:110 注释自己改成「计数改为转换的表格数」 | 代码 + 注释同时漂移 |
| 6 | `README.md`:149、`eval-cases.md`:73-76、:76 宣称源头关「查正文四周虚线框，须 0 ERROR」 | `component_lint.py`:60-62 把它判为 **WARN**；:93 退出码只看 ERROR；实测 **WARN×3、ERROR×0、退出码 0** | 实测输出 |
| 7 | `SKILL.md`:89、`eval-cases.md`:48 要求「半角 WARNING 同样修复到 0 再交付」 | `validate_gzh_html.py`:165 `sys.exit(1 if errors else 0)`，WARNING **不影响退出码**；清零只靠人读输出 | 代码 |
| 8 | `SKILL.md`:134 Gotchas 说「漏 `<span leaf>` 包裹是最常见致命错，靠校验脚本兜底」 | `validate_gzh_html.py`:115-123：只有「全文 0 个 span leaf」才是 ERROR；**部分漏包裹只给 WARNING**。实测输入「部分包裹部分漏」→ WARNING×1、**退出码 0** | 实测输出 |
| 9 | `SKILL.md`:116 要求半角 `. ! ? :` 都改全角 | `validate_gzh_html.py`:43 `HALF_PUNCT = r"[一-鿿㐀-䶿][,;!?]"` 只查 `, ; ! ?`，**不查 `.` 和 `:`** | 代码 |

`【建议】` 模仿时：写一条规则就问「哪个脚本检查它？检查失败会不会让交付失败？」无法回答的规则，要么补脚本、要么降级为「建议」并如实标注，不要写成「强制」。

### 9.3 纸面红线 vs 已登记主题库

| # | 纸面规则 | 内置库实际 | 脚本是否兜底 |
|---|---|---|---|
| 10 | `theme-generator.md`:261、:279 禁 `>24px` 字号、禁 `<svg>`；`SKILL.md`:130 可用标签只有 `h3` 无 `h4` | `theme-graphite-minimal.md`:134 用 `font-size:48px` 水印编号；`theme-moyu-green.md`:803/809/815 用 `<svg>`、:349/365/379/661 用 `<h4>`、:831 用 `nodeleaf=""` | **两脚本都不检查**字号、`svg`、`h4`、`nodeleaf` |
| 11 | `SKILL.md`:145 禁四周虚线框（例外：主题库明确定义的组件） | `theme-moyu-green.md`:423 quote-box、`theme-olive-journal`、`theme-zhici-qinglv` 都有；`component_lint.py` 一律报 WARN | 实测 3 个 WARN |

`【事实】` 另有 `theme-graphite-minimal.md`:133 用 `position:relative`，:160 自行解释「仅 fixed/absolute/sticky 被禁」——校验脚本确实只查这三种，此处属**文档表述不全**而非违规。

`【建议】` 模仿时：把「可用标签白名单」「字号上限」这类规则明确写进 lint，否则内置库迟早破例，规则就变成纸面条文。同时要允许「主题特征例外」有显式登记机制（例如把摸鱼绿的虚线组件登记为例外名单，而不是让 lint 一直报 WARN）。

### 9.4 生成器移植债与复制残留

| # | 现象 | 证据 | 影响 |
|---|---|---|---|
| 12 | 生成提示词里残留外部项目指涉：「wpwexin 主题文件 / theme-mono-magazine.html」、固定占位图域名 `placehold.orence.net`；`theme-generator.md`:39 只能靠一段「本 skill 语境适配」补丁打圆场 | `theme-generator.md`:39、:71、:92、:288、:350 | 模仿时若照抄提示词，会把别人的仓库路径和域名带进来；必须先把外部指涉清理成本 skill 自己的术语 |
| 13 | `只此青绿` 主题库的映射表标题写成「Markdown → **摸鱼绿**排版 映射规则」 | `theme-zhici-qinglv.md`:905 | 典型的「复制主题库改风格」没改干净；正是做新风格时最容易犯的错 |

### 9.5 本地安装版裁剪（`【未核实】`）

`README.md` 引用的 `LICENSE`、`CONTRIBUTING.md`、`assets/sample-article.md`、`assets/theme-previews/theme-mono-blue-editorial.html`、`docs/gallery/`、`docs/all-themes.md` 在本地目录中**均不存在**（`README.md`:57、:161-180、:209、:243、:288）。`【推测】` 这是 marketplace 安装包的裁剪结果，README 来自上游 6 套版本。`【建议】` 研究或模仿时以**本地实际文件**为准，不要按 README 的目录结构找文件。

---

## 10. 迁移到「其他风格 / 其他平台」的架构决策

> 用户说「做其他风格」可能指换视觉风格，也可能指换输出平台（小红书图文、邮件 HTML、PPT、PDF 等）。二者改动范围完全不同。

| 架构层 | 同平台换风格 | 换平台 | 说明 |
|---|---|---|---|
| L1 触发词 | 微调 | 重写 | 描述里的平台词决定触发 |
| L2 流程与 Gotchas | **基本不动** | 大改 | 骨架、智能处理（章节编号/下划线/签名）是公众号内容习惯，别照搬 |
| L3 主题/风格数据 | **主要重写对象** | 重写 | 组件 HTML 必须按新平台的可用标签重做 |
| L4 输入归一化 | 不动 | 视情况 | Markdown 作为中间格式通常可保留 |
| L5 平台红线 + 两个校验脚本 | **可整体复用** | **必须重写** | 这是最容易被漏掉的一层；换平台仍用公众号红线会全盘失效 |
| L6 交付外壳 | 不动 | 重写 | 复制按钮/预览页形态随平台变 |
| 决策层映射（题材→风格、文章类型→配方） | 按新风格重填 | 重写 | 配方表与文章类型分类是内容侧约定 |

**【建议】判断顺序**：先定目标平台的红线与校验脚本（L5）→ 再定主题库文件结构（L3）→ 再定题材/文章类型到风格的映射表（L2 决策层）→ 最后才生成组件 HTML。反过来做（先画漂亮组件）会得到一个「看起来对、粘上去全塌」的技能。

**【建议】可复用与不可复用的分界**：
- 可直接复用：读/写分离的两条工作流、单一来源索引、配方表机制、双关卡「改→验→修」闭环、预览与产物隔离、回归用例清单。
- 必须重做：平台红线、可用标签白名单、`<span leaf="">` 这类平台特有写法、复制/粘贴交付方式、全角标点与签名等平台内容习惯。

---

## 11. 给 Agent 的执行 Checklist（验收标准）

### 新增风格前

- [ ] 确认目标平台，红线清单已写成脚本可检查的规则（不是只写在文档里）。
- [ ] 确认 `theme-index.md` 是唯一权威；默认值、数量、色值、选择策略不在其它文件复述。
- [ ] 偏好一次问全；只有主题描述（或参考图）必填。

### 生成中

- [ ] 先推导主题结构模型（叙事/说明/目录/情绪/数据倾向、密度、标题体系、各区视觉语法），再生成区块。
- [ ] 没有拿任何现有主题当母版改写；区块类型、命名、节奏、容器形式体现差异。
- [ ] 45~75 个 Block，纯 inline style，元信息注释齐全，占位文案是「结构占位 + 语义占位」。
- [ ] 预览页全量区块一页连续排布，整页一次确认；不逐块问。
- [ ] 参考图只做风格转译，不复刻文字/Logo/人物/构图。

### 入库前

- [ ] 所有文字节点补 `<span leaf="">`；装饰性空元素补 `<span leaf=""><br></span>`。
- [ ] 去掉预览用 `id`；`<a>` 改 `<span>`；`table` 只留真实表格语义。
- [ ] 主题库 7 区块齐全，其中 5 个必备章节一项不缺；骨架铁律、配方表（7 类 + 点缀 ≤3）、映射表（全元素）都写了。
- [ ] 视觉层级三层 + 明确配额；下划线 CSS 从强调色/装饰色推导。
- [ ] 文件内没有残留其它主题的名字（对照 §9.4 第 13 条）。

### 登记与交付前

- [ ] `theme-index.md` 新增一行（主题名/主色/适用场景/组件库文件/下划线 CSS）；ID 唯一、命名合法、无冲突。
- [ ] `python3 scripts/component_lint.py .` → **ERROR=0**（WARN 需逐条判断是否为主题特征例外）。
- [ ] 用新主题排一篇含代码块/图片/引言/多章节的文章 → `validate_gzh_html.py` → **ERROR=0 且半角 WARNING=0**。
- [ ] 跑完 `eval-cases.md` 的触发、主题选择、关键行为、格式兼容、自定义主题生成全部用例。
- [ ] 产物是纯 `<section>` 片段；预览页不参与校验；干净正文与预览页两个路径都告知用户。

### 维护时

- [ ] 改组件库 → 同步改预览 HTML 与 `theme-index.md` → 重跑两关。
- [ ] 改 `description` / 加主题 / 调路由后，重跑 `eval-cases.md` 触发正/反例。
- [ ] 删主题 = 删 `theme-{id}.md` + 预览 HTML + `theme-index` 对应行，三处一起。

---

## 12. 事实 / 推测 / 建议 / 待确认 分类

| 类别 | 条目 |
|---|---|
| **【事实】** | 六层架构、两条工作流、7 套主题库均含 7 区块、两条校验脚本的实际行为与退出码、§9 全部 13 条漂移、预览外壳 ERROR×8、部分漏 span leaf 退出码 0、`component_lint` 实测 WARN×3/ERROR×0 |
| **【推测】** | README「6 套」与本地「7 套」的差异来自上游版本残留；marketplace 安装包被裁剪 |
| **【建议】** | §3.2 三条结构纪律、§5 文件骨架、§6 SOP、§7 规范清单、§8 负面清单、§10 迁移矩阵、§11 Checklist |
| **【未核实】** | 上游仓库文件是否齐全；微信编辑器对 svg/h4/48px/`nodeleaf` 的实际容忍度；`document.execCommand('copy')` 浏览器兼容性；真实粘贴公众号后台的视觉效果 |

---

## 附录 A：实测命令与判定结果

```bash
cd /Users/jacky/.workbuddy/skills/gzh-design

# A1 源头关
python3 scripts/component_lint.py .
# → 12 个库；9 干净；ERROR×0；WARN×3（moyu-green / olive-journal / zhici-qinglv 四周虚线框）；退出码 0

# A2 产物关：部分漏 span leaf 是否阻断
printf '%s' '<section><p><span leaf="">已包裹</span> 未包裹中文段落</p></section>' \
  | python3 scripts/validate_gzh_html.py --stdin
# → span leaf 1 处；WARNING×1（1 处中文文本未被包裹）；退出码 0

# A3 预览外壳误入校验
python3 scripts/validate_gzh_html.py assets/preview-template.html
# → ERROR×8（style/script/div×8/class×5/id×3/position×2/@media/无 span leaf）；退出码 1
```

## 附录 B：可直接复用的规范片段

**B1 平台红线（正式产物）** —— 禁 `<style>/<script>/<div>`、`class`/`id`、`position:fixed/absolute/sticky`、`float`、`@media`/`@keyframes`、`display:grid`、CSS 变量、外部字体；必须全内联 + 所有文字节点 `<span leaf="">`；可用 `display:flex`（有限）、`linear-gradient`、`border-radius`、`box-shadow`、`<section>/<p>/<span>/<strong>/<img>/<h3>`。

**B2 主题元信息注释（生成区块库开头，14 行）** —— `THEME-NAME` / `THEME-ID` / `THEME-DESCRIPTION` / `THEME-COLOR` / `THEME-BACKGROUND-COLOR` / `THEME-TEXT-COLOR` / `THEME-ACCENT-COLOR` / `THEME-DECORATION-COLOR` / `THEME-FONT-PREFERENCE` / `THEME-DESIGN-TECHNIQUE-TAGS` / `THEME-STYLE-FEATURE-TAGS` / `THEME-SCENE-TAGS` / `THEME-RADIUS-PREFERENCE` / `THEME-SHADOW-PREFERENCE`（`theme-generator.md`:175-189）。字体值只能取该文 :145-159 的允许列表。

**B3 配色角色分工**（`README.md`:213-223）—— 主色（锚点/编号）、浅底浅边框（卡片/引用/标签底）、点睛高亮色（与主色冷暖对比）、中性灰阶（承担约 90% 正文文字）、下划线标记色（主色的浅版）。克制三原则：主色只在锚点（全文 ≤5 处）、大面积白底 + 灰阶、一段内高亮 ≤2 种。

**B4 语义覆盖清单**（`theme-generator.md`:321-335）—— hero / navigation / title hierarchy / paragraph / quote+notice / list / media / code / data / compare / process / faq+resource+author+cta+ending。覆盖完整 ≠ 权重相同；按主题结构模型分配重点。
