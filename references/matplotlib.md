# Matplotlib Implementation

Read this reference when plotting with Python/Matplotlib, Tao's default backend. The bundled helper `scripts/apply_tao_style.py` implements the rules in [scientific-plotting.md](scientific-plotting.md); use it rather than re-creating the rules by hand, and treat its numbers as starting values to check in the rendered figure.

## Importing the Helper

Resolve the skill root from the loaded `SKILL.md`, put its `scripts/` directory (not the skill root itself) first on the module search path, and import `apply_tao_style` directly. Do not import it as `scripts.apply_tao_style`: a `scripts` package in the user's project takes precedence and the import fails. Do not assume the user's project has the skill root as its working directory.

If direct import is unsuitable, print the settings with the resolved absolute script path and copy what you need:

```bash
python <skill-root>/scripts/apply_tao_style.py --aspect 3:2 --format json       # or --format mplstyle
python <skill-root>/scripts/apply_tao_style.py --target plotly --aspect 3:2 --format json
```

## End-to-End Template

The call order for a single 2D figure:

```python
import sys

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, "<skill-root>/scripts")  # the resolved absolute path

from apply_tao_style import (
    LINE_STYLES,
    apply_matplotlib_legend,
    axes_box_size,
    matplotlib_rcparams,
    save_adaptive_figure,
    series_colors,
    set_fixed_axes_box,
)

plt.rcParams.update(matplotlib_rcparams())
aspect = "3:2"
fig, ax = plt.subplots(figsize=axes_box_size(aspect))

x = np.linspace(0, 10, 200)
samples = {"Sample A": np.sin(x), "Sample B": 0.6 * np.cos(x)}  # independent categories
for (name, y), color, style in zip(samples.items(), series_colors(len(samples)), LINE_STYLES):
    ax.plot(x, y, color=color, linestyle=style, label=name)
ax.set_xlabel("Time [s]")
ax.set_ylabel("Signal [V]")

set_fixed_axes_box(fig, ax, aspect=aspect)  # fixed axes box; the canvas adapts when saved
apply_matplotlib_legend(ax)                 # after data, limits, and labels are final
save_adaptive_figure(fig, "figure.svg")     # one SVG, cropped around all visible content
```

## Style, Fonts, and Export

- `matplotlib_rcparams()` returns the profile as rcParams: the font stack and sizes, black boxed axes with inward ticks on all four sides and minor ticks, the `1.0 pt` line width, `3.2 pt` markers with `0.7 pt` edges, a categorical color cycle, frameless legends (an explicitly framed legend is opaque white, with the `0.6 pt` black stroke on Matplotlib 3.10+), `mathtext.fontset = "cm"`, SVG as the default save format with text converted to paths (`svg.fonttype = "path"`), `savefig.dpi = 300`, and embedded TrueType fonts in PDF (`pdf.fonttype = 42`, `pdf.use14corefonts = False`). Pass `svg_fonttype="none"` only when editable SVG text is explicitly requested and the target has the fonts.
- It registers the bundled Helvetica in the current process through `font_manager.fontManager.addfont`, warning and falling back to the configured stack if that fails. Verify availability with `python <skill-root>/scripts/manage_fonts.py --check`.
- `font.family` lists the installed profile fonts by name, so Chinese characters in a label fall back from Helvetica to 宋体. Matplotlib does this only between named families: do not reset `font.family` to `"sans-serif"` afterwards, or Chinese text turns into boxes.
- `save_adaptive_figure(fig, path)` crops around all visible content with `pad_inches=0.03` by default. It appends `.svg` when the path has no suffix and no `format` argument, even if `matplotlib_rcparams()` was not applied; a supplied suffix or explicit format remains authoritative.
- Error bars take the profile sizes per call: `ax.errorbar(x, y, yerr=err, fmt="o", elinewidth=ERRORBAR_LINE_WIDTH, capsize=ERRORBAR_CAP_SIZE)`.
- Optional grid: `apply_matplotlib_grid(ax)` draws the major-tick grid only.

