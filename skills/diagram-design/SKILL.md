---
name: diagram-design
description: >-
  全局唯一技术、科研与商业图表精绘技能。覆盖：(1) 中文工程技术方案全景架构图、端云/流批数据流图、UR/ER 领域与用户需求旅程图、跨角色泳道与交互时序图；(2) 科研顶会论文方案示意图（CVPR/OSDI/FAST/ICLR 风格）与「去方框化」杂志级技术概念信息图（内置 36 个高频技术术语几何原语库与 15 色科研低饱和调色板）；(3) 甘特图、桑基图、瀑布图、雷达图、象限图、柱状/折线/散点图、看板、鱼骨图等定量统计与管理图表，以及 .drawio / Mermaid / Excalidraw 导入重绘与动效导出。
license: MIT
metadata:
  version: "3.0"
---

# Diagram Design (Unified Tech, Paper & Editorial Diagram System)

本技能将**工程技术方案架构图**、**科研顶会论文配图（OSDI / FAST / CVPR / ICLR 风格）**、**杂志级「去方框化」概念信息图**与**定量统计/管理图表**统一收敛为单一入口，遵循“高信息信噪比、中心重心锚定、形状即语义、低饱和科研配色”的设计哲学。

---

## 1. 路由索引：按图表类型按需加载参考手册（Progressive Disclosure）

动笔前先判定目标图表属于以下哪一类，仅按需读取对应 `references/` 文件（节省上下文）：

### A. 核心工程与科研五大图表（90% 高频场景）
1. **系统架构图 · 数据流图 · UR/ER 图 · 论文方案示意图 · 泳道与交互时序图**：
   - 必读：[references/five-diagram-paradigms.md](./references/five-diagram-paradigms.md)
   - 顶会高清基准样图目录：`assets/exemplars/`（含 FAST'25 *Mooncake*、OSDI'24 *DistServe*、ICLR'24 *MetaGPT*、*DataFlow*、CVPR 双图等，绘前可用 `read_file` 参考构图）。
2. **「去方框化」杂志级概念卡 & 36 个常用技术术语图形字典**：
   - 必读：[references/term-glyph-dictionary.md](./references/term-glyph-dictionary.md)
   - 可直接拷贝 `<g>` 矢量组件代码的 SVG 母本：
     - 12 大核心技术术语视觉原语库：[assets/templates/visual-glyph-lexicon.svg](./assets/templates/visual-glyph-lexicon.svg)
     - 端云双核对称全景架构图模板：[assets/templates/cloud-edge-overview-template.svg](./assets/templates/cloud-edge-overview-template.svg)
   - 通用基础单色 IT 图标集（设备/用户/网络 24×24 SVG）：[references/primitive-icons.md](./references/primitive-icons.md)
3. **15 色科研顶会低饱和粉彩色板 & 出图前 10 秒终检表**：
   - 必读：[references/academic-15-palette.md](./references/academic-15-palette.md)

### B. 定量统计、管理分析与专项拓扑图表（按需调取精确坐标公式）
当绘制以下专项统计或管理图表时，读取 `references/charts/` 下对应的布局规范：
- **流程与状态扩展**：流程图 [type-flowchart.md](./references/charts/type-flowchart.md) · 状态机 [type-state.md](./references/charts/type-state.md) · 飞轮闭环 [type-loop.md](./references/charts/type-loop.md) · 时间线 [type-timeline.md](./references/charts/type-timeline.md)
- **定量统计图表**：柱状图 [type-bar.md](./references/charts/type-bar.md) · 折线/斜率/山脊图 [type-line.md](./references/charts/type-line.md) · 瀑布桥接图 [type-waterfall.md](./references/charts/type-waterfall.md) · 桑基流向图 [type-sankey.md](./references/charts/type-sankey.md) · 雷达图 [type-radar.md](./references/charts/type-radar.md) · 极坐标图 [type-polar.md](./references/charts/type-polar.md) · 散点/气泡图 [type-scatter.md](./references/charts/type-scatter.md) · 矩形树图 [type-treemap.md](./references/charts/type-treemap.md)
- **管理与战略分析**：四象限矩阵 [type-quadrant.md](./references/charts/type-quadrant.md) · 甘特图 [type-gantt.md](./references/charts/type-gantt.md) · 看板 [type-kanban.md](./references/charts/type-kanban.md) · 鱼骨根因图 [type-fishbone.md](./references/charts/type-fishbone.md) · 金字塔/漏斗 [type-pyramid.md](./references/charts/type-pyramid.md) · 韦恩图 [type-venn.md](./references/charts/type-venn.md) · Wardley 地图 [type-wardley.md](./references/charts/type-wardley.md) · 用户故事地图 [type-story-map.md](./references/charts/type-story-map.md) · 组织架构 [type-org-chart.md](./references/charts/type-org-chart.md)
- **底层物理与部署拓扑**：部署拓扑 [type-deployment.md](./references/charts/type-deployment.md) · 物理 SQL 库表 [type-db-schema.md](./references/charts/type-db-schema.md) · 依赖图 [type-dependency.md](./references/charts/type-dependency.md) · UML 类图 [type-uml-class.md](./references/charts/type-uml-class.md) · 树与嵌套层级 [type-tree.md](./references/charts/type-tree.md) / [type-nested.md](./references/charts/type-nested.md) / [type-layers.md](./references/charts/type-layers.md) · 数仓奖牌分层 [type-medallion.md](./references/charts/type-medallion.md)

