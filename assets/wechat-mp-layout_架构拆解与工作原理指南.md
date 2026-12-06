# wechat-mp-layout v1.0.0 架构拆解与工作原理指南

> **拆解对象**：`wechat-mp-layout` v1.0.0（`display_name`：公众号十风格内联排版）
> **Skill 路径**：`/Users/jacky/.workbuddy/skills/wechat-mp-layout/`
> **核实日期**：2026-12-06
> **核实方式**：静态全量读包内 2 个文件；跑只读脚本 `experiments/spec_check.py` 与 `experiments/mp_layout_probe.py`（audit / check / smoke 三组）；WebSearch 核实微信公众平台编辑器插件开发规范。**未执行排版生成、未生成任何 HTML、未粘贴公众号后台**——用户本次要求是拆解，不是出稿。
> **标注约定**：【事实】实测或官方原文 ｜【推测】未获一手证据 ｜【建议】改造意见 ｜【待确认】需用户或真机验证
> **分类**：C 提示词规则包 / 知识包型（第 2 例，C 类的扁平极端）

---

## 0. 结论先行

1. 【事实】**2 文件 / 7,130 B / 57 行 / 0 二进制 / 0 脚本 / 0 约定目录**。`SKILL.md` 一个文件承载全部（角色 + 流程 + 规范 + 风格库 + 开场白），`_skillhub_meta.json` 是宿主元数据、不参与执行。归 **C 类**：真源是自然语言提示词，正确性无人/无物保证，二次开发只改 `SKILL.md` 文字。
2. 【事实】**12 处「必须 / 绝对不要 / 不要 / 强制 / 只能」措辞，0 条被脚本阻断**。包内 0 个 `.py/.sh/.js`，连「退出码」概念都不存在。G3 型最小改造实作：把 5 条硬性规范翻成只读校验器后，合规样例 `exit 0`、违规样例 `exit 2 / 10 FAIL + 1 WARN`（真实进程退出码已复核）。
3. 【事实】**「十种风格」是 10 行自然语言，不是模板**。包内 0 个可执行 HTML 示例（`<tag style="...">` 命中 0），仅第 35 行 1 处 `style="xxx"` 占位符。菜单名 → 预设名仅 **4/10 精确匹配、6/10 需 LLM 模糊推断**；**3/10 风格预设完全没有 Hex**（纽约时报 / 莫兰迪 / 新中式），与第 41 行「必须给出精确的 Hex 色值」自相矛盾。
4. 【事实】规范符合度 **L1 全符合（C1–C9）**、6 个宿主扩展字段（比此前 3 例多一个 `agent_created`）。第 4 次印证「尺子只判格式、不判质量」：**格式满分 + 工程确定性为零**可以同时成立。
5. 【事实】与微信官方编辑器插件规范存在实质冲突：`SKILL.md` 第 47/51/53/55 行多处建议自定义 `font-family`，官方明确「不建议设置任何字体族」。第 55 行 `transform: rotate(-1deg)` 在第三方规范标注「不稳定 / 会被过滤」。【推测】【待确认】
6. 【建议】同一「公众号多风格排版」需求，本项目已拆到 **三种范式**：本例 C（0 模板 0 脚本）→ `wechat-article-beautify` A（7 套 HTML 模板 / 22 组件块）→ `gzh-design` B（主题库数据层 + 六层流程 + 双关卡校验）。要复用选 A/B，要研究提示词下限看本例。

---

## 1. 核实范围与方法

### 1.1 已读文件（全量，共 2 个）

| 文件 | bytes | 行 | 读法 |
| --- | --- | --- | --- |
| `SKILL.md` | 5,724 | 57（Python `splitlines`；末行无换行，`wc -l` 得 56） | 全文逐行读，含 frontmatter 8 字段 + body 5 节 |
| `_skillhub_meta.json` | 1,406 | 10 | 全文读 |

`file` 把 `SKILL.md` 识别为 `HTML document text`，原因是正文含 `style="xxx"` / `<style>` 等字面量；实际是 UTF-8 Markdown 纯文本，**包内 0 二进制**。

### 1.2 实际运行的验证

| # | 命令 / 动作 | 结果 |
| --- | --- | --- |
| 1 | `ls / wc -c / wc -l / file` 包内目录 | 2 文件 7,130 B，类型与字节数见 §2 |
| 2 | Grep 副作用关键字（import / open(w) / remove / shutil / subprocess / http / environ / exit / 凭据 / 费用） | **0 命中** |
| 3 | `experiments/spec_check.py <dir>`（表格 + `--json`） | L1 C1–C9 全符合，见 §3.4 |
| 4 | `experiments/mp_layout_probe.py audit` | 名称匹配 / Hex 覆盖 / 数值对账 / 字段清单，见 §6 |
| 5 | `experiments/mp_layout_probe.py smoke` | 合规样例 0 FAIL、违规样例 10 FAIL + 1 WARN |
| 6 | `mp_layout_probe.py check` 从 stdin 喂两组样例 | 真实退出码 **EXIT=0** / **EXIT=2** |
| 7 | WebSearch「微信公众号 编辑器 内联样式 CSS 过滤」 | 命中微信开放文档 `plugin_spec.html` 与 3 份第三方规范，见 §6 D6–D8 |

