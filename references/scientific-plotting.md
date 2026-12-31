# Scientific Plotting

Use this reference for research data plots, figure panels, publication graphics, and exploratory plots that may later become manuscript, report, or presentation figures. The palette and fonts come from [style-profile.md](style-profile.md). For implementation, read [matplotlib.md](matplotlib.md) for Python/Matplotlib, whose bundled helper implements these rules, or [plotly.md](plotly.md) for Plotly and interactive HTML.

## Contents

- [Backend selection](#backend-selection)
- [Figure principles](#figure-principles)
- [Typography and units](#typography-and-units)
- [Axes and ticks](#axes-and-ticks)
- [Color](#color)
- [Lines, markers, and error bars](#lines-markers-and-error-bars)
- [Histograms](#histograms)
- [Legend](#legend)
- [Axes box, canvas, and colorbars](#axes-box-canvas-and-colorbars)
- [Three-dimensional plots](#three-dimensional-plots)
- [Output defaults](#output-defaults)
- [Figure QA checklist](#figure-qa-checklist)

## Backend Selection

The rules are language-agnostic. Default to Python/Matplotlib when the user has not chosen a stack, because Python is Tao's default environment for plotting and validation and Matplotlib is Tao's default plotting backend. If the user's data, code, or workflow is already in another language or plotting library, apply the same rules in that stack instead of translating the whole workflow without a reason.

- Python: Matplotlib for static scientific figures ([matplotlib.md](matplotlib.md)); Seaborn only for statistical plot convenience when it does not obscure control; Plotly for interactive HTML or when explicitly chosen ([plotly.md](plotly.md)).
- R: ggplot2 themes and scales that mirror the profile.
- MATLAB: root/default graphics properties or local axes properties.
- Julia: Makie or Plots themes matching the profile.
- C++: the plotting framework already present in the project, such as ROOT, matplotlib-cpp, or generated data plus a plotting script.
- LaTeX: pgfplots/TikZ when the user needs native TeX typography or Beamer integration.

## Figure Principles

- Preserve data honesty: do not smooth, interpolate, remove outliers, change axis scales, or normalize data unless the user requests it or the method is explicit.
- Show uncertainty (error bars, confidence intervals, or shaded bands) when it is part of the data and improves interpretation.
- Prefer direct visual comparison over decoration.
- Use consistent significant figures and tick formatting.
- Make legends, labels, and annotations readable at the final target size, not only on a large preview.
- Keep annotations close to the data they describe, without covering important points.

## Typography and Units

- Fonts follow [style-profile.md](style-profile.md#typography): Helvetica, 宋体 for Chinese, and Computer Modern for real mathematical expressions.
- Sizes: axis labels `9 pt`, tick labels `8 pt`, legends `8 pt`; start annotations at `8 pt` and verify readability at the final figure size. Axis labels stay slightly larger than tick labels.
- Titles are not required by default; when used, keep them compact and visually consistent with the axis-label scale.
- Use plain text in the ordinary font for axis labels, tick labels (including log-axis exponents), legends, and annotations. Avoid math rendering such as Matplotlib mathtext `$...$` for simple labels like `x`, `y`, `y = sin(x)`, or `π/2`, because it switches to a separate math font. Reserve math rendering for real equations, in Computer Modern.
- Put units in square brackets: `Quantity [Unit]`, for example `Bias Voltage [V]`, `Current [A]`, `Time [s]`, `Temperature [K]`. Keep the quantity name in plain text and include the unit whenever it is known.

## Axes and Ticks

- Box XY scientific plots by default: show left, right, top, and bottom spines. Spines, ticks, tick labels, and axis titles are black; axis line width is `0.6 pt`.
- Draw major and minor ticks inward, on all four sides of the plotting box when the backend supports it.
- Enable minor ticks for continuous numeric axes unless they make the axis visually crowded.
- Major ticks: width `0.6`, length `2.5 pt`. Minor ticks: width `0.3`, length `1.5 pt`.
- No grid lines by default. When grid lines are needed, show only major-tick grid lines: gray `#9E9E9E`, dotted `":"`, linewidth `0.2 pt`; never minor-tick grid lines.
- Base-10 log axes: format major tick labels visually as `10^{n}`, not `1eN` or plain exponent notation, written as ordinary text with Unicode superscripts such as `10⁻⁶` so the axis font is kept. If the active Helvetica-compatible font lacks superscript glyphs, switch to a plain sans fallback with complete superscript coverage rather than math rendering. Keep minor ticks visible unless they overcrowd the plot.
- A log axis always shows at least two numbers. With fewer than two decades in view, also label multiples such as `2×10⁻³` and `5×10⁻³`. When all decades would crowd the axis, label every second or further one and mark the rest with minor ticks.

## Color

Palette and gradient values live in [style-profile.md](style-profile.md#color). Decide the encoding before plotting:

1. Honor an explicit user mapping or an established mapping for the same datasets first.
2. Inspect labels, metadata, and the experimental design. Independent materials, algorithms, or sample identities are categories. Measurements varying one shared parameter (temperature, time, concentration, bias voltage, etc.) or explicitly ordered levels form an ordered family. A numeric ID, shared X axis, similar curve shape, correlation, or a large series count alone is not evidence of an ordered family. The response need not be monotonic for the parameter order to be meaningful.
3. Independent categories: one to three groups use the per-count series colors (blue; blue/gray; blue/gray/black). Four to nine groups use the tao palette in order as discrete colors, not as a continuous scale, with categorical line styles. Beyond that, prefer panels or another explicit category encoding rather than silently repeating colors or inventing a gradient. Count data groups, not auxiliary fit, band, or error-bar artists.
4. An ordered family with at least two distinct parameter values uses the full `tao` gradient by default, even for only two or three curves: low-to-high parameter values follow deep blue → cyan → green → yellow → orange → red. Do not replace it with a light-to-dark blue gradient; `tao-blue` and `tao-gray` are optional alternatives. Keep all curves solid. Gradient reds encode high parameter values, not emphasis; muted red `#B04A4A` remains reserved for explicit emphasis.
5. When the relationship is unknown, fall back to categories. Ask a concise question only if the ambiguity would materially change the scientific interpretation. Do not compute a correlation test to choose a palette.

For an ordered family:

- Map actual parameter values linearly to the gradient, not input order or equally spaced ranks, keeping colors aligned with their input datasets. Do not assign equal color steps to unequal numeric intervals. Equal values share a color; with one distinct value and no wider shared range, use one color (the low blue endpoint for default tao; the dark endpoint for single-hue alternatives) and omit a continuous colorbar.
- For known ordinal labels such as low/medium/high, use explicit ranks and a labeled discrete legend. Do not invent numerical distances or a quantitative colorbar. Use a logarithmic color normalization only when explicitly requested or scientifically justified and disclosed.
- Preserve the same parameter range, normalization, and colormap across comparable panels; do not independently rescale subsets. Missing or invalid parameter values must be resolved or visibly distinguished, never assigned fabricated ranks.
- Sample the full `tao` interval `0.0–1.0` by default; do not discard its blue end using a single-hue contrast preset. Check yellow/cyan curve contrast on white at final size, using labels or panels where needed without silently changing the parameter mapping. Optional single-hue gradients start at `0.4` for thin curves on white, to avoid their near-white end. The tao gradient is not monotonic in lightness, so do not claim it preserves parameter order in grayscale.
- For a few curves, prefer a legend sorted by parameter value with the quantity and units. For many curves, a labeled colorbar may be clearer; it must use exactly the same normalization and sampled colormap as the curves. Close parameter values can have similar colors: use labels, panels, or a legend rather than distorting the numeric mapping.
- If both category and parameter vary, prefer separate panels per category with a shared parameter scale. Do not flatten unrelated categories into one gradient. Corresponding fits, uncertainty bands, and data reuse the dataset color.

Sequential scalar fields and heatmaps may use the full `tao-blue` or `tao-gray` gradient, near-white end included; a colorbar for a parameter sweep must match the curves' tao mapping.

## Lines, Markers, and Error Bars

- Ordinary continuous curves and fitted curves: line width `1.0 pt`.
- Dense 2D XY data: line-only rendering without markers, unless the user explicitly wants markers or the markers carry additional meaning.
- Several ordinary or fitted curves with categorical colors are distinguished by both color and line style, in the order solid, dashed, dotted, dash-dot. Curves with a gradient color scheme all stay solid so the gradient order remains clear.
- A fitted curve uses the color of its data markers/error bars unless another mapping is specified, and stays visually secondary to the data when fit quality is judged; reduce its width or opacity if it overpowers the markers or error bars.
- Markers: relatively small by default for binned or dense data, starting at size `3.2 pt` with edge width `0.7 pt`. Increase the size only when the figure is sparse or the output medium needs larger symbols.
- Error bars: line width `0.6 pt`, cap size `1.6 pt`. In marker-only errorbar plots, keep error bar lines visually lighter than the data markers.

## Histograms

- If the y-axis mode is unspecified and not clear from context, default to raw `Count` and state the assumption; ask only when normalization materially affects the result, such as comparing datasets with different sample sizes.
- Raw bin counts: label the y axis `Count`.
- Normalized histograms, when Tao asks for them: `Probability Density [1/Unit]`, with the inverse of the x-axis unit, for example `Probability Density [1/mm]`. Do not use bin probability (`bin count / total sample count`) unless Tao explicitly asks for probability per bin.
- Draw ordinary histograms as a stepped outline along the bin edges with a light fill color, never as a connected line through bin centers.
- Use marker + errorbar histogram-style points only for special binned-data cases: large bin widths, low statistics, or binned data that are fitted and need visible per-bin uncertainty.

## Legend

Everything in this section is Tao's preferred starting point, not a fixed rule. Apply it first, then look at the rendered figure. If another choice is clearly better looking, adjust it: another outside side, inside instead of outside or the reverse, another position, column count, or clearance. Keep the frame, font, and alignment conventions when adjusting, and mention a notable override in one line.

Decide inside vs outside from the empty space in the axes box, not from the number of entries. For legends with four or more entries, never widen axis limits, shrink the axes box, or move data only to make room for a legend.

- Inside: if an empty region of the axes box holds the whole legend, place it there without a border. Every visible entry (handle plus text) keeps at least `0.03 in` from any data: lines, markers, fills, error bars, images, and annotations. Use 1–3 columns, keep the legend box within 40% of the axes-box area, and prefer the roomiest slot, then the slot nearest an axes corner, then fewer columns. A legend with many entries may sit inside a large empty corner.
- Short legends (at most three entries) prefer the inside, because an outside frame is usually heavier than the legend itself. This is a preference, not a requirement: appearance comes first.
  - Keep at least `0.09 in` between every entry and the data.
  - Use one row centered horizontally, or one column top-aligned with the axes box. The column may sit anywhere along the top edge: in a corner when it is free, otherwise centered in the free stretch between data (for example in the middle when data rise on both sides). Never a partial grid such as two entries over one.
  - If no such slot is free, add headroom: extend the y limits by the smallest amount that frees a slot, at most 30% of the y span, then snap the new limit outward to the next minor or major tick so the box edge sits on a tick. Extend the top; extend the bottom for a centered row only when that needs clearly less and the lower limit is not a linear zero baseline. In the headroom case prefer the centered row, which needs the least room. Linear and log axes only; never extend shared y axes. Keep limits that carry meaning, such as a 0–1 probability or a fixed comparison range.
  - Go outside, as one row or one column, when no slot fits within the 30% cap, typically because the labels are very long, or when the inside result would look worse than an outside legend: for example, long labels that form a wide block over the data, or a headroom band that leaves the plot top-heavy.
- Outside: place the legend outside the axes box in a white frame with rounded corners (Matplotlib's default legend radius, `0.2 em`) and the axis-box stroke: black, `0.6 pt`.
  - Right: ordered parameter sweeps and portrait axes, unless the right legend would be wider than 80% of the axes width. Also categorical legends that need three or more rows across the axes width but stay within 50% of the axes width on the right.
  - Top: categorical legends that fit the axes width in one or two rows, when the space above the axes is free.
  - Bottom: the top case when the top is busy (title, secondary top axis, top tick labels, a panel above), and legends whose right placement would be too wide, such as long labels.
  - Skip a side occupied by a colorbar or a neighboring panel.
- Outside frame alignment:
  - Top and bottom frames span exactly the axes-box width. Entries sit on an equal-width grid read left to right by row, with as many columns as fit and balanced rows. Keep `0.08 in` from the x title or the top-axis labels.
  - A right frame keeps its natural height with its top edge flush with the axes-box top, `0.06 in` right of the axes box or its right-side labels. Use one column read top to bottom; split into evenly filled columns only when the natural height would exceed the axes-box height.
- Legend title, inside and outside alike: in an outside frame it sits centred on its own row above the entries, in the legend font size, and the frame widens to fit it.
- Multi-panel figures: place legends per axes; for one shared legend across panels, choose its position manually with the same frame rules.

## Axes Box, Canvas, and Colorbars

- For a single-plot figure, fix the physical size of the axes box, meaning the black XY plotting frame, rather than the whole output canvas. Use `2.0 in` as the default reference size when Tao does not specify the target medium.
- The default axes-box width:height ratio is `3:2`, giving `3.0 in x 2.0 in`. Landscape and square ratios keep the height at `2.0 in`: `1:1 = 2.0 in x 2.0 in`, `3:2 = 3.0 in x 2.0 in`, `5:3 = 3.33 in x 2.0 in`. Portrait ratios are rotated forms of the landscape sizes and keep the width at `2.0 in`: `2:3 = 2.0 in x 3.0 in`, `3:5 = 2.0 in x 3.33 in`. Offer these five ratios when Tao asks to choose or compare.
- The ratio is the plotting-frame width:height ratio, not an equal data-unit aspect constraint.
- Equal-unit XY plots are the exception, for X and Y that both represent comparable physical lengths, positions, spatial coordinates, map coordinates, device geometry, or other quantities where one X unit and one Y unit should have the same visual length. Fix the X-axis box width at `3.0 in`, compute `Y box height = 3.0 in * (Y range / X range)` from the displayed data range, and use equal data aspect; the five default ratios do not apply. If the resulting height is extreme, ask Tao whether to change the fixed X width or crop/limit the displayed data range.
- Do not fix the exported canvas height or width by default. After fixing the axes box, crop the canvas adaptively around all visible content (titles, tick labels, axis labels, legends, colorbars, annotations) with a small safety margin such as `pad_inches=0.02-0.04`. Never crop text, legends, colorbars, annotations, or tick labels to preserve a canvas edge; avoid clipped labels and overly tight legends.
- Outside elements must not change the final physical size of the plotting frame: they expand the surrounding canvas instead of moving or resizing the axes box.
- Colorbars: outside the right side of the corresponding axes, vertical, with a black outline matching the axes box. Keep the axes-box size and expand the canvas for the colorbar; portrait single-panel figures keep their axes-box width and let the canvas grow rightward instead of squeezing or overlapping the axes.
- Multi-panel canvases are not constrained by the single-plot ratio rule. Choose the canvas size and panel axes-box sizes from the number of panels, shared axes, label space, legend placement, and the data relationship. Share axes when it improves comparison and does not hide important scale differences.
- If the target medium has a known final figure width, such as a journal column, slide placeholder, poster panel, or report layout, confirm or infer that width first and choose the axes-box size and canvas so the figure is not heavily scaled later.

## Three-Dimensional Plots

For Plotly, use the native 3D mapping in [plotly.md](plotly.md#native-3d-rendering); its normal rendering differences from Matplotlib are accepted. Matplotlib call order, padding values, and frame repairs are in [matplotlib.md](matplotlib.md#3d-plots) and do not transfer to Plotly.

- Show the X/Y/Z coordinate box and grid by default, with the three inner panes transparent and a black `0.6 pt` stroke on pane edges and axis lines, so the box reads as a closed black wireframe rather than shaded panels. Do not add other manual frames.
- Use orthographic projection by default: vertical lines stay vertical on screen and equal heights remain comparable along the depth direction. Perspective tilts the Z axis toward a vanishing point and distorts height comparison, so use it, optionally with a longer focal length to reduce distortion, only when Tao asks for a presentation-style depth effect.
- Show only major ticks, pointing inward, and their grid lines on the panes: gray `#9E9E9E`, dotted `":"`, linewidth `0.2 pt`.
- In Matplotlib, put the Z axis line, ticks, tick labels, and title on the screen-left side by default; this preference does not apply to Plotly.
- Keep the layout compact in layers rather than with aggressive negative padding: enlarge the plotting area and crop the outer whitespace adaptively; limit each axis to about five major ticks and shorten tick text with unit scaling, putting the scale in the axis label, such as `Time [μs]`; then close the remaining gap with mild negative tick and title padding. Each axis title must still clear its own tick labels by at least `3 pt`.
- Typography follows 2D plots: ordinary text font, axis labels at `9 pt`, tick labels at `8 pt`, and Computer Modern only for real mathematical expressions. Use plain `X`, `Y`, and `Z` labels unless Tao specifies physical quantities and units; with known units keep the square-bracket format, such as `X Position [mm]`.
- For 3D scalar fields, surfaces, or 4D data shown as spatial coordinates plus a value, encode the value with the preferred gradients and put a compact colorbar outside the right side of the axes, clear of the 3D tick and axis labels.
- 3D figures are not constrained by the single-panel 2D axes-box rule; choose the canvas, view angle, and colorbar placement so the full 3D coordinate box and data remain readable.
- Equal-unit 3D plots are an exception to the default box: when X, Y, and Z all represent comparable physical lengths, positions, spatial coordinates, or geometry dimensions that require true scale, set the 3D box aspect from the displayed data ranges so one data unit has equal visual length on all three axes. If the range ratio is extreme and the box becomes hard to read, ask Tao whether to crop the displayed range or fall back to the default box, and state the deviation.
- Hidden-axis 3D/4D figures are optional: use them only when Tao explicitly asks to hide coordinates, remove the 3D coordinate box, or emphasize the data body over coordinate reading. The visible coordinate box remains the default.
  - Hide the main X/Y/Z axes, tick marks, tick labels, axis titles, pane backgrounds, and grid lines. Keep the data body complete and uncropped.
  - Add a compact in-figure `XYZ` direction marker in a natural empty area, usually the lower left, using the same `elev` and `azim` as the main view. Starting values: about `12.5%` of the figure width/height, arrow length about `0.78`, line width `0.8 pt`, and `XYZ` label size `6.5 pt`.
  - When color encodes value, keep the colorbar and place it inside the figure in a natural right-side empty area when possible, with a black `0.6 pt` outline and Tao Style typography. Neither the colorbar nor the `XYZ` marker may cover the data body.
  - Crop adaptively around the data body, the in-figure colorbar, and the `XYZ` marker with a small safety margin such as `pad_inches=0.02-0.04`. If Tao asks for a fixed ratio, add padding after the content crop rather than cropping or compressing the data.

## Output Defaults

Interactive HTML requests follow [plotly.md](plotly.md#compact-offline-html-export), including shared Plotly JS and font CSS. For static figures:

- When no format is specified, save exactly one SVG file. Do not also generate PNG, PDF, TIFF, or raster-preview copies; generate another format only when the user explicitly requests it or the target medium requires it.
- Default SVG export is font-stable across viewing environments: convert text to paths.
- When raster output is explicitly requested, use PNG or TIFF at the requested resolution, or `300 DPI` when no resolution is given.
- Export plots that go into LaTeX, including Beamer, as PDF, because LaTeX does not include SVG directly. Embed the fonts in every PDF.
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
