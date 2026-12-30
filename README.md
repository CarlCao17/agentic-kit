# Agentic Kit

个人原创 Agent Skills、工程协作契约与审美护栏规则集（兼容 **Antigravity / Codex / Claude Code / Cursor**）。

![技术方案常用术语视觉图谱](./skills/diagram-design/assets/templates/visual-glyph-lexicon.png)

---

## 目录结构

```text
agentic-kit/
├── templates/
│   └── AGENTS.md                      # 跨工具通用全局 AGENTS.md / CLAUDE.md 母本（工程契约 + 复杂度控制 8 原则）
├── rules/
│   ├── engineering-principles.md      # 个人工程协作契约、证据分层与代码复杂度控制 8 原则（always_on）
│   ├── diagram-aesthetics.md          # 技术架构与科研配图个人审美红线（6 条硬性护栏）
│   └── tech-spec-writing.md           # 技术方案与架构文档写作红线（Overview 分层 + 单请求贯穿 + 证据边界）
└── skills/
    ├── diagram-design/                # 全局唯一技术、科研与商业图表精绘技能 (v3.0)
    │   ├── SKILL.md                   # 统一路由入口 + 6 条强制 SVG 正交连线契约
    │   ├── references/
    │   │   ├── five-diagram-paradigms.md   # 五大核心工程/科研图表（架构/数据流/UR&ER/论文方案/泳道时序）
    │   │   ├── term-glyph-dictionary.md    # 36 个高频技术术语图形映射字典 & 去方框化杂志排版
    │   │   ├── academic-15-palette.md      # 15 色顶会低饱和粉彩色板 & 出图前 10 秒终检清单
    │   │   ├── primitive-icons.md          # 24x24 基础单色 IT 图标原语
    │   │   ├── import-*.md / animation.md  # Draw.io / Mermaid / Excalidraw 导入重绘与动效规范
    │   │   └── charts/type-*.md            # 29 类定量统计与管理分析图表精确坐标规范
    │   ├── assets/
    │   │   ├── templates/                  # 可直接复用的端云双核架构图 & 12 大术语视觉原语 SVG 母本
    │   │   └── exemplars/                  # OSDI / FAST / ICLR / CVPR 顶会论文与杂志信息图高清基准样图
    │   └── scripts/                        # .drawio / .mmd / .excalidraw 拓扑提取脚本
    └── translate-technical-article/   # 英文技术长文、科研论文与工程报告精译技能
        ├── SKILL.md                   # 源稿结构清单 + TL;DR 前置 + 术语顺读与表格恢复规范
        ├── references/
        │   └── rich-doc-import.md     # 富文本文档导入、配图原始宽高比锁定公式与幂等补写策略
        └── scripts/
            └── check_doc_figures.py   # macOS XML 导出图片框宽高比例自动化校验脚本
```

---

## 核心组件说明

### 1. `skills/diagram-design`（统一图表设计系统 v3.0）
将**中文工程技术方案配图**、**科研顶会论文方法图（OSDI / FAST / CVPR / ICLR 风格）**、**杂志级「去方框化」概念信息图**与**定量统计/管理图表**收敛为单一 Skill：
- **五大工程与科研范式**：系统全景架构图（双核对称 + 正交分区色域）、端云/流批数据流图（算子与产物交替 + 冷热物理分轨）、UR 用户旅程与 ER 领域模型图、论文创新方案示意图（冻结冷色 vs 创新暖色 + 外围虚线监督回路）、跨角色泳道与交互时序图。
- **形状即语义（36 术语图形字典）**：拒绝“万物皆方框”——异步消息流用**卧式单切面 3D 圆柱**、持久化数仓用**立式多层圆柱**、端云推理模型用**大小核阵芯片**、请求搭车用**主干实线吸附胶囊切面**、多实例集群用**错位叠卡**。
- **29 类定量统计与管理图表**：内置桑基图、瀑布图、甘特图、雷达图、四象限、鱼骨图、Wardley 地图等坐标规范，并支持 `.drawio` / `Mermaid` / `Excalidraw` 结构提取重绘。

### 2. `skills/translate-technical-article`（技术长文与论文精译系统）
- **结构零损耗**：动笔前建立源稿章节、对比表格、配图与代码块清单，杜绝 HTML/PDF 转换时将对比表压扁成散段或丢失行内超链接。
- **术语校准与高密度 `TL;DR`**：先校准领域工程术语再整段顺读，正文前置 `TL;DR` 直陈问题、方法、实验结果与适用边界。
- **富文本配图比例锁定**：内置显式宽高比计算规范与 `check_doc_figures.py` 自动核验脚本，防止宽幅技术配图被在线编辑器塞入正方形框产生大面积留白。

### 3. `rules/` & `templates/AGENTS.md`（个人工程与表达红线）
- **`engineering-principles.md` / `templates/AGENTS.md`**：结论先行沟通风格、严格证据分层（源码推断 ≠ 单测/Mock ≠ 部署 Ready ≠ 接口 200 ≠ 最终业务端到端结果）、以及**控制代码复杂度八原则**（只实现当前明确需求、仅在系统边界做校验、绝不用 `null` 静默吞异常、注释只写 `Why` 不写 `What`）。
- **`diagram-aesthetics.md`**：无冗余顶标题/底图例、视觉重心锚定画布中心、不同时效血缘分轨零交叉、平实对仗术语与 `2x` 高清渲染目视自检。
- **`tech-spec-writing.md`**：主张先行与 Overview/Detail 分层、一图建坐标系 + 一条真实请求端到端贯穿、模块职责与故障隔离表。

---

## 快速安装

### 方式一：安装到本机全局 Skills / Rules / AGENTS 目录

```bash
git clone https://github.com/CarlCao17/agentic-kit.git

# 1. 安装通用 Skills（Antigravity / Codex / Claude Code 自动共享发现）
mkdir -p ~/.agents/skills
cp -R agentic-kit/skills/* ~/.agents/skills/

# 2. 安装 Antigravity 全局规则
mkdir -p ~/.gemini/config/rules
cp agentic-kit/rules/*.md ~/.gemini/config/rules/

# 3. （可选）新电脑初始化 Codex / Claude Code 全局工作契约
cp agentic-kit/templates/AGENTS.md ~/.codex/AGENTS.md
cp agentic-kit/templates/AGENTS.md ~/.claude/CLAUDE.md
```

### 方式二：通过 `skills` CLI 一键安装

```bash
npx skills add CarlCao17/agentic-kit
```

---

## License

[MIT](./LICENSE)