实验产物（均在 `experiments/`，不进 `output/`）：`mp_layout_probe.py`、`mp_layout_probe_results.json`。

### 1.3 未核实项（如实列明）

- **未执行排版生成**：未让 Agent 真的产出 10 套 HTML，故「生成结果是否遵守 5 条规范」无一手输出样本；本报告的违规样例是**人为构造的对照组**，不是该 skill 的实际输出。
- **未真机粘贴公众号后台**：`transform` / `text-shadow` / `border-radius` 是否被过滤、「直接贴 HTML 源码是否生效」均需浏览器渲染后全选复制验证。
- **官方 `skills-ref validate`** 未安装、未运行；本卡结果与它是否一致未验证。
- **YAML 语法完整性**未用解析器验证（`spec_check.py` 仅正则近似解析）；**body token 数**未用 tokenizer 计算。
- 品牌色值（`#E3120B` 经济学人红、`#0051BA` 宜家蓝等）仅转述 `SKILL.md`，未核实是否为品牌官方色。
- `agent_created: true` 与 `source: marketplace` 并存的确切含义未核实。

---

## 2. 全量盘点

### 2.1 包内文件树

```
~/.workbuddy/skills/wechat-mp-layout/
├── SKILL.md              5,724 B   57 行   UTF-8 Markdown（唯一可执行真源）
└── _skillhub_meta.json   1,406 B   10 行   JSON（宿主元数据）
```

- **合计 2 文件 / 7,130 B / 66 行（`wc -l`）**；0 二进制、0 图片、0 压缩包。
- **约定目录 `scripts/` `references/` `assets/`：全部不存在**（规范明确为 recommendations，不判违规，见 §3.4）。
- **包外依赖：无**。无 manifest、无外链、无远端资源、无 Python / Node 依赖。
- `SKILL.md` frontmatter 8 个顶层字段：规范字段 2 个（`name` / `description`），宿主扩展字段 6 个（`display_name` / `display_name_en` / `description_zh` / `description_en` / `agent_created` / `version`）。

### 2.2 素材三分类判定

用户本次只要求「拆解」，**未要求把模板 / 图片 / 资源放到产出目录**，故按第 6 例（`knowledge-card-generator`）先例：**不建素材目录**。理由：

| 类 | 判定 |
| --- | --- |
| `original/` 原件副本 | 2 个文件均为纯文本、无第三方品牌署名、无 LICENSE 冲突；做副本无对照价值，跳过 |
| `templates/` 衍生重建 | 包内 0 模板、0 结构文件，无可重建对象 |
| `images/` 远端重建 | 0 外链、0 图片 |

**结论：本次为纯拆解请求，交付物只有本报告。** 无素材目录，无再分发副本。

---

## 3. 架构拆解 + 规范符合度

### 3.1 分层（单层 + 宿主元数据旁路）

```
┌─────────────────────────────────────────────────┐
│ 宿主元数据层（不参与执行）                        │
│   _skillhub_meta.json：name / installedAt /      │
│   source=marketplace / version / pay_mode=0 /    │
│   skillId / description_zh,en / iconSource       │
└──────────────────┬──────────────────────────────┘
                   │ 仅安装 / 展示用
┌──────────────────▼──────────────────────────────┐
│ 唯一层：SKILL.md（57 行，全部内容）              │
│  ① 角色设定（第 11–12 行）                       │
│  ② 工作流程（第 14–32 行）菜单 → 选择 → 输出    │
│  ③ 核心代码规范「必须严格遵守」（第 34–43 行）   │
│  ④ 风格库预设（第 45–55 行）10 行自然语言        │
│  ⑤ 强制开场白（第 57 行）                        │
└─────────────────────────────────────────────────┘
        ↓ Execution 阶段无任何外部资源可加载
        ↓ 无任何输出校验器
   LLM 现场生成 HTML → 单个 ```html 代码块
