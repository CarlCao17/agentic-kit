# Agentic Kit

精选个人 Agent Skills 与审美护栏规则集（兼容 **Antigravity / Claude Code / Codex / Cursor**）。

![技术方案常用术语视觉图谱](./skills/diagram-design/assets/templates/visual-glyph-lexicon.png)

---

## 目录结构

```text
agentic-kit/
├── rules/
│   ├── diagram-aesthetics.md          # 技术架构与科研配图个人审美红线（6 条硬性护栏）
│   └── tech-spec-writing.md           # 技术方案与架构文档写作红线（Overview 分层 + 单请求贯穿 + 证据边界）
└── skills/
    └── diagram-design/                # 全局唯一技术、科研与商业图表精绘技能 (v3.0)
        ├── SKILL.md                   # 统一路由入口 + 6 条强制 SVG 正交连线契约
        ├── references/
        │   ├── five-diagram-paradigms.md   # 五大核心工程/科研图表（架构/数据流/UR&ER/论文方案/泳道时序）
        │   ├── term-glyph-dictionary.md    # 36 个高频技术术语图形映射字典 & 去方框化杂志排版
        │   ├── academic-15-palette.md      # 15 色顶会低饱和粉彩色板 & 出图前 10 秒终检清单
        │   ├── primitive-icons.md          # 24x24 基础单色 IT 图标原语
        │   ├── import-*.md / animation.md  # Draw.io / Mermaid / Excalidraw 导入重绘与动效规范
        │   └── charts/type-*.md            # 29 类定量统计与管理分析图表精确坐标规范
        ├── assets/
        │   ├── templates/                  # 可直接复用的端云双核架构图 & 12 大术语视觉原语 SVG 母本
        │   └── exemplars/                  # OSDI / FAST / ICLR / CVPR 顶会论文与杂志信息图高清基准样图
        └── scripts/                        # .drawio / .mmd / .excalidraw 拓扑提取脚本
```

---

## 核心组件说明

### 1. `skills/diagram-design`（统一图表设计系统 v3.0）
将**中文工程技术方案配图**、**科研顶会论文方法图（OSDI / FAST / CVPR / ICLR 风格）**、**杂志级「去方框化」概念信息图**与**定量统计/管理图表**收敛为单一 Skill：
- **五大工程与科研范式**：系统全景架构图（双核对称 + 正交分区色域）、端云/流批数据流图（算子与产物交替 + 冷热物理分轨）、UR 用户旅程与 ER 领域模型图、论文创新方案示意图（冻结冷色 vs 创新暖色 + 外围虚线监督回路）、跨角色泳道与交互时序图。
- **形状即语义（36 术语图形字典）**：拒绝“万物皆方框”——异步消息流用**卧式单切面 3D 圆柱**、持久化数仓用**立式多层圆柱**、端云推理模型用**大小核阵芯片**、请求搭车用**主干实线吸附胶囊切面**、多实例集群用**错位叠卡**。
- **29 类定量统计与管理图表**：内置桑基图、瀑布图、甘特图、雷达图、四象限、鱼骨图、Wardley 地图等坐标与排版规范，并支持 `.drawio` / `Mermaid` / `Excalidraw` 结构提取重绘。

### 2. `rules/diagram-aesthetics.md`（图表审美红线规则）
固化个人高频评审标准：
1. **极简去噪**：默认无顶部冗余图名大标题、无底部浮动图例，严砍多余括号小字与重复连线标注。
2. **中心重心锚定**：视觉重心锁定画布几何中轴的 1~2 个核心枢纽，外围数据源缩窄降饱和退居配角；主干箭头对准模块侧边垂直中心射出。
3. **真实血缘与平实术语**：不同时效/职责链路分轨一对一连接（拒绝虚假全贯通总线）；优先采用平实对仗术语（如用“配置管控”替代生硬的“控制面”）。
4. **交付前 `2x` Retina 高清渲染目视终检**。

### 3. `rules/tech-spec-writing.md`（技术方案与架构文档写作红线）
固化技术方案、RFC 与研究综述的写作契约：
1. **主张先行与 Overview/Detail 分层**：开篇直奔核心矛盾与顶层架构主张，全局 Overview 只讲一等公民模块与跨区主链路，细节下沉子模块详设。
2. **一图建坐标系 + 一条真实请求贯穿**：图文术语严格一致，用 1 个端到端真实案例（触发 → 输入 → 判断 → 输出 → 下游消费）走通机制。
3. **模块职责与故障隔离表 + 严分「已验证事实 / 本期设计 / 待补证假设」**。

---

## 快速安装

### 方式一：安装到全局 Skills 与 Rules 目录

```bash
git clone https://github.com/CarlCao17/agentic-kit.git

# 1. 安装统一版 diagram-design 技能（Antigravity / Claude Code / Codex 通用）
mkdir -p ~/.agents/skills
cp -R agentic-kit/skills/diagram-design ~/.agents/skills/diagram-design

# 2. （可选）安装 Antigravity 全局审美与技术方案写作规则
mkdir -p ~/.gemini/config/rules
cp agentic-kit/rules/*.md ~/.gemini/config/rules/
```

### 方式二：通过 `skills` CLI 一键安装

```bash
npx skills add CarlCao17/agentic-kit
```

---

## License

[MIT](./LICENSE)
