# tao-style

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-style.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/logo-style-light.svg">
    <img src="assets/logo-style-light.svg" alt="tao-style logo" width="420">
  </picture>
</p>

<p align="center">
  <img alt="Skill: tao-style" src="https://img.shields.io/badge/Skill-tao--style-2A2F80">
  <img alt="Scientific plotting" src="https://img.shields.io/badge/Scientific%20Plotting-Matplotlib-4378BC">
  <img alt="Slides: Beamer" src="https://img.shields.io/badge/Slides-Beamer-808080">
  <img alt="Codex" src="https://img.shields.io/badge/Codex-ready-000000">
  <img alt="Claude Code" src="https://img.shields.io/badge/Claude%20Code-ready-B04A4A">
</p>

<p align="center">
  <a href="#english-version">English Version</a>
</p>

<a id="chinese-version"></a>

`tao-style` 是面向科研绘图和科研报告生成的个人视觉风格 Skill。Codex 或 Claude Code 可在生成图表、slides 和相关科研视觉材料时调用。

## 范围

- 科研绘图：默认 Python/Matplotlib；规则可迁移到 MATLAB、C++/ROOT、Plotly 和 LaTeX/pgfplots。
- 科研报告：支持 [`yangtaogit/tao-slides`](https://github.com/yangtaogit/tao-slides) 模板（PowerPoint、HTML、Beamer）。
- 学术文档：支持 [`yangtaogit/tao-document`](https://github.com/yangtaogit/tao-document) 模板。
- 规则文件：`references/style-profile.md`（共享色值与字体）、`references/scientific-plotting.md`（通用绘图规则）、`references/matplotlib.md`（Matplotlib helper 用法）、`references/plotly.md`（Plotly 与交互 HTML）、`references/scientific-slides.md`（科研报告：PowerPoint、HTML、Beamer）、`references/academic-documents.md`（学术文档）。Python helper：`scripts/apply_tao_style.py`。

## 科研绘图风格

### 后端与输出

- 默认后端：Python/Matplotlib。
- 未指定格式时只保存 SVG，不同时生成 PNG、PDF 或其他预览副本；仅在明确要求或目标平台需要时额外输出其他格式。
- 默认 SVG 将文字转为 path，确保跨环境显示一致。明确要求 PDF 时嵌入字体；只有明确需要可编辑文字时，才保留 SVG/PDF 文本并确认目标环境具备对应字体。

### Plotly 交互 HTML

- 交互 HTML 优先使用 Plotly，沿用 tao-style 配色、字号、线型与坐标框规则，并指定 Helvetica。
- 多个 HTML 共用一份 `plotly.min.js` 和 `tao-fonts.css`，避免重复嵌入；支持离线打开，分享时需携带这两个文件。
- 接受 Plotly 与 Matplotlib 正常的 3D 渲染差异，不为追求外观一致而额外修改原生渲染。
- 具体映射和导出方式见 [Plotly 规则](references/plotly.md)；Plotly helper 设置坐标框、字体、图例和二维 colorbar，并自动扩展画布，使坐标框保持规定尺寸；曲线、色阶、log 刻度和三维场景需要按该规则补齐。

### 字体与字号

- 英文字体首选 Helvetica；中文字体首选宋体；数学公式字体使用 Computer Modern。
- 仓库随附 Helvetica 字体文件，位于 `assets/fonts/helvetica/`。Matplotlib helper 会将其按需注册到当前 Python 进程，不复制到系统或用户字体目录，进程结束后即失效。
- 仅在绘图后端不支持局部字体加载或随附字体不可用时，才改用 Arimo、Noto Sans 或 Nimbus Sans 等兼容字体，并明确说明替代关系。
- 普通坐标轴标题、tick、legend、annotation 尽量不用 Matplotlib mathtext。
- 坐标轴标题使用 `9 pt`；tick 数字使用 `8 pt`；legend 使用 `8 pt`。

### 坐标框尺寸与比例

- 单图科研图固定黑色 XY 坐标框的物理尺寸，canvas 可随标签、legend、colorbar 等外置元素自适应扩展。
- 默认比例为 `3:2`，坐标框尺寸为 `3.0 in × 2.0 in`。常用单图尺寸：`1:1 = 2.0 in × 2.0 in`，`3:2 = 3.0 in × 2.0 in`，`5:3 = 3.33 in × 2.0 in`，`2:3 = 2.0 in × 3.0 in`，`3:5 = 2.0 in × 3.33 in`。
- 默认不固定导出 canvas 的高度或宽度；固定坐标框后，canvas 按标题、tick label、坐标轴标题、legend、colorbar 和 annotation 等可见内容自适应裁切，并保留少量安全边距。
- 等比例 XY 图是单图比例规则的例外。若 X/Y 都是长度、位置、空间坐标、几何尺寸等需要真实比例关系的量，默认固定 X 坐标框长度为 `3.0 in`，Y 坐标框高度按显示范围比例自适应：`Y 高度 = 3.0 in × (Y range / X range)`，并使用等比例数据显示。
- 多图排列、论文栏宽、slides 占位和 poster/report 版式不受单图默认尺寸限制，应按目标版式确定。

### 坐标轴、tick 与标签

- 默认封闭黑色坐标框；上下左右 spine 可见。
- tick 向内；顶部和右侧也显示 tick。
- 坐标轴线宽为 `0.6 pt`；主 tick 线宽为 `0.6`；副 tick 线宽为 `0.3`。
- 默认不使用 grid；需要网格线时，只显示主 tick 对应的灰色 dotted 网格线，颜色 `#9E9E9E`，线型 `":"`，线宽 `0.2 pt`，不显示副 tick 网格线。
- 单位格式：`Quantity [Unit]`，例如 `Bias Voltage [V]`、`Current [A]`。
- base-10 log 主刻度使用普通文本上标，如 `10⁻⁶`；不用 Matplotlib mathtext；副 tick 默认保留。不足两个数量级时，同时标注 `2×10⁻³`、`5×10⁻³` 等刻度。

### 三维坐标

- Matplotlib 三维图默认将 Z 轴、刻度和轴标题放在画面左侧，色标仍在右侧；导出时按实际绘制内容裁切，不留大块空白。Plotly 保留原生三维渲染。

- 默认显示 `X/Y/Z` 坐标框并使用正交投影 `projection="ortho"`；仅在强调景深时使用透视投影。pane 透明，pane 边和轴线为黑色 `0.6 pt`，并用 `add_matplotlib_3d_box_edge` 补齐 Matplotlib 漏画的棱线。
- 仅显示主 tick（向内）及其对应的灰色点状网格（`#9E9E9E`、`":"`、`0.2 pt`）。每轴约 5 个主 tick，轴标题 `9 pt`、tick label `8 pt`，单位继续使用 `Quantity [Unit]`。
- 紧凑布局以 `zoom=1.2`、`tick_pad=-1.5`、`labelpad=-3.0`、`zlabelpad=-6.0` 为起始值，并按最终视角检查。
- 额外数值使用 tao 梯度；colorbar 置于右侧、黑色 `0.6 pt` 外框，并通过 `add_matplotlib_3d_colorbar` 避免与标签重叠。三维 canvas 按视角、数据和 colorbar 自适应，不受二维单图坐标框尺寸限制。
- X/Y/Z 需要真实等比例时，按显示范围设置 box aspect；范围比例极端时先询问是否裁剪。
- 仅在明确要求隐藏坐标或突出数据主体时，隐藏坐标框、tick、pane 和网格，改用图内小型 `XYZ` 方向标与 colorbar；自适应裁切且不得遮挡数据。

完整 Matplotlib 参数与 helper 用法见 `references/matplotlib.md`。

### 颜色

- 默认偏好冷色调、暗蓝、黑色和灰色。
- 核心颜色锚点（`tao-core`）为 deep blue `#2A2F80`、black `#000000`、gray `#808080`。muted red `#B04A4A` 仅在需要明确强调时使用，不进入普通序列。
- 配色先判断数据语义，再看系列数；用户指定或已有的数据配色优先。独立类别按数量使用默认色：1 系列 `#2A2F80`；2 系列 `#2A2F80`、`#808080`；3 系列 `#2A2F80`、`#808080`、`#000000`。超过 3 个独立类别使用 tao 离散色板，不因数量多就改成渐变。
- 同一参数的有序变化（温度、时间、浓度、电压等）默认使用完整的 `tao` 多色梯度：参数由低到高对应深蓝→青→绿→黄→橙→红，即使只有 2–3 组也如此；`tao-blue`、`tao-gray` 仅为可选单色梯度。按实际参数值取色，不按文件顺序；不等间隔保留数值间距，重复值同色，可比较的子图共用色阶。只有一个不同的参数值时使用单色。
- 样品编号、曲线相似或统计相关性不等于有序参数；关系不明确时按独立类别处理，仅在会影响科学解释时询问。少量有序曲线优先用带单位的图例；多曲线可使用与曲线映射一致的 colorbar。完整 tao 梯度不截去蓝端，检查黄、青细线的对比度；仅可选单色梯度避开接近白色的一端。
- Python helper：独立类别用 `series_colors(n)`（1–3 组）；有序参数用 `ordered_series_colors(values)`，可通过 `vmin/vmax` 固定跨子图范围。完整判断规则见 [科研绘图配色](references/scientific-plotting.md#color)。
- tao 的色板用于需要更强视觉区分或专用 colorbar 的场景：`#2A2F80`、`#3953A5`、`#4378BC`、`#6FCCDE`、`#99CB6F`、`#F6EB14`、`#F67F21`、`#EE2024`、`#7D1415`。
- 需要绿色或红色语义的顺序数据可用附加梯度：tao green `#EFF9EA`、`#C7EBB4`、`#92D982`、`#55BE55`、`#2BA13C`、`#158029`、`#0E5A20`；tao red `#FCEFEC`、`#F8C4BA`、`#F09083`、`#DD4B3E`、`#9E1A15`。这两条梯度有意比分类色更明亮；强调红 `#B04A4A` 属于分类色，不在 tao red 梯度中。
- colorbar 默认置于坐标框外右侧，竖向布局，黑色外框线宽与坐标轴一致；竖向单图带右侧 colorbar 时，保持坐标框宽度固定并让 canvas 向右扩展，避免重叠。

### 线条、marker 与 error bar

- 普通连续曲线和拟合曲线默认 line width 为 `1.0 pt`。
- 二维 XY 数据点密集时优先只用线条，避免 marker 拥挤。
- 多条普通曲线或拟合曲线使用分类颜色时，用颜色和线型共同区分；线型顺序为 solid、dashed、dotted、dash-dot。
- 使用梯度色系表示多条曲线时，所有曲线均使用实线。
- 默认 marker size 为 `3.2 pt`，marker edge width 为 `0.7 pt`。
- 默认 error bar line width 为 `0.6 pt`，cap size 为 `1.6 pt`。

### Legend

以下规则是优先方案，不是硬性规定：先按规则放置，再根据实际出图的美观度自行调整，例如换到另一侧、改放框内或框外、挪动位置。

- **框内还是框外**：看坐标框内的空白，不看条目数。
  - 有空白区域能让每个条目与数据至少留 `0.03 in` 时，放在框内，不加边框。
  - 3 条及以下优先放在框内，细则见下一条。
  - 4 条及以上时不为放 legend 而压缩数据区域，框内放不下就放到框外。
- **3 条及以下**：
  - 与数据至少留 `0.09 in`。
  - 横排成一行时水平居中；竖排成一列时与坐标框顶边对齐，角落空着就靠角，两侧有数据时也可放在中间。不出现上二下一的排法。
  - 数据铺满坐标框时，略微放大 y 轴范围腾出空间：最多放大 30%，并对齐到下一个刻度。
  - 标签特别长、框内放不下或放进去显得拥挤时，仍放到框外。
- **框外**：白底圆角黑色 `0.6 pt` 边框。
  - 有序参数扫描和竖版坐标框放右侧；条目较少的类别 legend 放上侧；上方已有内容或标签很长时放下侧。
  - 上/下侧 legend 外框与坐标框等宽，条目按等宽网格逐行排列。
  - 右侧 legend 保持自然高度，顶边与坐标框对齐；超出坐标框高度时才分为多列。

### 直方图

- y 轴模式未指定且上下文不明确时，默认使用 raw `Count` 并说明假设；仅在归一化会实质影响结果时询问是否使用 `Probability Density [1/Unit]`。
- 默认样式为阶梯状 bin 外轮廓加浅填充色；外轮廓沿 bin 边界绘制，不连接 bin 中点。
- 只有 bin 宽较大、统计量较低或需要拟合并展示每个 bin 的不确定度时，才使用 marker + errorbar。

## 学术报告 / Slides

- 生成科研 slides 且未指定输出格式时，先询问使用 PowerPoint、HTML 还是 Beamer。
- 三种格式都使用 [`yangtaogit/tao-slides`](https://github.com/yangtaogit/tao-slides) 模板。
- 生成前获取或定位模板，并检查 README、`AGENTS.md`、所选格式的模板文件和构建命令。
- 在模板副本或新的报告项目目录中生成内容，不直接修改模板源，除非明确要求修改模板。
- 插图使用矢量图：PowerPoint 和 HTML 用 SVG，Beamer 用 PDF。
- slides 中的新科研图仍遵守 tao-style 科研绘图规则。

## 学术文档 / Documents

- 生成学术文档、manuscript、report、note 或 handout 且未指定模板时，先询问是否使用 [`yangtaogit/tao-document`](https://github.com/yangtaogit/tao-document) 模板。
- 使用该模板时，生成前获取或定位模板，并检查 README、示例、样式文件、资源文件和构建命令。
- 在模板副本或新的文档项目目录中生成内容，不直接修改模板源，除非明确要求修改模板。
- 文档中新增科研图仍遵守 tao-style 科研绘图规则。

## 绘图风格样例

### 色系规则总览

<img src="example/color_style_overview.svg" alt="tao-style color overview" width="100%">

<table width="100%">
  <tr>
    <td colspan="2">色板展示</td>
  </tr>
  <tr>
    <td colspan="2"><img src="example/tao_palette.svg" alt="tao palette example" width="100%"></td>
  </tr>
  <tr>
    <td width="50%">带状填充曲线</td>
    <td>tao 色板带状填充</td>
  </tr>
  <tr>
    <td><img src="example/band_curves.svg" alt="Band curves example" height="220"></td>
    <td><img src="example/band_tao_palette.svg" alt="tao palette band example" height="220"></td>
  </tr>
  <tr>
    <td width="50%">2:3 竖向曲线图</td>
    <td>2:3 竖向等高线图</td>
  </tr>
  <tr>
    <td><img src="example/portrait_2_3_curves.svg" alt="2:3 portrait curves example" height="285"></td>
    <td><img src="example/portrait_2_3_contour.svg" alt="2:3 portrait contour example" height="285"></td>
  </tr>
  <tr>
    <td width="50%">三维曲面图</td>
    <td>4D 数据颜色映射</td>
  </tr>
  <tr>
    <td><img src="example/surface_3d.svg" alt="3D surface example" height="160"></td>
    <td><img src="example/data_4d.svg" alt="4D data color mapping example" height="160"></td>
  </tr>
  <tr>
    <td width="50%">隐藏坐标三维曲面图</td>
    <td>隐藏坐标 4D 数据图</td>
  </tr>
  <tr>
    <td><img src="example/surface_3d_hidden_axes.svg" alt="Hidden-axis 3D surface example" height="160"></td>
    <td><img src="example/data_4d_hidden_axes.svg" alt="Hidden-axis 4D data example" height="160"></td>
  </tr>
  <tr>
    <td width="50%">XY 离散数据与拟合</td>
    <td>高斯分布样本误差棒</td>
  </tr>
  <tr>
    <td><img src="example/xy_linear_fit.svg" alt="XY linear fit example" height="220"></td>
    <td><img src="example/gaussian_errorbar.svg" alt="Gaussian error bar example" height="220"></td>
  </tr>
  <tr>
    <td width="50%">对数坐标</td>
    <td>多曲线渐变与自动 Legend 位置</td>
  </tr>
  <tr>
    <td><img src="example/log_axis.svg" alt="Log axis example" height="220"></td>
    <td><img src="example/many_curves_gradient.svg" alt="Many curves gradient example" height="220"></td>
  </tr>
  <tr>
    <td width="50%">主 tick 网格线曲线</td>
    <td>对数坐标主 tick 网格线</td>
  </tr>
  <tr>
    <td><img src="example/grid_linear.svg" alt="Major tick grid linear example" height="220"></td>
    <td><img src="example/grid_log_axis.svg" alt="Major tick grid log-axis example" height="220"></td>
  </tr>
  <tr>
    <td width="50%">多个直方图填充</td>
    <td>曲线局部放大</td>
  </tr>
  <tr>
    <td><img src="example/multiple_histograms.svg" alt="Multiple filled histograms example" height="220"></td>
    <td><img src="example/inset_zoom.svg" alt="Inset zoom example" height="220"></td>
  </tr>
</table>

### Legend 放置

以下 6 个例子均由 Skill 按上文 Legend 规则自动放置，依次展示框内、框内加顶部留白，以及框外上侧、下侧和右侧。

<table width="100%">
  <tr>
    <td width="50%">框内：有序参数扫描，右上角有空白</td>
    <td>框内：长标签也能放进空白角</td>
  </tr>
  <tr>
    <td><img src="example/legend_inside_sweep.svg" alt="Legend inside an empty corner" height="223"></td>
    <td><img src="example/legend_inside_long_labels.svg" alt="Long-label legend inside" height="220"></td>
  </tr>
  <tr>
    <td width="50%">框内：3 条曲线铺满坐标框，顶部略加留白，一行居中</td>
    <td>外置上侧：6 条曲线铺满坐标框</td>
  </tr>
  <tr>
    <td><img src="example/legend_inside_headroom.svg" alt="Three-entry legend inside with headroom" height="223"></td>
    <td><img src="example/legend_outside_top.svg" alt="Legend outside top" height="261"></td>
  </tr>
  <tr>
    <td width="50%">外置下侧：上方已有第二横轴</td>
    <td>外置右侧：竖版有序参数，顶边对齐</td>
  </tr>
  <tr>
    <td><img src="example/legend_outside_bottom.svg" alt="Legend outside bottom" height="288"></td>
    <td><img src="example/legend_outside_right.svg" alt="Legend outside right" height="316"></td>
  </tr>
</table>

## 安装

安装目标为 AI 工具 `skills` 目录下的 `tao-style/` 文件夹。

克隆仓库：

```bash
git clone https://github.com/yangtaogit/tao-style.git
cd tao-style
```

安装到 Codex：

```bash
python3 scripts/install_skill.py --target codex --mode copy --force
```

安装到 Claude Code：

```bash
python3 scripts/install_skill.py --target claude-code --mode copy --force
```

同时安装或更新 Codex 和 Claude Code：

```bash
python3 scripts/install_skill.py --target all --mode copy --force
```

自定义 Skill 目录：添加 `--skills-dir /path/to/skills`。预览操作：添加 `--dry-run`。

Skill 安装会复制随附字体文件，但不会将字体安装到操作系统。Matplotlib helper 会在当前绘图进程内按需注册字体；可手动验证：

```bash
python3 scripts/manage_fonts.py --check
```

## 更新

copy 安装：

```bash
git pull
python3 scripts/install_skill.py --target all --mode copy --force
```

symlink 安装：更新本仓库即可。

## 使用

显式调用：

```text
请用 $tao-style 生成这张科研图。
```

Claude Code 可用 `/tao-style` 调用。未显式调用但任务涉及科研绘图时，AI 应先询问是否采用 tao-style。

## English Version

<a id="english-version"></a>

`tao-style` is a personal visual-style Skill for scientific plots and scientific reports. Codex or Claude Code can apply it when generating plots, slides, and related scientific visual materials.

## Scope

- Scientific plotting defaults to Python/Matplotlib. Rules are portable to MATLAB, C++/ROOT, Plotly, and LaTeX/pgfplots.
- Scientific reports support the [`yangtaogit/tao-slides`](https://github.com/yangtaogit/tao-slides) templates (PowerPoint, HTML, and Beamer).
- Academic documents support the [`yangtaogit/tao-document`](https://github.com/yangtaogit/tao-document) template.
- Rule files: `references/style-profile.md` (shared palette and fonts), `references/scientific-plotting.md` (plotting rules for any stack), `references/matplotlib.md` (Matplotlib helper usage), `references/plotly.md` (Plotly and interactive HTML), `references/scientific-slides.md` (scientific reports in PowerPoint, HTML, and Beamer), `references/academic-documents.md` (academic documents). Python helper: `scripts/apply_tao_style.py`.

## Scientific Plotting Rules

### Backend and Output

- Default backend: Python/Matplotlib.
- When no format is specified, save only SVG; do not also generate PNG, PDF, or other preview copies. Produce another format only when explicitly requested or required by the target medium.
- Default SVG output converts text to paths for stable cross-environment rendering. Embed fonts when PDF is explicitly requested. Keep editable SVG/PDF text only when explicitly needed and after confirming that the target environment has the required fonts.

### Plotly Interactive HTML

- Prefer Plotly for interactive HTML, retaining tao-style colors, sizes, line styles, axes and specified Helvetica.
- Share one `plotly.min.js` and `tao-fonts.css` across HTML pages to avoid duplicate payloads. Include both files when sharing the offline bundle.
- Accept normal native 3D rendering differences between Plotly and Matplotlib; do not modify native rendering merely to make their appearance match.
- See the [Plotly rules](references/plotly.md) for style mapping and export details. The Plotly helper sets the axes box, fonts, legend and 2D colorbars, and expands the canvas so the axes box keeps its specified size; style the traces, colorscales, log ticks and 3D scenes according to that reference.

### Fonts and Sizes

- English text should prefer Helvetica; Chinese text should prefer Songti; mathematical expressions use Computer Modern.
- Helvetica files are bundled under `assets/fonts/helvetica/`. The Matplotlib helper registers them only in the current Python process; it does not copy them into system or user font directories, and registration ends with the process.
- Use a compatible font such as Arimo, Noto Sans, or Nimbus Sans only when the plotting backend cannot load local fonts or the bundled files are unavailable, and disclose the substitution.
- Regular axis labels, tick labels, legends, and annotations should avoid Matplotlib mathtext when possible.
- Axis labels use `9 pt`; tick labels use `8 pt`; legends use `8 pt`.

### Axes Box Size and Aspect Ratio

- Single-panel scientific plots fix the physical size of the black XY axes box; the canvas may expand for labels, legends, colorbars, and annotations.
- The default ratio is `3:2`, with a `3.0 in × 2.0 in` axes box. Common single-panel sizes are `1:1 = 2.0 in × 2.0 in`, `3:2 = 3.0 in × 2.0 in`, `5:3 = 3.33 in × 2.0 in`, `2:3 = 2.0 in × 3.0 in`, and `3:5 = 2.0 in × 3.33 in`.
- Exported canvas height and width are not fixed by default. After the axes box is fixed, crop the canvas adaptively around visible content such as titles, tick labels, axis labels, legends, colorbars, and annotations, with a small safety margin.
- Equal-unit XY plots are an exception to the default single-panel ratios. When X and Y are both physical lengths, positions, spatial coordinates, or geometry dimensions that require true scale, fix the X-axis box width at `3.0 in` and compute the Y-axis box height from the displayed range ratio: `Y height = 3.0 in × (Y range / X range)`, using equal data aspect.
- Multi-panel figures, journal columns, slide placeholders, poster panels, and report layouts should be sized for the target layout rather than the single-panel default.

### Axes, Ticks, and Labels

- Use a closed black axis box by default; all four spines are visible.
- Ticks point inward; top and right ticks are shown.
- Axis line width is `0.6 pt`; major tick width `0.6`, length `2.5 pt`; minor tick width `0.3`, length `1.5 pt`.
- Grid lines are off by default; when needed, show only major-tick grid lines with color `#9E9E9E`, dotted linestyle `":"`, and linewidth `0.2 pt`. Do not show minor-tick grid lines.
- Units use square brackets, such as `Bias Voltage [V]` and `Current [A]`.
- Base-10 log major ticks should be displayed as plain-text superscripts such as `10⁻⁶`, not Matplotlib mathtext. Minor ticks should remain visible unless they become too crowded. With fewer than two decades, ticks such as `2×10⁻³` and `5×10⁻³` are labeled too.

### 3D Axes

- Matplotlib 3D figures place the Z axis, ticks and title on the screen-left side by default, with colorbars on the right; export crops to what is actually drawn, without large blank areas. Plotly retains its native 3D rendering.

- Show the `X/Y/Z` coordinate box by default with orthographic projection, `projection="ortho"`; use perspective only when depth is intentional. Keep panes transparent with black `0.6 pt` pane edges and axis lines, and use `add_matplotlib_3d_box_edge` to stroke the box edges Matplotlib leaves out.
- Show only major ticks, pointing inward, and their grid lines, using `#9E9E9E`, `":"`, and `0.2 pt`. Keep about five major ticks per axis, with `9 pt` axis labels, `8 pt` tick labels, and `Quantity [Unit]` units.
- Start compact layout at `zoom=1.2`, `tick_pad=-1.5`, `labelpad=-3.0`, and `zlabelpad=-6.0`, then verify at the final view angle.
- Encode additional values with tao gradients. Put a black `0.6 pt` colorbar on the right using `add_matplotlib_3d_colorbar` to avoid label overlap. Size the 3D canvas for the view, data, and colorbar rather than the 2D single-panel axes-box rule.
- For true equal-unit X/Y/Z data, set the box aspect from displayed ranges; ask before cropping when the ratio is extreme.
- Use hidden-axis 3D/4D style only when coordinates should be hidden or the data body emphasized. Hide the coordinate box, ticks, panes, and grid; add a compact in-figure `XYZ` marker and colorbar, crop adaptively, and keep both clear of the data.

See `references/matplotlib.md` for complete Matplotlib parameters and helper usage.

### Colors

- The default palette favors cool tones, dark blue, black, and gray.
- The core color anchors (`tao-core`) are deep blue `#2A2F80`, black `#000000`, and gray `#808080`. Muted red `#B04A4A` is used only for explicit emphasis and never enters the ordinary sequence.
- Choose colors by data semantics before series count; explicit or established data mappings take priority. Independent categories retain the defaults: 1 series `#2A2F80`; 2 series `#2A2F80`, `#808080`; 3 series `#2A2F80`, `#808080`, `#000000`. More than three independent categories use the discrete tao palette, not a gradient merely because there are many curves.
- Ordered changes in a shared parameter (temperature, time, concentration, voltage, etc.) use the full `tao` multi-hue gradient, even for 2–3 groups: low-to-high values follow deep blue → cyan → green → yellow → orange → red. `tao-blue` and `tao-gray` remain optional single-hue alternatives. Map actual parameter values, not file order: preserve unequal numeric intervals, give equal values equal colors, and share scales across comparable panels. A single distinct parameter value uses one color.
- Sample IDs, similar curves, and statistical correlation do not establish parameter order. Unknown relationships fall back to categories; ask only when interpretation would materially change. Prefer a legend with units for a few ordered curves; many curves may use a colorbar matching the curve mapping. Keep the full tao gradient's blue end and check yellow/cyan line contrast; avoid near-white colors only for optional single-hue gradients.
- Python helpers: use `series_colors(n)` for 1–3 independent categories and `ordered_series_colors(values)` for ordered parameters, with `vmin/vmax` for shared panel ranges. See the [plotting color rules](references/scientific-plotting.md#color) for the full decision workflow.
- The tao palette is available when stronger visual separation or a dedicated colorbar is needed: `#2A2F80`, `#3953A5`, `#4378BC`, `#6FCCDE`, `#99CB6F`, `#F6EB14`, `#F67F21`, `#EE2024`, `#7D1415`.
- Additional family gradients when the data semantics call for green or red: tao green `#EFF9EA`, `#C7EBB4`, `#92D982`, `#55BE55`, `#2BA13C`, `#158029`, `#0E5A20`; tao red `#FCEFEC`, `#F8C4BA`, `#F09083`, `#DD4B3E`, `#9E1A15`. These two are deliberately brighter than the categorical colors; the emphasis red `#B04A4A` is a categorical color and not part of the tao red gradient.
- Colorbars should be placed outside the right side of the corresponding axes, use a vertical layout, and keep a black outline width matching the axes box.

### Lines, Markers, and Error Bars

- Regular continuous curves and fitted curves default to a line width of `1.0 pt`.
- For dense two-dimensional XY data, prefer line-only plots to avoid overcrowded markers.
- Multiple ordinary or fitted curves with categorical colors should be distinguished by both color and line style, with the default order solid, dashed, dotted, and dash-dot.
- When curves use a gradient color scheme, keep all curves solid.
- Default marker size is `3.2 pt`; marker edge width is `0.7 pt`.
- Default error-bar line width is `0.6 pt`; cap size is `1.6 pt`.

### Legends

These rules are the preferred default, not fixed requirements: place the legend by the rules first, then adjust it by how the rendered figure looks, for example by moving it to another side, inside instead of outside, or to another position.

- **Inside or outside**: decided by the empty space in the axes box, not by the number of entries.
  - If an empty region keeps at least `0.03 in` between every entry and the data, place the legend inside without a frame.
  - Legends with three or fewer entries prefer the inside; see the next item.
  - With four or more entries, never compress the data area to make room; if the legend does not fit inside, place it outside.
- **Three or fewer entries**:
  - Keep at least `0.09 in` from the data.
  - Use one horizontally centered row, or one column aligned to the top of the axes box: in a corner when the corner is free, or in the middle when data lie on both sides. Never two entries over one.
  - When the data fill the box, extend the y range slightly to make room, by at most 30% and snapped to the next tick.
  - Very long labels, or a legend that does not fit or looks crowded inside, still go outside.
- **Outside**: a white, rounded, black `0.6 pt` frame.
  - Right for ordered parameter sweeps and portrait axes; top for compact categorical legends; bottom when the top is busy or the labels are long.
  - Top and bottom frames span exactly the axes-box width, with entries on an equal-width grid read row by row.
  - A right legend keeps its natural height with its top edge flush with the axes box, and splits into columns only when it would exceed the axes-box height.

### Histograms

- If the y-axis mode is unspecified and not clear from context, default to raw `Count` and state the assumption; ask about normalized `Probability Density [1/Unit]` only when normalization materially affects the result.
- The default histogram style is a stepped bin outline with a light fill, meaning the outline follows bin edges. It is not a line connecting bin centers.
- Use marker + errorbar only for special cases such as wide bins, low statistics, or fitted binned data with uncertainty shown for each bin.

## Scientific Report / Slides Style

- When generating scientific slide reports and no output format is specified, ask whether to use PowerPoint, HTML, or Beamer.
- All three formats use the [`yangtaogit/tao-slides`](https://github.com/yangtaogit/tao-slides) templates.
- Before generating, fetch or locate the template and inspect its README, `AGENTS.md`, the files for the chosen format, and build commands.
- Generate content in a copied template or a new report project directory. Do not directly modify the template source unless explicitly requested.
- Figures are vector graphics: SVG in PowerPoint and HTML, PDF in Beamer.
- New scientific figures used in slides should still follow the tao-style scientific plotting rules.

## Academic Documents Style

- When generating an academic document, manuscript, report, note, or handout and no template is specified, ask whether to use the [`yangtaogit/tao-document`](https://github.com/yangtaogit/tao-document) template.
- When this template is used, fetch or locate it before generating and inspect its README, examples, style files, assets, and build commands.
- Generate content in a copied template or a new document project directory. Do not directly modify the template source unless explicitly requested.
- New scientific figures used in documents should still follow the tao-style scientific plotting rules.

## Plotting Examples

### Color System Overview

<img src="example/color_style_overview.svg" alt="tao-style color overview" width="100%">

<table width="100%">
  <tr>
    <td colspan="2">Palette Display</td>
  </tr>
  <tr>
    <td colspan="2"><img src="example/tao_palette.svg" alt="tao palette example" width="100%"></td>
  </tr>
  <tr>
    <td width="50%">Band Curves</td>
    <td>tao Palette Bands</td>
  </tr>
  <tr>
    <td><img src="example/band_curves.svg" alt="Band curves example" height="220"></td>
    <td><img src="example/band_tao_palette.svg" alt="tao palette band example" height="220"></td>
  </tr>
  <tr>
    <td width="50%">2:3 Portrait Curves</td>
    <td>2:3 Portrait Contour</td>
  </tr>
  <tr>
    <td><img src="example/portrait_2_3_curves.svg" alt="2:3 portrait curves example" height="285"></td>
    <td><img src="example/portrait_2_3_contour.svg" alt="2:3 portrait contour example" height="285"></td>
  </tr>
  <tr>
    <td width="50%">3D Surface</td>
    <td>4D Data Color Mapping</td>
  </tr>
  <tr>
    <td><img src="example/surface_3d.svg" alt="3D surface example" height="160"></td>
    <td><img src="example/data_4d.svg" alt="4D data color mapping example" height="160"></td>
  </tr>
  <tr>
    <td width="50%">Hidden-Axis 3D Surface</td>
    <td>Hidden-Axis 4D Data</td>
  </tr>
  <tr>
    <td><img src="example/surface_3d_hidden_axes.svg" alt="Hidden-axis 3D surface example" height="160"></td>
    <td><img src="example/data_4d_hidden_axes.svg" alt="Hidden-axis 4D data example" height="160"></td>
  </tr>
  <tr>
    <td width="50%">XY Data and Linear Fit</td>
    <td>Gaussian Error Bar</td>
  </tr>
  <tr>
    <td><img src="example/xy_linear_fit.svg" alt="XY linear fit example" height="220"></td>
    <td><img src="example/gaussian_errorbar.svg" alt="Gaussian error bar example" height="220"></td>
  </tr>
  <tr>
    <td width="50%">Log Axis</td>
    <td>Many Curves with Automatic Legend Placement</td>
  </tr>
  <tr>
    <td><img src="example/log_axis.svg" alt="Log axis example" height="220"></td>
    <td><img src="example/many_curves_gradient.svg" alt="Many curves gradient example" height="220"></td>
  </tr>
  <tr>
    <td width="50%">Major-Tick Grid</td>
    <td>Log Axis Major-Tick Grid</td>
  </tr>
  <tr>
    <td><img src="example/grid_linear.svg" alt="Major tick grid linear example" height="220"></td>
    <td><img src="example/grid_log_axis.svg" alt="Major tick grid log-axis example" height="220"></td>
  </tr>
  <tr>
    <td width="50%">Multiple Filled Histograms</td>
    <td>Inset Zoom</td>
  </tr>
  <tr>
    <td><img src="example/multiple_histograms.svg" alt="Multiple filled histograms example" height="220"></td>
    <td><img src="example/inset_zoom.svg" alt="Inset zoom example" height="220"></td>
  </tr>
</table>

### Legend Placement

The six examples below were all placed automatically by the Skill using the legend rules above: inside, inside with top headroom, and outside on the top, bottom, and right.

<table width="100%">
  <tr>
    <td width="50%">Inside: ordered sweep with an empty upper-right corner</td>
    <td>Inside: long labels in an empty corner</td>
  </tr>
  <tr>
    <td><img src="example/legend_inside_sweep.svg" alt="Legend inside an empty corner" height="223"></td>
    <td><img src="example/legend_inside_long_labels.svg" alt="Long-label legend inside" height="220"></td>
  </tr>
  <tr>
    <td width="50%">Inside: three curves fill the box; slight top headroom, one centered row</td>
    <td>Outside top: six curves fill the axes box</td>
  </tr>
  <tr>
    <td><img src="example/legend_inside_headroom.svg" alt="Three-entry legend inside with headroom" height="223"></td>
    <td><img src="example/legend_outside_top.svg" alt="Legend outside top" height="261"></td>
  </tr>
  <tr>
    <td width="50%">Outside bottom: a secondary axis occupies the top</td>
    <td>Outside right: portrait ordered sweep, top-aligned</td>
  </tr>
  <tr>
    <td><img src="example/legend_outside_bottom.svg" alt="Legend outside bottom" height="288"></td>
    <td><img src="example/legend_outside_right.svg" alt="Legend outside right" height="316"></td>
  </tr>
</table>

## Installation

Install the Skill as a `tao-style/` folder under the target AI tool's `skills` directory.

Clone the repository:

```bash
git clone https://github.com/yangtaogit/tao-style.git
cd tao-style
```

Install to Codex:

```bash
python3 scripts/install_skill.py --target codex --mode copy --force
```

Install to Claude Code:

```bash
python3 scripts/install_skill.py --target claude-code --mode copy --force
```

Install or update both Codex and Claude Code:

```bash
python3 scripts/install_skill.py --target all --mode copy --force
```

Custom Skill directory: add `--skills-dir /path/to/skills`. Dry run: add `--dry-run`.

Installing the Skill copies the bundled font files but does not install them into the operating system. The Matplotlib helper registers fonts only for the current plotting process; verify it manually with:

```bash
python3 scripts/manage_fonts.py --check
```

## Update

copy install:

```bash
git pull
python3 scripts/install_skill.py --target all --mode copy --force
```

symlink install: update this repository.

## Usage

Explicit call:

```text
Please use $tao-style to generate this scientific figure.
```

Claude Code can call `/tao-style`. If the task involves scientific plotting but does not explicitly call the Skill, the AI should ask whether to apply tao-style.