```

**没有第二层**：无 `references/`、无 `assets/`、无 `scripts/`、无数据文件、无验收器。这是本项目 7 例里**结构最扁**的一例。

### 3.2 单一真源判定

| 判据 | 结论 |
| --- | --- |
| 真源在哪 | `SKILL.md` 单文件，且是**自然语言真源**，不是可执行真源 |
| 是否有第二份真源 | **没有**。与 `knowledge-card-generator`（`template.html` CSS + `SKILL.md` 文字双真源、16 条漂移）不同，本例不存在「两份文件互相打架」 |
| 谁保证正确性 | **无人 / 无物**。10 套风格与 5 条规范全靠 LLM 自觉遵守 |
| 代价 | 输出**不可复现、不可对账**；同一提示词两次生成结果可能不同 |

> 【事实】**单真源 ≠ 内部自洽**。本例只有一份文件，仍实测出 12 条内部不一致（§6）：菜单名 vs 预设名、全局数值 vs 风格形容词、强制 Hex vs 3 套无 Hex。漂移不只发生在「文件之间」，也发生在「同一文件的两节之间」。

### 3.3 加载链路（Agent Skills 渐进披露三阶段）

| 阶段 | 本例实际发生什么 | 信息增量 |
| --- | --- | --- |
| **Discovery** | 宿主读 frontmatter：`name` + `description`（256 字符）+ 11 个触发词 | 只注入元信息 |
| **Activation** | 命中「开始排版 / 排版 / 公众号排版」等触发词 → **整份 57 行 `SKILL.md` 一次性进上下文** | 全部信息一次给完 |
| **Execution** | **无文件可读**（0 references / assets / scripts），LLM 凭上下文现场生成 HTML | **零增量** |

【事实】这是**「一次性全量披露」的极端形态**：Discovery 与 Activation 之间没有中间层，Execution 阶段也没有可按需加载的资源。对照 `dev-expert-pro`（C 类另一极）：三层披露 `SKILL.md` → `routing.md` + 5 份门禁 → 109 份 reference。**C 类内部因此形成两端对照**：

| | dev-expert-pro（知识包极端） | wechat-mp-layout（扁平极端） |
| --- | --- | --- |
| 文件数 | 155 | 2 |
| 渐进披露 | 三层 | 单层 |
| 外部资源 | 109 份 reference | 0 |
| 脚本兜底 | 有脚本但检查不回传 Agent | 0 脚本 |
| 共同点 | **零脚本阻断、加载零副作用、规则全是提示词自我约束** | 同左 |

### 3.4 规范符合度检查卡结果（`docs/spec-compliance.md`，尺子 `/specification`）

> 脚本 `experiments/spec_check.py` 的编号与检查卡文档不完全一致，映射：脚本 `C10` = 文档 `X1`；脚本 `R2` = 文档 `R3` 的路径检查；脚本 `R3` = 文档 `X2`。下表按检查卡的 L1 / L2 / L3 三段呈现。

**L1 规范强制（9 项，全符合）**

| 编号 | 检查项 | 结果 | 证据 |
| --- | --- | --- | --- |
| C1 | 目录至少含 `SKILL.md` | 符合 | 57 行，5,724 B |
| C2 | YAML frontmatter + Markdown body | 符合 | frontmatter 闭合于第 10 行；body 1,687 字符 |
| C3 | `name` 必填 | 符合 | `wechat-mp-layout` |
| C4 | `name` 1–64 字符 | 符合 | 16 字符 |
| C5 | `name` 字符集 | 符合 | 正则匹配 True；无首尾/连续连字符 |
| C6 | `name` 与父目录一致 | 符合 | 宿主目录名即 `wechat-mp-layout`（无需 `--skill-name` 修正） |
| C7 | `description` 必填非空 | 符合 | 256 字符 |
| C8 | `description` 1–1024 字符 | 符合 | 256 字符 |
| C9 | 可选字段约束 | 符合 | 未使用 `license` / `compatibility` / `metadata` / `allowed-tools` |

**L2 规范推荐（5 项，不判违规）**

| 编号 | 检查项 | 结果 | 证据 |
| --- | --- | --- | --- |
| R1 | `SKILL.md` < 500 行 / body < 5000 tokens | 符合 / 部分待核实 | 57 行远低于 500；**token 数未用 tokenizer 计算，标待核实** |
| R2 | `description` 同时说明 what + when、含触发词 | 符合 | 人工语义判定：含「生成内联样式 HTML」+「触发词：公众号排版、微信排版…」共 11 个；`description_en` 亦含 `Trigger phrases` |
| R3 | 文件引用为 root 相对路径、引用链一层 | **不适用** | body 无任何文件引用；脚本另判「未发现绝对路径或 URL 引用」= 符合 |
| R4 | `scripts/` 自包含、有错误信息、处理边界 | **不适用** | 0 个 scripts |
| R5 | `references/` 单文件聚焦 | **不适用** | 0 个 references |

**L3 记录项**

| 编号 | 检查项 | 结果 | 证据 |
| --- | --- | --- | --- |
| X1 | 规范外 frontmatter 字段 | **记录 / 待核实** | 6 个：`display_name` `display_name_en` `description_zh` `description_en` `agent_created` `version`。此前 3 例（hand-drawn / swine / kcg）均为 **5 个同名**字段，本例**多出 `agent_created`** → 对「同一打包器注入」【推测】的细化：该字段似为 AI 自建 skill 特有 |
| X2 | `scripts/` `references/` `assets/` 存在情况 | 记录 | **三者全无**；规范明确是 recommendations，不违规 |
| X3 | 与官方 `skills-ref validate` 对照 | 待核实 | 本机未安装、未运行 |

**【解读】L1 全符合 ≠ 可用性质有保障**：按 client-implementation 的宽松校验，本例即使某项 L1 不符合也仍可能加载；反过来，**L1 满分而 0 条质量条款被脚本阻断**（§5）。这是第 4 次印证检查卡 §1.3 规则 5 与 WORKFLOW §5 的结论：**规范符合度不能替代 P2/P3 的三列对照与脚本阻断实测**。

### 3.5 构造范式判定：C（含 A / C 边界论证）

| 判据 | 本例 | 结论 |
| --- | --- | --- |
| 真源 | 自然语言提示词（单文件） | C |
| 谁保证正确性 | 无脚本、无对账、无模板 | C |
| 二次开发改哪层 | 只改 `SKILL.md` 文字 | C |
| 加载副作用 | 零 | C / A 共有 |

**为什么不归 A 模板配置型**：A 的判据是「真源是**硬编码模板与配色**、骨架固定、差异在皮肤」，两个既有成员都有**实体模板文件**（wechat：7 套 HTML 模板 / 22 个自包含组件块；kcg：`assets/template.html` 189 行 CSS）。本例实测 `executable_html_examples = 0`、0 份模板文件，风格库只是 10 行形容词 + 12 个 Hex；「基本结构示例」只有 5 个中文占位名，没有一行 HTML 骨架。**没有可执行骨架，就不构成 A。**

> 【事实】边界可操作化：**若把 10 套风格落成 10 份 HTML 模板文件（`assets/`），`SKILL.md` 只做路由，本例即变成 A 类**（`wechat-article-beautify` 形态）；再加只读校验器 → B / D 形态。见 §9.4 范式跃迁路径。

---

## 4. 工作原理 / 如何使用 SOP

### 4.1 一次调用的完整链路

1. **Discovery**：宿主注入 frontmatter（256 字符 description + 11 个触发词）。
2. **Activation**：用户说「开始排版 / 排版 / 公众号排版」→ 整份 57 行 `SKILL.md` 入上下文。
3. **开场白**：第 57 行要求立即回复「排版助手已就位！请说"开始排版"来唤醒我。」（**加载即触发**，与第 2 步的触发词形成两层唤醒，见 §6 D9）。
4. **菜单**：展示 10 项风格，询问「请回复数字或名称」。
5. **选择映射**：用户回复数字 → 直接定位；回复名称 → **6/10 需 LLM 模糊推断**（§6 D3）。
6. **Execution**：**无任何文件可读、无脚本可跑**；LLM 现场生成 HTML，同时需自觉满足：5 条硬性规范 + 5 个基本结构 + 精确 Hex + 全局排版数值。
7. **交付**：单个 ```html 代码块，用户复制到公众号后台。**「渲染后再复制」还是「直接贴源码」未说明**【待确认，见 §6 D8】。