## Axes Box and Colorbars

- `axes_box_size(aspect)` returns the axes-box size in inches for `1:1`, `3:2`, `5:3`, `2:3`, or `3:5` (`width=` sets a target-medium width); use it as the initial `figsize`.
- `set_fixed_axes_box(fig, ax, aspect=aspect)` resizes the figure so the axes box has exactly that size. Call it after plotting and before adding a colorbar and saving.
- Equal-unit XY: after setting the limits for physical coordinates, `set_equal_xy_axes_box(fig, ax, xlim=(0, 10), ylim=(0, 5))` fixes the X width at `3.0 in`, derives the height, and applies `ax.set_aspect("equal", adjustable="box")`.
- Right-side colorbar: set the fixed axes box first, then add the bar so the adaptive canvas includes it without changing the axes-box size:

```python
from apply_tao_style import add_matplotlib_colorbar

set_fixed_axes_box(fig, ax, aspect=aspect)
cbar = add_matplotlib_colorbar(fig, ax, image, pad=0.12, width=0.08)
cbar.set_label("Signal [Unit]")
save_adaptive_figure(fig, "figure.svg")
```

## Colors

The color cycle from `matplotlib_rcparams()` is only a categorical fallback for one to three groups; it cannot infer data semantics. Assign colors explicitly after the decision in [scientific-plotting.md](scientific-plotting.md#color):

```python
from apply_tao_style import LINE_STYLES, categorical_palette, ordered_series_colors, series_colors

colors = series_colors(2)                     # 1-3 independent categories: blue, gray
colors = categorical_palette("tao")[:5]       # 4-9 independent categories, with LINE_STYLES
temperatures = [300, 100, 150]                # K; order in the input need not be sorted
colors = ordered_series_colors(temperatures)  # numeric value, not list position
```

`ordered_series_colors` returns RGBA colors in input order and defaults to `name="tao"` with the full `0.0–1.0` interval. It accepts shared `vmin/vmax` and gradient `start/stop`; omitted `start` resolves to `0.0` for tao and `0.4` for optional single-hue gradients, with `stop=1.0`. It rejects empty/nonfinite values and values outside the specified range instead of silently clipping. It does not guess which datasets are related. For ordinal levels, pass known ranks instead of arbitrary IDs.

When a quantitative colorbar is needed, reuse the same mapping. Omit it only when the full shared parameter range is degenerate, not merely because one panel contains a single value:

```python
from matplotlib.cm import ScalarMappable
from matplotlib.colors import Normalize
from apply_tao_style import add_matplotlib_colorbar, matplotlib_colormap

lo, hi = 100, 300  # shared parameter range across panels, in K
colors = ordered_series_colors(temperatures, vmin=lo, vmax=hi)
mappable = ScalarMappable(norm=Normalize(lo, hi), cmap=matplotlib_colormap("tao"))
cbar = add_matplotlib_colorbar(fig, ax, mappable)  # after set_fixed_axes_box
```

`matplotlib_colormap(name)` builds any Tao gradient. Pass `"tao"` explicitly for ordered sweeps: its default remains `"tao-blue"` for scalar-field code. `start=0.4` drops a single-hue gradient's near-white end for thin curves.

## Legends

`apply_matplotlib_legend(ax)` implements the legend rules in [scientific-plotting.md](scientific-plotting.md#legend): it measures the empty space, then places a frameless inside legend or an axes-aligned outside frame. For short legends it may add y headroom, and it tightens a one-row legend that is too wide at Matplotlib's `2 em` column spacing to `1 em` before giving the row up. Call it after the data, limits, and labels are final; if `set_fixed_axes_box` or `add_matplotlib_colorbar` runs afterwards, the legend is laid out again automatically. Override by appearance:

```python
from apply_tao_style import apply_matplotlib_legend

apply_matplotlib_legend(ax)                 # inside if empty space fits, else outside
apply_matplotlib_legend(ax, headroom=False) # short legend: keep the y limits as set
apply_matplotlib_legend(ax, ordered=True)   # parameter sweep: outside prefers the right
apply_matplotlib_legend(ax, side="bottom")  # force an outside side
apply_matplotlib_legend(ax, outside=True)   # skip the inside search
apply_matplotlib_legend(ax, clearance=0.05) # inside clearance from the data, in inches
apply_matplotlib_legend(ax, outside=False, loc="upper right")  # explicit inside position
apply_matplotlib_legend(ax, title="Segment")                   # titled legend, inside or outside
apply_matplotlib_legend(ax, handles=[Patch(color=c, label="Compton")])  # proxy entries, as in ax.legend
```

`handles` and `labels` choose the entries as in `ax.legend`, and `title` / `title_fontsize` add a title, for inside and outside legends; other keyword arguments apply to inside legends only (outside legends warn and ignore them). `matplotlib_legend_kwargs(outside=...)` gives static arguments for a direct `ax.legend(...)` call.

## Log Axes and Histograms

- `apply_matplotlib_log10_axis(ax, axis="y")` sets a base-10 log scale, chooses the labelled ticks by the [log-axis rules](scientific-plotting.md#axes-and-ticks), and writes them as ordinary text with Unicode superscripts such as `10⁻⁶` or `2×10⁻³`, keeping the tick-label font. The ticks follow later limit changes. Avoid `LogFormatterMathtext` and mathtext labels such as `$10^{-6}$` unless the user explicitly wants mathematical fonts on ticks.
- `plot_matplotlib_histogram(ax, data, bins, mode="count", unit="mm", color="#2A2F80", label="Sample")` draws the light fill (`histtype="stepfilled"`) and a crisp outline (`histtype="step"`) on the same bin edges, and sets the y label. `mode` is `"count"`, the default when the mode is unspecified and not clear from context, or `"probability_density"` when Tao asks for normalized histograms (`density=True`, labeled `Probability Density [1/mm]`).

## 3D Plots

Plot, set the limits, and set the view before styling; then call the helpers in this order (imports and `matplotlib_rcparams()` as in the template above):

```python
from apply_tao_style import (
    add_matplotlib_3d_box_edge,
    add_matplotlib_3d_colorbar,
    apply_matplotlib_3d_style,
    matplotlib_colormap,
    save_adaptive_figure,
    set_equal_xyz_box_aspect,
)

fig = plt.figure(figsize=(4.8, 3.2))
ax = fig.add_subplot(111, projection="3d")
xx, yy = np.meshgrid(np.linspace(0, 40, 41), np.linspace(0, 20, 21))
surface = ax.plot_surface(xx, yy, 5 + 4 * np.sin(xx / 8) * np.cos(yy / 6),
                          cmap=matplotlib_colormap("tao-blue"))
ax.set(xlim=(0, 40), ylim=(0, 20), zlim=(0, 10))
ax.view_init(elev=24, azim=-58)

apply_matplotlib_3d_style(ax, xlabel="X [mm]", ylabel="Y [mm]", zlabel="Z [mm]")
set_equal_xyz_box_aspect(ax, xlim=(0, 40), ylim=(0, 20), zlim=(0, 10), zoom=1.0)  # equal-unit data only
add_matplotlib_3d_box_edge(ax, fig)                  # close the wireframe box
cbar = add_matplotlib_3d_colorbar(fig, ax, surface)  # last; default pad=0.28 in
cbar.set_label("Height [mm]")
save_adaptive_figure(fig, "surface.svg")
```

- `apply_matplotlib_3d_style` sets orthographic projection (`projection="ortho"`; pass `projection="persp"` only for presentation-style depth, optionally with a larger `focal_length` such as 4 through `ax.set_proj_type`), transparent panes (`1, 1, 1, 0` in RGBA) with black `0.6 pt` pane edges and axis lines, the dotted major grid (`#9E9E9E` as `0.62, 0.62, 0.62, 1.0`, `0.2 pt`), inward ticks (`inward_factor=0.0`, `outward_factor=0.2`), about five major ticks per axis (`max_ticks=5`), no minor ticks (Matplotlib would draw a grid line at each), and Tao typography.
- Z axis side: the default `zaxis_side="left"` puts the Z axis line, ticks, tick labels, and title on the screen-left side at the current view, so set `view_init` first. After changing the view, call `set_matplotlib_3d_zaxis_side(ax, "left")` again before adding the colorbar. `zaxis_side="default"` keeps native placement and `"right"` uses the screen-right side. The side helper uses native lower/upper position controls on Matplotlib 3.8+ and per-axis edge ordering on older versions; verify the final view, especially after nonzero roll or changing the vertical axis.
- Compact layout: `zoom=1.2` enlarges the axes rectangle about its center, and content-adaptive cropping removes the outer whitespace. Do not use `set_box_aspect(zoom=)` for compactness: it grows the box inside the same axes rectangle, which then cuts off data near the box corners. Then close the remaining gap with mild `tick_pad=-1.5` and `labelpad=-3.0`, and a tighter `zlabelpad=-6.0` for the Z title: Matplotlib offsets each axis title from the outer edge of its tick labels, and Z tick numbers are horizontal text whose width sets that edge, so a uniform pad leaves the Z title visually far from its numbers. Treat `zoom` and the pads as starting values and verify them at the final view angle and tick-label length.
- Title clearance: Matplotlib centers each 3D axis title on its axis, so with a negative labelpad a tick label near the middle of the axis can touch the title (an `X` beside `0.0` reads like a superscript). `save_adaptive_figure` and `add_matplotlib_3d_colorbar` push such a title outward until it clears its tick labels by `3 pt`, leaving titles that already clear untouched; before a direct `fig.savefig`, call `separate_matplotlib_3d_axis_titles(ax)` yourself.
- Closed box: Matplotlib leaves one edge of every pane unstroked, so at many view angles a vertical box edge is missing. `add_matplotlib_3d_box_edge(ax, fig)` strokes them all, and the box stays closed when the view changes.
- Colorbar: Matplotlib draws 3D tick and axis labels outside the axes rectangle, so `fig.colorbar(pad=...)` can overlap them. `add_matplotlib_3d_colorbar(fig, ax, mappable)` positions the bar from the axes' tight bounding box with a larger gap than 2D colorbars (`pad=0.28 in`), keeps it compact (`shrink=0.50`) so it does not tower over the box, and expands the canvas to the right when needed. Add it only after the content, style, view angle, and box aspect are final.
- Equal-unit 3D: after setting the displayed limits, use `set_equal_xyz_box_aspect` or `ax.set_box_aspect((x_range, y_range, z_range))`. Keep `set_equal_xyz_box_aspect(..., zoom=1.0)` so it only fixes the ratio, and reclaim whitespace through the axes-rectangle enlargement in `apply_matplotlib_3d_style`.
- Export: `save_adaptive_figure` crops 3D figures to what is actually drawn. Do not replace it with `fig.savefig(bbox_inches="tight")`, which keeps the blank corners of the axes rectangle and can cut off the left Z title.
- Hidden-axis figures, only when Tao asks: `hide_matplotlib_3d_axes(ax)` hides the axes, ticks, labels, panes, and grid, and `add_matplotlib_3d_xyz_marker(fig, elev=elev, azim=azim)` adds the `XYZ` marker with the main view's angles; `apply_matplotlib_hidden_3d_style(ax, fig, elev=elev, azim=azim)` does both. Place the colorbar in an empty right-side area with `fig.add_axes(...)` and `fig.colorbar(mappable, cax=cax)`, set `cbar.outline.set_linewidth(0.6)`, and save with `save_adaptive_figure(fig, path)`.

## Plotly

For Plotly, call `apply_plotly_style(fig)` from the same helper once the traces are added, and follow [plotly.md](plotly.md); Matplotlib rcParams do not affect Plotly.