### C. 存量图表导入重绘与可选交互动效
- **重绘 `.drawio` / `.mmd` (Mermaid) / `.excalidraw`**：先运行 `scripts/drawio_extract.py`、`scripts/mermaid_extract.py` 或 `scripts/excalidraw_extract.py` 提取拓扑结构，再按 [import-drawio.md](./references/import-drawio.md) / [import-mermaid.md](./references/import-mermaid.md) / [import-excalidraw.md](./references/import-excalidraw.md) 重新排版精绘（绝不照搬原图自动布局坐标）。
- **可选交互动效（仅当用户明确要求动画演示时启用）**：读取 [animation.md](./references/animation.md)。

---

## 2. 核心设计红线与六条强制连线契约

### 2.1 视觉重心与极简去噪原则
1. **无冗余大标题与图例**：默认**不画顶部图名大标题**、**不画底部或浮动图例框**（仅杂志级单页概念海报卡除外），依靠清晰分区与形态自解释。
2. **严砍废字（Overview vs. Detail 分离）**：全局图只保留一等公民模块与编号主干动脉（`1 / 2 / 3` 或 `s1 → s2 → s3`），删除非必要括号备注（如 `(Android / iOS)`、`（待规划）`）及与上方框名重复的连线文字。
3. **中心重心锚定**：将 **1~2 个核心枢纽模块**（或左右端云对称双核）置于画布几何中轴最高视觉权重位置；边缘数据源与底部辅助批处理框缩窄宽度、降低饱和度、去掉重复重图标。
4. **形状即语义（拒绝万物皆方框）**：消息队列用**卧式单切面 3D 圆柱**，持久化数仓用**立式多层圆柱**，推理模型用**芯片/晶圆核阵**，多实例集群用**错位叠卡**，远期模块直接用**虚线框+虚线**表示。
5. **真实血缘与平实术语**：不同时效/职责链路分轨零交叉一对一连接，严禁偷懒合并成虚假“全贯通总线”；术语平实且同层组件抽象粒度严格对等（如“配置管控”替代“控制面”）。

### 2.2 六条强制 SVG 连线几何规范（Mandatory Connector Rules）
1. **强制正交圆角折线**：非水平/垂直对齐节点之间必须使用 `Q` 圆角正交折线（`r=6~8px`），**严禁斜拉对角直线**：
   ```svg
   <path d="M x1,y1 H mid-8 Q mid,y1 mid,y1+8 V y2-8 Q mid,y2 mid+8,y2 H x2" fill="none" stroke="..." stroke-width="1.8" marker-end="url(#arr)"/>
   ```
2. **主干箭头垂直居中射出**：调整相邻容器纵坐标，使跨区主干箭头从子模块侧边**垂直中心**水平射出，严禁紧贴圆角弧线切边局促射出。
3. **Z-Order 先线后框 + 压线标签遮罩**：绘制顺序固定为 `背景 → 分区色块 → 外层壳框 → 连线与遮罩标签 → 内部子卡片`；任何跨线或贴线标签必须垫不透明同底色 `<rect>` 遮罩，且遮罩不可骑压大分区边框或被后绘节点裁切。
4. **同边多线均匀分摊端口**：同一条边进出多根线时，端口间距 `>= 12px`，平行段间距 `>= 12px`，严禁多线共点重叠。
5. **零交叉优先，必交叉用跳线桥（Arc Hop）**：优先通过分轨或调整顺序消除交叉；万不得已交叉时，在次要/虚线连线上加 `r=8` 半圆跳线弧 `a 8,8 0 0,1 16,0`。
6. **严禁竖排文字**：所有标签一律水平排布，禁止 `writing-mode: vertical`。

---

## 3. 标准交付与高清目视自检流程

1. **生成矢量母本**：直接编写干净、坐标对齐 `4px` 网格的独立 `.svg` 文件（或内嵌 SVG 的自包含 `.html`）。
2. **导出 `2x` Retina 高清位图**：用无边距 HTML 包装 SVG，调用 Headless Chrome 导出 `2x` PNG：
   ```bash
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
     --headless --disable-gpu --user-data-dir=/tmp/chrome-headless-profile \
     --hide-scrollbars --force-device-scale-factor=2 \
     --window-size=<WIDTH>,<HEIGHT> \
     --screenshot="<OUTPUT_PNG>" "file://<WRAPPER_HTML>"
   ```
3. **强制 `read_file` 目视终检**：交付前**必须**用 `read_file` 打开导出的 `.png`，对照 [references/academic-15-palette.md](./references/academic-15-palette.md) 的 **10 秒终检清单**逐处检查重心、对齐、箭头与文字遮罩，修复全部视觉瑕疵后再呈现给用户。