### 4.2 复现本报告的实测命令

```bash
# 规范符合度（表格 / JSON）
python3 /Users/jacky/workdisk-workbuddy/research-skill/experiments/spec_check.py \
  ~/.workbuddy/skills/wechat-mp-layout
python3 /Users/jacky/workdisk-workbuddy/research-skill/experiments/spec_check.py \
  ~/.workbuddy/skills/wechat-mp-layout --json

# 静态审计（名称匹配 / Hex 覆盖 / 数值对账 / 副作用）
python3 /Users/jacky/workdisk-workbuddy/research-skill/experiments/mp_layout_probe.py audit

# 冒烟：合规 / 违规两组样例 + 结果 JSON
python3 /Users/jacky/workdisk-workbuddy/research-skill/experiments/mp_layout_probe.py smoke

# 对任意 HTML 跑校验器（违规 exit 2）
python3 /Users/jacky/workdisk-workbuddy/research-skill/experiments/mp_layout_probe.py check --file <path>
```

---

## 5. 三列对照（声称 / 实测 / 谁检查、失败是否阻断）

> 工作流 P2 固定部件。本例**所有行「谁检查」都是「无」**，故第 4 列补「可否脚本化」，用 §9.3 的 G3 实作答复。

| # | 声称的能力（`SKILL.md` 行号） | 实测的能力 | 哪个脚本检查、失败是否阻断（退出码几） | 可否脚本化 |
| --- | --- | --- | --- | --- |
| 1 | 第 15 行「不要立刻输出代码」，先展示菜单并询问 | 提示词层约束，无状态机 | **无脚本，不阻断**（包内 0 检查器） | 否（对话行为） |
| 2 | 第 27 行「直接输出该风格的 HTML 代码」 | LLM 现场生成，结果不可复现 | 无脚本，不阻断 | 否（生成行为） |
| 3 | 第 28–32 行「代码必须包含」5 个基本结构 | **0 个可执行 HTML 示例**，结构名只是 5 个中文占位 | 无脚本，不阻断 | 是（计数标签） |
| 4 | 第 35 行「纯内联样式：绝对不要 `<style>` / class / JS」 | 纯文字规定 | 无脚本，不阻断 | **是**（G3 F1/F2/F3） |
| 5 | 第 36 行「标签限制，尽量用 section 代替 div」 | 「尽量」是软约束 | 无脚本，不阻断 | 部分（div 只能 WARN） |
| 6 | 第 38 行「行高统一 1.75」 | 预设节出现 0 次 | 无脚本，不阻断 | **是**（G3 F10） |
| 7 | 第 39 行「正文 15/16px、字间距 0.5px」 | 预设节出现 0 次 | 无脚本，不阻断 | **是**（G3 F10） |
| 8 | 第 40 行「段落间距 24px」 | 预设节出现 0 次 | 无脚本，不阻断 | **是**（G3 F10） |
| 9 | 第 41 行「必须给出精确 Hex 色值」 | **3/10 风格预设 0 Hex** | 无脚本，不阻断 | **是**（G3 F7/F8） |
| 10 | 第 42 行「禁止外链、不要 `<a>` / 外部图片」 | 纯文字规定 | 无脚本，不阻断 | **是**（G3 F5） |
| 11 | 第 43 行「所有 HTML 放在**一个** ```html 代码块」 | 纯文字规定 | 无脚本，不阻断 | **是**（G3 F6） |
| 12 | 第 45–55 行「风格库预设（供生成代码时调用）」 | 10 行自然语言，非数据层、非模板 | 无脚本，不阻断 | 否（是数据本身） |
| 13 | 第 57 行「现在，请回复：排版助手已就位！…」 | 加载即触发的固定话术 | 无脚本，不阻断 | 否（对话行为） |
| 14 | description「可直接粘贴进公众号后台」 | 未说明「渲染后复制」流程 | 无脚本，不阻断 | 否（平台行为） |

**汇总**：【事实】14 条声称中，**0 条有脚本兜底**；12 处强制措辞全部是提示词自我约束。其中 **10 条可用只读校验器脚本化**（§9.3 已实作并跑通），剩下 4 条属对话 / 生成 / 平台行为，只能靠流程约束或真机验证。这精确复现了 WORKFLOW §2 P3 的边界结论：**能被脚本阻断的只有本地可判定的结构条件**。

---

## 6. 实测差异 / 漂移清单（按影响排序）

证据来源：`mp_layout_probe.py audit` 输出（`experiments/mp_layout_probe_results.json`）、`spec_check.py` 输出、WebSearch 结果。

| # | 差异 | 证据 | 影响 |
| --- | --- | --- | --- |
| **D1** | 12 处强制措辞 **0 阻断** | `script_count=0`；`mandatory_wording_hits=12`；冒烟结论「原包 0 检查器」 | 最高。所有「必须严格遵守」无验收 |
| **D2** | 「十种风格」无模板：`executable_html_examples=0`，仅 1 处 `style="xxx"` 占位符 | audit 输出 | 输出不可复现 / 不可对账；这是与 A 类的分界 |
| **D3** | 菜单名 → 预设名 **4 exact / 6 fuzzy / 0 none** | `name_match_counts`；fuzzy 项：瑞士国际主义、莫兰迪风、宜家目录风、新中式风、赛博朋克风、手帐便签风 | 第 15 行「请回复数字或名称」按名称回复时 6/10 需 LLM 猜 |
| **D4** | **3/10 预设完全无 Hex**：纽约时报、莫兰迪、新中式 | `presets_without_hex`；`hex_total=12`，7 套有值 | 与第 41 行「必须给出精确 Hex」直接冲突；这 3 套的色值由 LLM 自编，无法对账 |
| **D5** | 全局数值 `1.75 / 0.5px / 24px / 15px / 16px` 在「风格库预设」节出现次数**全为 0** | `core_nums_in_preset_section` | 轻版「双真源」：第 34–43 行硬数值 vs 第 45–55 行形容词（「极大」「大」「偏灰白」「活泼」），无对账 |
| **D6** | 【事实】多处建议自定义 `font-family`（第 47 行 Georgia/Times New Roman + 宋体；第 51 行无衬线黑体；第 53 行标题宋体；第 55 行字体圆润），与微信官方冲突 | 微信开放文档《微信公众平台编辑器插件开发规范》「字体使用规范」：**「不建议设置任何字体族(font-family)。公众号已设定一套经过充分优化的默认字体栈…任何自定义字体设置都可能破坏此一致性」**，https://developers.weixin.qq.com/doc/subscription/guide/product/plugin_spec.html （2026-12-06 核实） | 高。「完全适配微信公众号后台」（第 12 行）不成立 |
| **D7** | 【推测】第 55 行 `transform: rotate(-1deg)`、第 54 行 `text-shadow` 兼容性存疑 | 第三方规范：https://github.com/sakuraoxo-clio/wechat-publisher/blob/main/references/wechat-html-spec.md 列 `transform` 为「不稳定」、`position` 失效；https://typezen.online/blog/wechat-paste-style-loss-fix 称 `position / transform / 动画` 会被过滤。`border-radius`（第 52 行）在第三方列为支持但「部分安卓客户端渲染会丢失」 | 中。需真机验证，标【待确认】 |
| **D8** | 【推测】「直接粘贴进公众号后台」缺一步渲染流程 | 第三方：https://developer.baidu.com/article/detail.html?id=10177412 称「粘贴方式必须是在浏览器里渲染后全选复制，直接贴 HTML 源码到后台是不生效的」 | 中。本 skill 第 43 行只说「一键复制」，未说明渲染后复制【待确认】 |
| **D9** | 第 57 行加载即强制回复「排版助手已就位！…」，与第 15 行「用户输入开始排版才展示菜单」形成两层唤醒，且未说明二者关系 | 全文第 15 / 57 行 | 中。行为层影响（不是文件副作用，但会改变 Agent 首轮回复） |
| **D10** | 用户已明确指定风格时（如「用苹果风排版」），第 15 行「输入开始排版或类似指令时不要立刻输出代码」仍会强制回菜单 | 第 15 行流程推演 | 中。无法跳过菜单直达，可用性缺陷 |
| **D11** | 第 36 行「**尽量**用 `<section>` 代替 `<div>`」与同节标题「必须严格遵守」语气不一致；官方规范中 div 并非禁用 | 第 34 / 36 行 + 官方 plugin_spec 的 span[leaf] 说明 | 低。软约束混在硬规则里；G3 校验器只能把 div 做成 WARN |
| **D12** | 第 42 行「图片用占位文字或色块代替」，但第 28–32 行 5 个基本结构里**没有图片组件** | 第 28–32 / 42 行 | 低。规则无作用对象 |
| **D13** | 名称轻微不一致：description「宜家目录 / 手帐便签」vs 菜单「宜家目录风 / 手帐便签风」；`_skillhub_meta.json` 的 `name` 是中文 display_name，与 `SKILL.md` 规范 `name` 不同 | frontmatter / meta.json | 低。跨平台移植时字段语义易混淆 |
| **D14** | 【待确认】`agent_created: true` 与 `_skillhub_meta.json` `source: marketplace` 并存 | 两文件 frontmatter | 低。含义未核实，见 §8 |

---

## 7. 素材盘点与交付结构

- **本次未建素材目录**（理由见 §2.2）。交付物只有本报告。
- **实验产物**（按 WORKFLOW §4 留在 `experiments/`，不进 `output/`）：

| 文件 | 用途 |
| --- | --- |
| `experiments/mp_layout_probe.py` | 只读探针：`audit` / `check` / `smoke` 三子命令 |
| `experiments/mp_layout_probe_results.json` | audit 全量结果 + 两组冒烟样例（可复现） |
| `experiments/spec_check.py` | 项目既有规范符合度预检脚本（本次未改动） |

- **未改动被研究的 skill 包**：探针只用 `read_text` 读 `SKILL.md`，所有写入都落在 `experiments/`。

复核命令：

```bash
ls -la /Users/jacky/.workbuddy/skills/wechat-mp-layout/          # 应仍为 2 文件
python3 /Users/jacky/workdisk-workbuddy/research-skill/experiments/mp_layout_probe.py smoke | head -20
```

---

## 8. 合规与风险审查

### 8.1 P0 静态扫描（Grep + 脚本）

| 检查项 | 结果 |
| --- | --- |
| 网络 / import / requests / urllib / `http(s)://` | **0 命中** |
| 写入 `open(..., 'w')` / `os.remove` / `os.unlink` / `shutil.move` | 0 |
| 子进程 `subprocess` / 退出码 / `sys.exit` | 0 |
| 环境变量 / 凭据 / token / api_key | 0 |
| 费用 / 上传 / 删除 / 批量动作 | 0 |

