# Scientific Plotting

Status: first active Tao Style module.

## Scope

Use this reference for research data plots, figure panels, publication graphics, and exploratory plots that may later become manuscript, report, or presentation figures.

The skill is language-agnostic. Default to Python/Matplotlib when the user has not chosen a stack, because Python is Tao's default environment for plotting and validation and Matplotlib is Tao's default plotting backend. If the user's data, code, or workflow is already in another language or plotting library, apply the same style principles in that stack instead of translating the whole workflow without a reason.

## Contents

- [Backend selection](#backend-selection)
- [Figure principles](#default-scientific-figure-principles)
- [Typography, axes, and 3D](#typography)
- [Colors, markers, histograms, and lines](#color)
- [Legend and layout](#legend)
- [Python starter](#python-starter)
- [Plotly and interactive HTML](plotly.md)
- [Output and QA](#output-defaults)

## Backend Selection

- Python: use Matplotlib by default for static scientific figures; use Seaborn only for statistical plot convenience when it does not obscure control; prefer Plotly for interactive HTML, and respect an explicitly chosen Plotly stack. Read [plotly.md](plotly.md) for its style mapping and export rules.
- R: use ggplot2 themes and scales that mirror the profile.
- MATLAB: set root/default graphics properties or local axes properties.
- Julia: use Makie or Plots themes matching the profile.
- C++: use the plotting framework already present in the project, such as ROOT, matplotlib-cpp, or generated data plus a plotting script.
- LaTeX: use pgfplots/TikZ when the user needs native TeX typography or Beamer integration.

## Default Scientific Figure Principles

- Preserve data honesty: do not smooth, interpolate, remove outliers, change axis scales, or normalize data unless the user requests it or the method is explicit.
- Prefer direct visual comparison over decoration.
- Keep units in axis labels when units are known.
- Use consistent significant figures and tick formatting.
- Make legends, labels, and annotations readable at the final target size, not only on a large preview.
- When no output format is specified, save only one SVG file. Do not also generate PNG, PDF, TIFF, or raster-preview copies.
- Generate another format only when the user explicitly requests it or the target medium requires it.

## Typography

- Use Helvetica as the first-choice English font.
- Load the bundled files under `assets/fonts/helvetica/` only in the current rendering process. For Matplotlib, `matplotlib_rcparams()` registers them automatically through `font_manager.fontManager.addfont`; `python scripts/manage_fonts.py --check` verifies the same process-local path. Do not copy bundled fonts into system or user font directories.
- Use `Arimo`, `Noto Sans`, or `Nimbus Sans` as Helvetica-compatible local preview fallbacks only when the backend cannot load local fonts or the bundled files are unavailable. State the chosen substitution, and prefer a fallback with complete superscript glyphs for log-axis labels.
- Use 宋体 for Chinese text. In code, prefer cross-platform font names in this order: `SimSun`, `Songti SC`, `Noto Serif CJK SC`.
- Keep font selection explicit in plotting code; prefer backend-local font loading over environment-wide installation.
- Make axis labels/titles slightly larger than tick labels. Use axis labels at `9 pt` and tick labels at `8 pt` by default.
- Use Computer Modern as the default math font for real mathematical expressions.
- For ordinary axis labels, tick labels, legends, and annotations, use plain text with the Tao Style font stack instead of Matplotlib mathtext. Avoid `$...$` for simple labels such as `x`, `y`, `y = sin(x)`, or `π/2`, because mathtext uses a separate math font.
- Keep coordinate-axis labels and tick labels in the ordinary text font whenever possible, including log-axis exponents.
- Reserve mathtext or LaTeX rendering for real equations; when using Matplotlib mathtext, set `mathtext.fontset` to `cm`.

## Axis Labels and Units

- Use square brackets for units in axis labels: `Quantity [Unit]`.
- Examples: `Bias Voltage [V]`, `Current [A]`, `Time [s]`, `Temperature [K]`.
- Keep the quantity name in plain text. Use math rendering only for real mathematical symbols or expressions that need it.

## Axis and Tick Style

- Use a boxed axis by default for XY scientific curves: show left, right, top, and bottom spines.
- Use black axis spines, ticks, tick labels and axis titles.
- Use axis line width `0.6`.
- Draw both major and minor ticks inward.
- Show ticks on all four sides of the plotting box when the backend supports it.
- Mirror all ticks in Plotly using `mirror="allticks"`.
- Enable minor ticks for continuous numeric axes unless they make the axis visually crowded.
- Use major tick width `0.6` and major tick length `2.5 pt`.
- Use minor tick width `0.3` and minor tick length `1.5 pt`.
- Do not use grid lines by default. When grid lines are needed, show only major-tick grid lines, using gray dotted lines with color `#9E9E9E`, linestyle `":"`, and linewidth `0.2 pt`; do not show minor-tick grid lines.

## Three-Dimensional Axes

For Plotly, use the native 3D mapping in [plotly.md](plotly.md#native-3d-rendering). Its normal rendering differences from Matplotlib are accepted; Matplotlib-specific frame repairs and padding recipes below do not transfer to Plotly.

- Matplotlib: put the Z axis line, ticks, tick labels and title on the screen-left side by default. `apply_matplotlib_3d_style(..., zaxis_side="left")` selects the side at the current view; set `view_init` first. After changing the view, call `set_matplotlib_3d_zaxis_side(ax, "left")` again before the box-edge and colorbar helpers. Use `zaxis_side="default"` to request native placement, or `"right"` for screen-right.
- Use `save_adaptive_figure` for 3D exports: it includes visible 3D axis titles and offset text in the tight bounds, so the left Z title is not cropped. For direct `fig.savefig`, include those artists with `bbox_extra_artists`. The side helper uses native lower/upper position controls on Matplotlib 3.8+ and per-axis edge ordering on older versions; verify the final view, especially after nonzero roll or changing the vertical axis.
- For 3D scientific plots, show the visible X/Y/Z coordinate box and grid by default, but render the three inner panes transparent so the box reads as a black wireframe rather than shaded panels.
- Use orthographic projection by default, `projection="ortho"`: vertical lines stay vertical on screen and equal heights remain comparable along the depth direction. Perspective tilts the Z axis toward a vanishing point and distorts height comparison.
- Use perspective (`projection="persp"`, optionally with a larger `focal_length` such as 4 to reduce distortion) only when Tao asks for a presentation-style depth effect.
- Make the three 3D panes transparent (`1, 1, 1, 0` in Matplotlib RGBA) and give each pane edge and axis line a black `0.6 pt` stroke, so only the black wireframe box and the grid show, with no shaded backgrounds.
- Matplotlib strokes only the three panes facing the viewer, so the rear vertical edge where the two back panes meet is left unstroked and the wireframe box looks open. Close it with the helper `add_matplotlib_3d_box_edge(ax, fig)`, which draws that edge at the true rendered box bounds so it aligns exactly with the grid box. Do not add other manual frames.
- Show only major-tick grid lines on 3D panes, using gray dotted lines with color `#9E9E9E` (`0.62, 0.62, 0.62, 1.0`), linestyle `":"`, and linewidth `0.2 pt`.
- Use inward ticks. In Matplotlib 3D, set `inward_factor=0.0` and `outward_factor=0.2` for the current Tao Style visual direction.
- Reclaim 3D space in layers rather than with aggressive negative padding: first enlarge the axes rectangle with `apply_matplotlib_3d_style(..., zoom=1.2)` (it enlarges the axes rectangle about its center, not `set_box_aspect(zoom=)`) and rely on content-adaptive cropping to remove outer whitespace; then limit each axis to about five major ticks and shorten tick text with unit scaling, putting the scale in the axis label, such as `Time [μs]`; finally close the remaining gap with mild `tick_pad=-1.5` and `labelpad=-3.0`. Do not use `set_box_aspect(zoom=)` for compactness: it decouples the data coordinate system from the pane rendering, which makes the manually drawn rear box edge miss the grid box.
- Give the Z axis title a tighter pad than X/Y: Matplotlib offsets each axis title from the outer edge of its tick labels, and Z tick numbers are horizontal text whose width sets that edge, so a uniform labelpad leaves the Z title visually far from its numbers. Use `zlabelpad=-6.0` as the starting value, and keep Z tick text short via unit scaling.
- Treat `zoom` and the pad values as starting values and verify them at the final view angle, because negative pads depend on the view angle and tick-label length.
- Matplotlib centers each 3D axis title on its axis, so with a negative labelpad a tick label near the middle of the axis can touch the title (an `X` beside `0.0` reads like a superscript). `save_adaptive_figure` and `add_matplotlib_3d_colorbar` push such a title outward until it clears its tick labels by `3 pt`, leaving titles that already clear untouched; before a direct `fig.savefig`, call `separate_matplotlib_3d_axis_titles(ax)` yourself.
- Apply Tao Style typography to 3D axes: ordinary text font, axis labels at `9 pt`, tick labels at `8 pt`, and Computer Modern only for real mathematical expressions.
- Use plain `X`, `Y`, and `Z` labels unless Tao specifies physical quantities and units. When units are known, keep the same square-bracket format as 2D axes, such as `X Position [mm]`.
- For 3D scalar fields, surfaces, or 4D data shown as spatial coordinates plus a value, encode the value with the preferred gradients and place the colorbar outside the right side of the axes.
- Position 3D colorbars from the axes' tight bounding box, not the axes rectangle: Matplotlib draws 3D tick and axis labels outside the axes rectangle, so `fig.colorbar(pad=...)` can overlap them. Use the helper `add_matplotlib_3d_colorbar(fig, ax, mappable)`, which measures the label extent, uses a larger default gap (`pad=0.28 in`) than 2D colorbars, keeps a compact `shrink=0.50` so the bar does not tower over the box, and expands the canvas to the right when needed. Add the colorbar only after the content, style, view angle, and box aspect are final.
- 3D figures are not constrained by the single-panel 2D XY axes-box rule; choose the canvas, view angle, and colorbar placement so the full 3D coordinate box and data remain readable.
- Equal-unit 3D plots are an exception to the default box: when X, Y, and Z all represent comparable physical lengths, positions, spatial coordinates, or geometry dimensions that require true scale, set the 3D box aspect from the displayed data ranges so one data unit has equal visual length on all three axes. In Matplotlib use `ax.set_box_aspect((x_range, y_range, z_range))` or the helper `set_equal_xyz_box_aspect`, after setting the displayed limits. Keep `set_equal_xyz_box_aspect(..., zoom=1.0)` so it only fixes the ratio; reclaim whitespace through the axes-rectangle enlargement in `apply_matplotlib_3d_style` so the rear box edge stays aligned.
- If the equal-unit range ratio is extreme and the box becomes hard to read, ask Tao whether to crop the displayed range or fall back to the default box, and state the deviation.
- Hidden-axis 3D/4D figures are optional and must be used only when Tao explicitly asks to hide coordinates, remove the 3D coordinate box, or emphasize the data body over coordinate reading. The default 3D style remains the visible Matplotlib 3D coordinate box.
- For hidden-axis 3D/4D figures, hide the main X/Y/Z axes, tick marks, tick labels, axis titles, pane backgrounds, and grid lines. Keep the data body complete and uncropped.
- Add a compact in-figure `XYZ` direction marker in a natural empty area, usually the lower-left region. Use the same `elev` and `azim` as the main 3D view. Keep the marker small, about `12.5%` of the figure width/height, with arrow length about `0.78`, line width `0.8 pt`, and `XYZ` label size `6.5 pt` as starting values.
- For hidden-axis scalar fields or 4D data, keep the colorbar when color encodes value. Place it inside the figure in a natural right-side empty area when possible, with a black `0.6 pt` outline and Tao Style typography. The colorbar and `XYZ` marker must not cover the data body.
- Hidden-axis 3D/4D figures should use content-adaptive cropping by default, including the data body, in-figure colorbar, and in-figure `XYZ` marker, with a small safety margin such as `pad_inches=0.02-0.04`. If Tao asks for a fixed ratio, add padding after the content crop rather than cropping or compressing the data.

## Log Axes

- For base-10 log axes, format major tick labels visually as `10^{n}` rather than `1eN` or plain exponent notation.
- In Matplotlib, prefer plain-text Unicode superscripts such as `10⁻⁶` instead of mathtext labels such as `$10^{-6}$`, because Unicode text preserves the ordinary axis font while still showing a true superscript.
- If the active Helvetica-compatible font lacks superscript glyphs, switch to a plain sans fallback with complete superscript coverage rather than using mathtext.
- Avoid `LogFormatterMathtext` for Tao Style axes unless the user explicitly wants mathematical fonts on ticks.
- Keep minor ticks visible on log axes unless they overcrowd the plot.

## Color

Use the palette values in [style-profile.md](style-profile.md#color) as the single source of truth. Decide the encoding before plotting:

1. Honor an explicit user mapping or an established mapping for the same datasets first.
2. Inspect labels, metadata, and the experimental design. Independent materials, algorithms, or sample identities are categories. Measurements varying one shared parameter (temperature, time, concentration, bias voltage, etc.) or explicitly ordered levels form an ordered family. A numeric ID, shared X axis, similar curve shape, or correlation alone is not evidence of an ordered family. The response need not be monotonic for the parameter order to be meaningful.
3. For independent categories, use `series_colors(n)` for one to three groups: blue; blue/gray; blue/gray/black. For four to nine groups use `categorical_palette("tao")[:n]` with categorical line styles. Beyond that, prefer panels or another explicit category encoding rather than silently repeating colors or inventing a gradient. Count data groups, not auxiliary fit, band, or error-bar artists.
4. For an ordered family with at least two distinct parameter values, use the full `tao` gradient by default even for only two or three curves: low-to-high parameter values follow deep blue → cyan → green → yellow → orange → red. Do not replace it with a light-to-dark blue gradient; `tao-blue` and `tao-gray` are optional alternatives. Keep all curves solid. Gradient reds encode high parameter values, not emphasis; muted red `#B04A4A` remains reserved for explicit emphasis.
5. When the relationship is unspecified, fall back to categories. Ask a concise question only if the ambiguity would materially change the scientific interpretation. Do not compute a correlation test to choose a palette.

For an ordered family:

- Map actual parameter values linearly to the gradient by default, keeping colors aligned with their input datasets. Do not assign equal color steps to unequal numeric intervals. Equal values share a color; with one distinct value and no wider shared range, use one color (the low blue endpoint for default tao; the dark endpoint for single-hue alternatives) and omit a continuous colorbar.
- For known ordinal labels such as low/medium/high, use explicit ranks and a labeled discrete legend. Do not invent numerical distances or a quantitative colorbar. Use a logarithmic color normalization only when explicitly requested or scientifically justified and disclosed.
- Preserve the same parameter range, normalization, and colormap across comparable panels; do not independently rescale subsets. Missing or invalid parameter values must be resolved or visibly distinguished, never assigned fabricated ranks.
- Sample the full `tao` interval `0.0–1.0` by default; do not discard its blue end using a single-hue contrast preset. Check yellow/cyan curve contrast on white at final size, using labels or panels where needed without silently changing the parameter mapping. Optional single-hue gradients start at `0.4` to avoid their near-white end; scalar-field/heatmap gradients may still use the full range. The tao gradient is not monotonic in lightness, so do not claim it preserves parameter order in grayscale.
- For a few curves, prefer a legend sorted by parameter value with the quantity and units. For many curves, a labeled colorbar may be clearer; it must use exactly the same normalization and sampled colormap as the curves. Close parameter values can have similar colors: use labels, panels, or a legend rather than distorting the numeric mapping.
- If both category and parameter vary, prefer separate panels per category with a shared parameter scale. Do not flatten unrelated categories into one gradient. Corresponding fits, uncertainty bands, and data reuse the dataset color.

Keep colorbars outside the right side of the axes with a vertical layout and black outline matching the axes box. Preserve the fixed axes-box size and expand the canvas for the colorbar.

## Markers and Error Bars

- Use relatively small markers by default for binned or dense scientific data.
- For dense 2D XY data, prefer line-only rendering and omit markers to avoid visual clutter from overcrowded points.
- Start with Matplotlib marker size `3.2 pt` and marker edge width `0.7 pt`.
- Increase marker size only when the figure is sparse or the output medium needs larger symbols.
- For marker-only errorbar plots, keep error bar lines visually lighter than the data markers.
- Start with errorbar line width `0.6 pt` and cap size `1.6 pt`.

## Histograms

- If the y-axis mode is unspecified and not clear from context, default to raw `Count` and state the assumption; ask only when normalization materially affects the result, such as comparing datasets with different sample sizes.
- Use `Count` for raw bin counts. Label the y axis `Count`.
- Use `Probability Density [1/Unit]` when Tao asks for normalized histograms. The unit should be the inverse of the x-axis unit, for example `Probability Density [1/mm]`.
- In Matplotlib, use `density=True` for `Probability Density [1/Unit]`.
- Do not use bin probability (`bin count / total sample count`) unless Tao explicitly asks for probability per bin.
- Render ordinary histograms as a stepped bin outline with a light fill color by default. This means tracing the outer edges of the histogram bins, not drawing a line through bin centers.
- In Matplotlib, use `histtype="stepfilled"` for the fill and, when a crisp boundary is needed, overlay `histtype="step"` with the same bin edges.
- Do not represent a default histogram as a connected line plot of bin-center values. Use marker + errorbar plots only for special binned-data cases.
- Use marker + errorbar histogram-style points only for special cases, such as large bin widths, low statistics, or when the binned data need to be fitted and the per-bin uncertainty should be visible.

## Lines and Fits

- Use line width `1.0 pt` for ordinary continuous curves and fitted curves by default.
- Use line-only rendering for dense 2D data unless the user explicitly wants markers or the markers carry additional meaning.
- When multiple ordinary curves or fitted curves appear in the same plot with categorical colors, distinguish them with both color and line style. Use solid, dashed, dotted, then dash-dot as the default line-style sequence.
- When curves use a gradient color scheme, keep all curves solid so the gradient order remains visually clear.
- Use the same color for a fitted curve and its corresponding data markers/error bars unless another mapping is specified.
- Keep fitted curves visually secondary to the data points when judging fit quality; adjust line width or opacity if the fit overpowers markers/error bars.

## Legend

Everything in this section is Tao's preferred starting point, not a fixed rule. Apply it first (the helper does), then look at the rendered figure. If another choice is clearly better looking, adjust: another outside side, inside instead of outside or the reverse, another position, column count, or clearance. Use the helper's `side=`, `outside=`, `loc=`, `headroom=` or `clearance=` for this. Keep the frame, font and alignment conventions when adjusting. Mention a notable override in one line.

Decide inside vs outside from the empty space in the axes box, not from the number of entries. For legends with four or more entries, never widen axis limits, shrink the axes box, or move data only to make room for a legend. Legends with at most three entries follow the short-legend rule below.

- Inside: if an empty region of the axes box holds the whole legend, place it there without a border. Every visible entry (handle plus text) keeps at least `0.03 in` from any data: lines, markers, fills, error bars, images and annotations. Use 1–3 columns, keep the legend box within 40% of the axes-box area, and prefer the roomiest slot, then the slot nearest an axes corner, then fewer columns. This applies to any entry count of four or more: a legend with many entries may sit inside a large empty corner.
- Short legends (at most three entries) prefer the inside, because an outside frame is usually heavier than the legend itself. This is a preference, not a requirement: appearance comes first.
  - Keep at least `0.09 in` between every entry and the data.
  - Use one of two layouts: one row centered horizontally, or one column top-aligned with the axes box. The column may sit anywhere along the top edge: in a corner when it is free, otherwise in the free stretch between data, centered there (for example in the middle when data rise on both sides). Never a partial grid such as two entries over one. If one row is too wide with Matplotlib's `2 em` column spacing, try `1 em` before giving up the row.
  - If no such slot is free, add headroom: extend the y limits by the smallest amount that frees a slot, at most 30% of the y span, then snap the new limit outward to the next minor or major tick so the box edge sits on a tick. Extend the top; extend the bottom for a centered row only when that needs clearly less and the lower limit is not a linear zero baseline. In the headroom case prefer the centered row, which needs the least room. Linear and log axes only; never extend shared y axes.
  - Keep limits that carry meaning, such as a 0–1 probability or a fixed comparison range, with `headroom=False`.
  - Go outside, as one row or one column, when no slot fits within the 30% cap, typically because the labels are very long. Also go outside (`outside=True`) when the inside result would look worse than an outside legend: for example, long labels that form a wide block over the data, or a headroom band that leaves the plot top-heavy. Check the rendered figure and judge by appearance.
- Outside: when no such region exists, place the legend outside the axes box in a white frame with rounded corners (Matplotlib's default legend radius, `0.2 em`) and the axis-box stroke: black, `0.6 pt`.
- Outside side:
  - Right: ordered parameter sweeps and portrait axes, unless the right legend would be wider than 80% of the axes width. Also categorical legends that need three or more rows across the axes width but stay within 50% of the axes width on the right.
  - Top: categorical legends that fit the axes width in one or two rows, when the space above the axes is free.
  - Bottom: the top case when the top is busy (title, secondary top axis, top tick labels, a panel above), and legends whose right placement would be too wide, such as long labels.
  - Skip a side occupied by a colorbar or a neighboring panel.
- Outside frame alignment:
  - Top and bottom frames span exactly the axes-box width. Entries sit on an equal-width grid read left to right by row, with as many columns as fit and balanced rows. Keep `0.08 in` from the x title or the top-axis labels.
  - A right frame keeps its natural height with its top edge flush with the axes-box top, `0.06 in` right of the axes box or its right-side labels. Use one column read top to bottom; split into evenly filled columns only when the natural height would exceed the axes-box height.
- Legend title: inside and outside alike. In an outside frame it sits centred on its own row above the entries, in the legend font size, and the frame widens to fit it.
- Multi-panel figures: the helper decides per axes; for one shared legend across panels, choose its position manually with the same frame rules.

## Axes Box Size and Aspect Ratio

- For a single-plot scientific figure, fix the physical size of the axes box, meaning the black XY plotting frame, rather than fixing the whole output canvas.
- Use `2.0 in` as the default reference size when Tao does not specify the target medium.
- Use `3:2` as the default axes-box width:height ratio, so the default axes box is `3.0 in x 2.0 in`.
- For landscape and square single-plot ratios, keep the axes-box height fixed at `2.0 in`: `1:1 = 2.0 in x 2.0 in`, `3:2 = 3.0 in x 2.0 in`, and `5:3 = 3.33 in x 2.0 in`.
- For portrait ratios, treat them as rotated forms of the landscape sizes and keep the axes-box width fixed at `2.0 in`: `2:3 = 2.0 in x 3.0 in` and `3:5 = 2.0 in x 3.33 in`.
- Keep `1:1`, `3:2`, `5:3`, `2:3`, and `3:5` as the common axes-box ratio options when Tao asks to choose or compare.
- Equal-unit XY plots are an exception to the default single-plot ratios. Use this when X and Y both represent comparable physical lengths, positions, spatial coordinates, map coordinates, device geometry, or other quantities where one X unit and one Y unit should have the same visual length.
- For equal-unit XY plots, fix the X-axis box width at `3.0 in` by default and compute the Y-axis box height from the displayed data range: `Y box height = 3.0 in * (Y range / X range)`. Use equal data aspect, such as Matplotlib `ax.set_aspect("equal", adjustable="box")`.
- Equal-unit XY plots are not constrained by `1:1`, `3:2`, `5:3`, `2:3`, or `3:5` default ratios. The exported canvas still adapts to all visible titles, labels, legends, colorbars, and annotations. If the resulting height is extreme, ask Tao whether to change the fixed X width or crop/limit the displayed data range.
- Do not fix the exported canvas height or width by default. After fixing the axes-box size, let the exported canvas adapt to all visible content, including titles, tick labels, axis labels, legends, colorbars, and annotations.
- Use content-adaptive cropping with a small safety margin, such as `pad_inches=0.02-0.04`. Never crop text, legends, colorbars, annotations, or tick labels to preserve a canvas edge.
- Outside elements must not change the final physical size of the XY plotting frame. They should expand the surrounding canvas instead of moving or resizing the axes box.
- Treat the ratio as the plotting-frame width:height ratio, not as an equal data-unit aspect constraint.
- Multi-panel canvases are not constrained by the single-plot ratio rule. Choose the canvas size and panel axes-box sizes based on the number of panels, shared axes, label space, legend placement, and the data relationship.
- If the target medium has a known final figure width, such as a journal column, slide placeholder, poster panel, or report layout, confirm or infer that target width first and choose the axes-box size and surrounding canvas so the figure is not heavily scaled later.

## Python Starter

When using Matplotlib, resolve the skill root from the loaded `SKILL.md`, put its `scripts/` directory (not the skill root itself) first on the module search path, and import `apply_tao_style` directly. Do not import it as `scripts.apply_tao_style`: a `scripts` package in the user's project takes precedence and the import fails. Do not assume the user's project has the skill root as its working directory. If direct import is unsuitable, run the CLI with the resolved absolute script path.

The bundled Matplotlib save helpers append `.svg` when a path has no suffix and no explicit `format` argument, even if `matplotlib_rcparams()` was not applied. A supplied suffix or explicit format remains authoritative.

```python
import sys

sys.path.insert(0, "<skill-root>/scripts")  # the resolved absolute path

from apply_tao_style import (
    axes_box_size,
    matplotlib_rcparams,
    save_adaptive_figure,
    set_fixed_axes_box,
    set_equal_xy_axes_box,
)

plt.rcParams.update(matplotlib_rcparams())
aspect = "3:2"
fig, ax = plt.subplots(figsize=axes_box_size(aspect))
# After plotting labels/legends and before saving:
set_fixed_axes_box(fig, ax, aspect=aspect)
save_adaptive_figure(fig, "figure.svg")
```

The fixed `prop_cycle` is only a categorical fallback; it cannot infer data semantics. Choose the encoding explicitly after the decision above:

```python
from apply_tao_style import series_colors, ordered_series_colors

colors = series_colors(2)  # independent samples: blue, gray
temperatures = [300, 100, 150]  # K; order in the input need not be sorted
colors = ordered_series_colors(temperatures)  # numeric value, not list position
```

`ordered_series_colors` returns RGBA colors in input order and defaults to `name="tao"` with the full `0.0–1.0` interval. It accepts shared `vmin/vmax` and gradient `start/stop`; omitted `start` resolves to `0.0` for tao and `0.4` for optional single-hue gradients, with `stop=1.0`. It rejects empty/nonfinite values and values outside the specified range instead of silently clipping. It does not guess which datasets are related. For ordinal levels, pass known ranks instead of arbitrary IDs.

When a quantitative colorbar is needed, reuse the same mapping. Omit it only when the full shared parameter range is degenerate, not merely because one panel contains a single value:

```python
from matplotlib.cm import ScalarMappable
from matplotlib.colors import Normalize
from apply_tao_style import matplotlib_colormap

lo, hi = 100, 300  # shared parameter range across panels, in K
colors = ordered_series_colors(temperatures, vmin=lo, vmax=hi)
mappable = ScalarMappable(norm=Normalize(lo, hi),
                          cmap=matplotlib_colormap("tao"))
# After fixing the axes box, pass mappable to add_matplotlib_colorbar.
```

For equal-unit XY plots such as spatial coordinates or geometry, fix the X-axis box width and let the Y-axis height follow the data range:

```python
from apply_tao_style import set_equal_xy_axes_box, save_adaptive_figure

# After setting x/y limits for physical coordinates:
set_equal_xy_axes_box(fig, ax, xlim=(0, 10), ylim=(0, 5))
save_adaptive_figure(fig, "equal_xy_figure.svg")
```

For legends, use the helper when available. Call it after the data, limits and labels are final; if `set_fixed_axes_box` or `add_matplotlib_colorbar` runs afterwards, the legend is laid out again automatically:

```python
from apply_tao_style import apply_matplotlib_legend

apply_matplotlib_legend(ax)                # inside if empty space fits, else outside
apply_matplotlib_legend(ax, headroom=False) # short legend: keep the y limits as set
apply_matplotlib_legend(ax, ordered=True)  # parameter sweep: outside prefers the right
apply_matplotlib_legend(ax, side="bottom") # force an outside side
apply_matplotlib_legend(ax, outside=False, loc="upper right")  # explicit inside position
apply_matplotlib_legend(ax, title="Segment")                    # titled legend, inside or outside
apply_matplotlib_legend(ax, handles=[Patch(color=c, label="Compton")])  # proxy entries, as in ax.legend
```

`handles` and `labels` choose the entries as in `ax.legend` and `title` / `title_fontsize` add a title, for inside and outside legends; other keyword arguments apply to inside legends only (outside legends warn and ignore them).

For base-10 log axes, use the helper formatter when available:

```python
from apply_tao_style import apply_matplotlib_log10_axis

apply_matplotlib_log10_axis(ax, axis="y")
```

This helper formats major log tick labels as ordinary text with Unicode superscripts, preserving the same font family as other axis tick labels.

For right-side colorbars, set the fixed axes box first, then add the colorbar with the helper so the adaptive canvas can include it without changing the axes-box size:

```python
from apply_tao_style import add_matplotlib_colorbar

set_fixed_axes_box(fig, ax, aspect=aspect)
cbar = add_matplotlib_colorbar(fig, ax, image, pad=0.12, width=0.08)
cbar.set_label("Signal [Unit]")
save_adaptive_figure(fig, "figure.svg")
```

For gradient colormaps, build them with the helper. Use an explicit `"tao"` for ordered parameter sweeps; the general colormap helper retains its `"tao-blue"` default for existing scalar-field code:

```python
from apply_tao_style import matplotlib_colormap

cmap = matplotlib_colormap("tao")  # ordered sweeps; single-hue alternatives remain available
```

For histograms, determine the y-axis mode (default `count` when unspecified and clear from context), then use the helper when available:

```python
from apply_tao_style import plot_matplotlib_histogram

mode = "count"  # default; use "probability_density" when Tao asks for normalized histograms
plot_matplotlib_histogram(ax, data, bins, mode, unit="mm", color="#2A2F80", label="Sample")
```

This helper draws the histogram as bin-edge steps with light fill; it does not connect bin centers.

For Matplotlib 3D axes, apply Tao typography with the helper (transparent panes plus a black wireframe box), then close the rear box edge that Matplotlib leaves unstroked:

```python
from apply_tao_style import apply_matplotlib_3d_style, add_matplotlib_3d_box_edge

ax = fig.add_subplot(111, projection="3d")
apply_matplotlib_3d_style(ax, xlabel="X", ylabel="Y", zlabel="Z")  # zoom=1.2 enlarges the axes rectangle
add_matplotlib_3d_box_edge(ax, fig)  # after view angle and box aspect are final
```

For 3D colorbars, add them last, after the content, style, view angle, box aspect, and box edge are final, so the label extent is known:

```python
from apply_tao_style import add_matplotlib_3d_colorbar

cbar = add_matplotlib_3d_colorbar(fig, ax, surface)  # default pad=0.28 in
cbar.set_label("Signal [Unit]")
```

For equal-unit 3D data such as spatial coordinates, trajectories, or device geometry, set the box aspect from the displayed ranges after applying the style and setting limits, keeping `zoom=1.0` so only the ratio is fixed:

```python
from apply_tao_style import set_equal_xyz_box_aspect

apply_matplotlib_3d_style(ax, xlabel="X [mm]", ylabel="Y [mm]", zlabel="Z [mm]")
set_equal_xyz_box_aspect(ax, xlim=(0, 40), ylim=(0, 20), zlim=(0, 10), zoom=1.0)
add_matplotlib_3d_box_edge(ax, fig)
```

If the skill is installed but the script path is not directly importable, copy the relevant rcParams values or generate them from:

```bash
python <skill-root>/scripts/apply_tao_style.py --aspect 3:2 --format json
```

For Plotly, start with the helper when available, then apply the missing settings in [plotly.md](plotly.md). This helper alone does not implement the full Plotly profile:

```python
from apply_tao_style import apply_plotly_style

fig = apply_plotly_style(fig)
```

Or inspect the Plotly axis/layout dictionary:

```bash
python <skill-root>/scripts/apply_tao_style.py --target plotly --aspect 3:2 --format json
```

## Output Defaults

Interactive HTML requests follow [plotly.md](plotly.md#compact-offline-html-export), including shared Plotly JS and font CSS. The static defaults below apply when interactive output is not requested.

- Default: save one SVG file only. Do not create an additional raster preview or PDF unless requested.
- Default SVG export should be font-stable across viewing environments: convert text to paths using Matplotlib `svg.fonttype = "path"`.
- When raster output is explicitly requested, use PNG or TIFF at the requested resolution, or `300 DPI` when no resolution is given.
- When PDF is explicitly requested, embed fonts using Matplotlib `pdf.fonttype = 42` and keep `pdf.use14corefonts = False`.
- Keep editable text in SVG/PDF only when the user explicitly needs text editing and the target machine or editor has the required fonts available.

## Figure QA Checklist

- Axis labels include names and units when known.
- Tick labels are readable and not overcrowded.
- Legend does not cover important data.
- Colors remain distinguishable in grayscale or for common color-vision deficiencies.
- Color encodes category or a documented ordered parameter correctly; gradients follow actual values, comparable panels share a scale, and pale curves remain visible.
- Multi-panel figures align axes, labels, and panel spacing.
- Exported files do not clip titles, labels, legends, or annotations.
- Final file format matches the user's target use: notebook, manuscript, slide, report, or web.

## Open Preferences

- TODO: Confirm Tao's default journal and slide figure sizes.
- TODO: Confirm a diverging colormap for signed data.
- Confirmed: major tick length `2.5 pt`, minor tick length `1.5 pt`.
- Confirmed: 3D boxed style uses transparent panes with a black wireframe box, `add_matplotlib_3d_box_edge` for the rear edge, and axes-rectangle enlargement (`zoom=1.2`) rather than `set_box_aspect(zoom=)`.