【事实】**加载零副作用**：无文件写入、无删除、无网络、无凭据、无费用。唯一「影响」是第 57 行的固定开场白，属**对话行为层**，不是文件/系统副作用。

### 8.2 风险清单

| 风险 | 等级 | 说明 |
| --- | --- | --- |
| 第 57 行强制开场白 | 低 | 加载后 Agent 首轮被要求回固定话术；与用户当前任务无关时会显得突兀。换宿主时应删除或改写 |
| **无 LICENSE** | 低 | 包内无 LICENSE 文件；无第三方素材、无品牌落款（对照 `kcg` 模板硬编码「王广辉的AI领导力工坊」），再分发风险低，但商业复用前仍应确认许可 |
| 品牌名 / 品牌色值 | 低 | 「纽约时报 / 经济学人 / 金融时报 / 宜家 / 苹果」作风格流派名；`#E3120B` `#0051BA` `#FFDA1A` 等作为「精确 Hex」转述，未核实是否官方色。属风格引用，非素材再分发 |
| 平台适配声称过强 | **中** | 第 12 行「完全适配微信公众号后台」与 §6 D6/D7/D8 冲突；实际输出无任何校验 |
| `agent_created` + `source: marketplace` | 待确认 | 两个字段并存，含义未核实；不影响只读研究 |
| 提示词注入面 | 低 | 全包无外部输入拼接指令、无「忽略上文」类语句；风格库是作者自写文本 |

**结论**：可安全只读研究；**不建议**把它当作「生成即可用」的生产工具直接对外交付，除非先补输出校验（§9.3）。

---

## 9. 二次创作 / 迁移 SOP

### 9.1 迁移矩阵

| 想改什么 | 改哪一层 | 具体动作 | 成本 |
| --- | --- | --- | --- |
| **换 / 加风格**（第 11 套） | `SKILL.md` 两处 | 同步改第 16–25 行菜单 **和** 第 45–55 行预设；两边名称必须**完全一致**（消除 D3）；每套至少给 1 个精确 Hex（消除 D4） | 最低 |
| **改配色 / 版式数值** | `SKILL.md` 两处 | 第 38–41 行全局数值 + 第 45–55 行预设形容词；两者需对账（消除 D5） | 低 |
| **换平台**（公众号 → 小红书 / 邮件 / 网页） | **整节重写** | 第 34–43 行「核心代码规范」全部是微信特有约束（纯内联、标签白名单、禁止外链）；风格库可留，但 `font-family` 建议要按官方规范改。第 12 / 43 行的「适配公众号」「一键复制」也要改 | 中 |
| **换宿主**（WorkBuddy → Claude / Cursor） | frontmatter + 开场白 | 保留规范 6 字段中的 `name` / `description`；把 6 个宿主扩展字段移入 `metadata` 或删除；`_skillhub_meta.json` 不迁移；**删除或改写第 57 行强制开场白**（不同宿主加载时机不同） | 低 |
| **提升确定性（C → A → B/D）** | 新增文件层 | 见 §9.4 | 中高 |

### 9.2 最小改造（书面）

1. 菜单名与预设名统一为同一组字符串（10 个），消除 6/10 模糊映射。
2. 给 3 套无 Hex 的风格补精确色值，或把第 41 行改成「有 Hex 时优先使用」。
3. 把第 38–41 行全局数值写进风格库预设（或显式声明「预设覆盖全局」），消除 D5。
4. 按微信官方规范删除自定义 `font-family` 建议，标注 `transform` / `text-shadow` 为「可选、需真机验证」。
5. 第 15 行加一句「若用户已明确指定风格，直接输出代码，跳过菜单」，修 D10。

### 9.3 G3 型最小改造实作（已跑，把【建议】变【实测】）

WORKFLOW §5 把 G3 列为「下一步推荐」，本次在 C 类上先做（成本最低）：**`experiments/mp_layout_probe.py` 的 `check` 子命令**把第 34–43 行 5 条硬性规范翻成只读校验器（标准库、正则、无依赖、不改动原包）。

| 检查器规则 | 对应 `SKILL.md` | 违规样例命中 |
| --- | --- | --- |
| F1 / F2 / F3 | 第 35 行禁 `<style>` / class / JS | ✅ ×3 |
| F4 | 第 36 行标签白名单（div 降为 W1） | W1 ×1 |
| F5 | 第 42 行禁止外链 | ✅ |
| F6 | 第 43 行单个 ```html 代码块 | ✅ |
| F7 / F8 / F9 | 第 41 行精确 Hex | ✅ |
| F10 ×4 | 第 38–40 行 1.75 / 0.5px / 24px / 15-16px | ✅ ×4 |

**实测结果（真实进程退出码，非模拟）**：

| 样例 | failures | warnings | `EXIT` |
| --- | --- | --- | --- |
| 合规（5 结构 + Hex + 全局数值 + 单代码块） | 0 | 0 | **0** |
| 违规（`<style>` / class / `<script>` / 外链 / 命名色 / 双代码块 / div / 缺数值） | **10** | 1 | **2** |

【事实】**原包 0 个脚本 → 违规样例在真实链路不会被阻断（无退出码概念）；补一个只读校验器后，10 条违规立刻落到 `exit 2`。** 这是本项目首次在 **C 类**上完成 G3 实作（第 6 例 `kcg` 是 A 类的改配色实作），证明「提示词规则包」的硬规则同样可以确定性下沉。

**局限**（必须写明）：演示级正则，非生产 CSS 解析器；`font-family` / `transform` 等**平台渲染行为**仍无法本地判定，只能靠 D6/D7 的规范核实与真机验证。

### 9.4 范式跃迁路径（同一需求三种实现）

```
C  wechat-mp-layout（本例）      0 模板 / 0 脚本 / 10 行自然语言
   │  落成 10 份 HTML 模板文件（assets/），SKILL.md 只做路由
   ▼
A  wechat-article-beautify       7 套模板 / 22 组件块 / 0 脚本
   │  模板抽成主题库数据层 + 流程分层 + 双关卡校验
   ▼
B  gzh-design                    六层架构 / 主题库唯一写入口 / 校验脚本（多 WARNING）
   │  校验改为 exit 阻断 + manifest 哈希对账
   ▼
D  hand-drawn                    13 条规则真阻断（exit 2）
```

【建议】想「输出稳定可复现」→ 至少跃迁到 A；想「质量有闸门」→ 必须有 D 型验收器。停留在 C 时，任何「必须」都是建议。

---

## 10. 负面清单

1. **不要**把「风格库预设」当数据层用：它是自然语言形容词，不是结构化数据，无法程序化对账。
2. **不要**只改菜单不改预设（或反之）——D3 已实测 6/10 名称不精确匹配。
3. **不要**假设「完全适配微信公众号后台」已验证：D6 有官方反证，D7/D8 待真机确认。
4. **不要**在用户已明确指定风格时仍强制回菜单（D10）。
5. **不要**把第 57 行强制开场白照搬到别的宿主（加载时机不同）。
6. **不要**把这个 skill 当模板库复用：包内**一行现成 HTML 都没有**（`executable_html_examples=0`）。
7. **不要**把「规范符合度 L1 全满分」当成「质量有保障」的证据（§3.4）。
8. **不要**照抄品牌色值当官方色：`#E3120B` / `#0051BA` 等未核实。
9. **不要**未经授权做素材副本 / 对外再分发：包内无 LICENSE。

---

## 11. Agent 使用 checklist

- [ ] 明确本次是**拆解**还是**排版生成**；本例未执行生成。
- [ ] 先跑 §4.2 四条只读命令留证据，不改原包。
- [ ] 引用风格时优先用**数字**而非名称（6/10 名称需模糊推断）。
- [ ] 生成后人工核 5 条：无 `<style>`/class/JS、无外链、单个 ```html 块、颜色全 Hex、全局数值齐全。或跑 `mp_layout_probe.py check --file`。
- [ ] 粘贴公众号前按官方规范检查 `font-family`，并把 `transform` / `text-shadow` 视为需真机验证。
- [ ] 二次开发改风格时，菜单与预设**两处同步**、名称一致、每套至少 1 个 Hex。
- [ ] 换宿主时清掉 6 个扩展字段与第 57 行开场白。
- [ ] 对外交付前确认许可（包内无 LICENSE）。

---

## 12. 事实 / 推测 / 建议 / 待确认 汇总

| 类别 | 条目 |
| --- | --- |
| **事实** | 2 文件 7,130 B / 0 二进制 / 0 脚本 / 0 约定目录；L1 C1–C9 全符合；6 个扩展字段（含 `agent_created`）；12 处强制措辞 0 阻断；`executable_html_examples=0`；名称 4 exact / 6 fuzzy；3/10 预设无 Hex；全局数值在预设节 0 次；合规样例 EXIT=0、违规样例 EXIT=2（10 FAIL）；微信官方规范明确「不建议设置任何字体族」 |
| **推测** | 6 个扩展字段由同一打包器注入（`agent_created` 为 AI 自建特有）；`transform` / `text-shadow` 在微信端不稳定；「直接贴 HTML 源码不生效」；`agent_created` 与 `source: marketplace` 并存的含义 |
| **建议** | 归 C 类（扁平极端）；菜单/预设名称统一；补 3 套 Hex；补输出校验器（已实作）；自定义 `font-family` 按官方规范删除；同需求三范式按 §9.4 跃迁 |
| **待确认** | 真实排版输出是否合规（未生成）；真机粘贴验证 D7/D8；官方 `skills-ref validate` 对照；YAML 完整性 / token 数；品牌色值官方性；`agent_created` 字段语义 |

---

## 附录 A：文件绝对路径索引

| 用途 | 路径 |
| --- | --- |
| 被研究 skill | `/Users/jacky/.workbuddy/skills/wechat-mp-layout/SKILL.md` |
| 宿主元数据 | `/Users/jacky/.workbuddy/skills/wechat-mp-layout/_skillhub_meta.json` |
| 本报告 | `/Users/jacky/workdisk-workbuddy/research-skill/output/C_提示词规则包型/wechat-mp-layout_架构拆解与工作原理指南.md` |
| 规范检查卡 | `/Users/jacky/workdisk-workbuddy/research-skill/docs/spec-compliance.md` |
| 工作流 | `/Users/jacky/workdisk-workbuddy/research-skill/docs/WORKFLOW.md` |
| 索引 | `/Users/jacky/workdisk-workbuddy/research-skill/output/INDEX.md` |
| 探针脚本 | `/Users/jacky/workdisk-workbuddy/research-skill/experiments/mp_layout_probe.py` |
| 探针结果 | `/Users/jacky/workdisk-workbuddy/research-skill/experiments/mp_layout_probe_results.json` |
| 预检脚本 | `/Users/jacky/workdisk-workbuddy/research-skill/experiments/spec_check.py` |
| 微信官方规范 | https://developers.weixin.qq.com/doc/subscription/guide/product/plugin_spec.html （2026-12-06 核实） |

## 附录 B：核实方法可复现步骤

1. `ls -la / wc -c / wc -l / file` 包内目录 → 得 2 文件 7,130 B。
2. Grep 副作用关键字 → 0 命中。
3. `spec_check.py <dir>` 与 `--json` → L1 全符合、6 扩展字段、0 约定目录。
4. `mp_layout_probe.py audit` → 名称匹配 / Hex / 数值 / 字段 / 副作用，结果写入 `mp_layout_probe_results.json`。
5. `mp_layout_probe.py smoke` → 合规 0 FAIL、违规 10 FAIL + 1 WARN。
6. `check` 从 stdin 喂两组样例 → 真实 `EXIT=0` / `EXIT=2`。
7. WebSearch 微信编辑器 CSS 过滤 → 官方 plugin_spec 字体规范 + 3 份第三方规范。

**全部步骤只读，未改动 `~/.workbuddy/skills/wechat-mp-layout/` 内任何文件。**
