#!/usr/bin/env python3
"""Plotting style helper for tao-style.

Implements the confirmed Tao Style plotting profile; the authoritative rules
live in references/style-profile.md and references/scientific-plotting.md.
Update this script whenever confirmed reusable Matplotlib defaults change.
"""

from __future__ import annotations

import argparse
import io
import json
import math
import os
import re
import unicodedata
import warnings
from collections.abc import Iterable
from pathlib import Path

try:
    from cycler import cycler as _cycler_factory
except ImportError:  # pragma: no cover - Matplotlib installs usually include cycler.
    _cycler_factory = None

try:
    from .manage_fonts import ensure_matplotlib_font, installed_font_families
except ImportError:  # Support direct imports when scripts/ is on sys.path.
    from manage_fonts import ensure_matplotlib_font, installed_font_families


CORE_PALETTE = [
    "#2A2F80",
    "#808080",
    "#000000",
]
EMPHASIS_PALETTE = [
    "#B04A4A",
]
# Default prop_cycle is categorical only (1-3 independent groups). Assign
# ordered-series colors explicitly from parameter values, regardless of count.
# More than three independent groups use the tao palette in order.
PALETTE = [
    "#2A2F80",
    "#808080",
    "#000000",
]
SERIES_COLOR_ORDERS = {
    1: ["#2A2F80"],
    2: ["#2A2F80", "#808080"],
    3: ["#2A2F80", "#808080", "#000000"],
}
TAO_PALETTE = [
    "#2A2F80",
    "#3953A5",
    "#4378BC",
    "#6FCCDE",
    "#99CB6F",
    "#F6EB14",
    "#F67F21",
    "#EE2024",
    "#7D1415",
]
CATEGORICAL_PALETTES = {
    "default": PALETTE,
    "tao-core": CORE_PALETTE,
    "emphasis": EMPHASIS_PALETTE,
    "tao": TAO_PALETTE,
}
GRADIENT_COLORMAPS = {
    "tao-blue": ["#EEF1F8", "#C8D2EA", "#8799CF", "#4E5CA4", "#2A2F80"],
    "tao-gray": ["#EDEDED", "#C9C9C9", "#9A9A9A", "#5F5F5F", "#000000"],
    "tao-green": [
        "#EFF9EA",
        "#C7EBB4",
        "#92D982",
        "#55BE55",
        "#2BA13C",
        "#158029",
        "#0E5A20",
    ],
    "tao-red": ["#FCEFEC", "#F8C4BA", "#F09083", "#DD4B3E", "#9E1A15"],
    "tao": TAO_PALETTE,
}

FONT_FAMILY = [
    "Helvetica",
    "Arimo",
    "Noto Sans",
    "Nimbus Sans",
    "SimSun",
    "Songti SC",
    "Noto Serif CJK SC",
    "DejaVu Sans",
]
MATH_FONTSET = "cm"

AXIS_COLOR = "#000000"
AXIS_LINE_WIDTH = 0.6
MAJOR_TICK_WIDTH = 0.6
MINOR_TICK_WIDTH = 0.3
MAJOR_TICK_LENGTH = 2.5
MINOR_TICK_LENGTH = 1.5
GRID_COLOR = "#9E9E9E"
GRID_LINE_WIDTH = 0.2
GRID_LINE_STYLE = ":"
AXIS_LABEL_SIZE = 9
TICK_LABEL_SIZE = 8
LEGEND_FONT_SIZE = 8
# Legacy count rule; apply_matplotlib_legend now decides by empty space.
LEGEND_MANY_ITEMS_THRESHOLD = 5
# Static fallback for matplotlib_legend_kwargs(); apply_matplotlib_legend
# measures how many rows fit the axes-box height instead.
LEGEND_OUTSIDE_MAX_ROWS = 8
LEGEND_SIDES = ("right", "top", "bottom")
LEGEND_INSIDE_CLEARANCE_IN = 0.03      # free margin around every inside entry
LEGEND_INSIDE_CLEARANCE_CAP_IN = 0.20  # more room no longer improves a slot
LEGEND_INSIDE_MAX_COLUMNS = 3
LEGEND_INSIDE_MAX_AREA_FRAC = 0.40     # of the axes-box area
LEGEND_FEW_MAX_ENTRIES = 3             # legends this short prefer the inside of the axes box
LEGEND_FEW_CLEARANCE_IN = 0.09         # free margin around every few-entry legend entry
LEGEND_FEW_MAX_HEADROOM = 0.30         # largest y-limit extension, as a fraction of the y span
LEGEND_OUTSIDE_GAP_RIGHT_IN = 0.06
LEGEND_OUTSIDE_GAP_TOP_BOTTOM_IN = 0.08
LEGEND_FRAME_PAD_EM = 0.5
LEGEND_FRAME_ROUNDING_EM = 0.2         # Matplotlib's default legend corner radius
LEGEND_RIGHT_COLUMN_GAP_EM = 1.5
LEGEND_GRID_CELL_GAP_EM = 1.0
LEGEND_TOP_MAX_ROWS = 2
LEGEND_RIGHT_MAX_WIDTH_FRAC = 0.5
LEGEND_RIGHT_MAX_WIDTH_FRAC_ORDERED = 0.8
LINE_WIDTH = 1.0
LINE_STYLES = ["-", "--", ":", "-."]
LINE_STYLE = LINE_STYLES[0]
MARKER_SIZE = 3.2
MARKER_EDGE_WIDTH = 0.7
ERRORBAR_LINE_WIDTH = 0.6
ERRORBAR_CAP_SIZE = 1.6
HISTOGRAM_FILL_ALPHA = 0.28
COLORBAR_WIDTH_IN = 0.08
COLORBAR_PAD_IN = 0.12
COLORBAR_3D_PAD_IN = 0.28
AXIS_TITLE_3D_MIN_GAP_PT = 3.0  # least gap between a 3D axis title and its tick labels
DEFAULT_ASPECT = "3:2"
DEFAULT_AXES_HEIGHT_IN = 2.0
DEFAULT_AXES_WIDTH_IN = 3.0
DEFAULT_CANVAS_LEFT_IN = 0.42
DEFAULT_CANVAS_BOTTOM_IN = 0.35
DEFAULT_CANVAS_RIGHT_IN = 0.08
DEFAULT_CANVAS_TOP_IN = 0.05
DEFAULT_FIGURE_WIDTH_IN = DEFAULT_AXES_WIDTH_IN
PX_PER_INCH = 96.0  # Plotly sizes are CSS pixels
# Default room (CSS px) around the fixed Plotly plot box for tick labels and
# axis titles; the canvas grows with it so the box keeps its size.
PLOTLY_MARGIN_PX = {"l": 64, "r": 28, "t": 20, "b": 48}
# Least extra room (CSS px) on the side of an outside Plotly legend, and the
# extra room for a colorbar with its tick labels and title.
PLOTLY_OUTSIDE_LEGEND_ROOM_PX = {"right": 120, "top": 40, "bottom": 40}
PLOTLY_COLORBAR_ROOM_PX = 84
# How Plotly lays out a legend with 8 pt text (CSS px, measured in a browser).
PLOTLY_LEGEND_FRAME_PX = (6.5, 12)  # total width and height around the entries
PLOTLY_LEGEND_SYMBOL_PX = 40        # line sample and gaps before each label
PLOTLY_LEGEND_ROW_PX = 19           # one-line entry
PLOTLY_LEGEND_LINE_PX = 14          # each further line of a label
PLOTLY_LEGEND_TITLE_PX = 17
PLOTLY_AUTOMARGIN_PAD_PX = 12       # kept free between a legend and the canvas edge
PLOTLY_FONT_FAMILY = (
    '"Tao Helvetica", Helvetica, Arimo, "Noto Sans", "Nimbus Sans", '
    'SimSun, "Songti SC", "Noto Serif CJK SC", sans-serif'
)
HISTOGRAM_Y_MODES = ("count", "probability_density")
FIGURE_ASPECTS = {
    "1:1": 1.0,
    "3:2": 3.0 / 2.0,
    "5:3": 5.0 / 3.0,
    "2:3": 2.0 / 3.0,
    "3:5": 3.0 / 5.0,
}
FIXED_WIDTH_ASPECTS = {"2:3", "3:5"}
# Multiples labelled on a log axis with fewer than two decades, in this order.
LOG_LABEL_DIGITS = ((2, 5), (3, 7), (4, 6, 8, 9))
SUPERSCRIPT_TRANSLATION = str.maketrans(
    {
        "-": "⁻",
        "+": "⁺",
        "0": "⁰",
        "1": "¹",
        "2": "²",
        "3": "³",
        "4": "⁴",
        "5": "⁵",
        "6": "⁶",
        "7": "⁷",
        "8": "⁸",
        "9": "⁹",
    }
)


def axes_box_size(
    aspect: str = DEFAULT_ASPECT,
    width: float | None = None,
    height: float = DEFAULT_AXES_HEIGHT_IN,
) -> tuple[float, float]:
    """Return the target physical size of the plotting axes box in inches.

    By default Tao Style fixes landscape/square axes-box height at 2.0 in and
    derives the width from the requested ratio: 1:1 -> 2.0 x 2.0 in, 3:2 ->
    3.0 x 2.0 in, and 5:3 -> 3.33 x 2.0 in. Portrait ratios are treated as the
    rotated forms of the landscape sizes and fix width at 2.0 in: 2:3 -> 2.0 x
    3.0 in and 3:5 -> 2.0 x 3.33 in. Passing width keeps backward-compatible
    behavior for target-medium-specific figures.
    """

    if aspect not in FIGURE_ASPECTS:
        allowed = ", ".join(sorted(FIGURE_ASPECTS))
        raise ValueError(f"Unknown aspect ratio {aspect!r}. Allowed: {allowed}")
    ratio = FIGURE_ASPECTS[aspect]
    if width is not None:
        return (width, width / ratio)
    if aspect in FIXED_WIDTH_ASPECTS:
        return (height, height / ratio)
    return (height * ratio, height)


def figure_size(
    aspect: str = DEFAULT_ASPECT,
    width: float | None = None,
    height: float = DEFAULT_AXES_HEIGHT_IN,
) -> tuple[float, float]:
    """Return the legacy initial Matplotlib figure size for a target axes box.

    Tao Style now fixes the axes box size, not the final canvas size. Use this
    value as a convenient initial figure size, then call set_fixed_axes_box()
    before saving so labels and outside legends can expand the canvas without
    changing the plotting box.
    """

    return axes_box_size(aspect, width=width, height=height)


def set_fixed_axes_box(
    fig,
    ax,
    aspect: str = DEFAULT_ASPECT,
    width: float | None = None,
    *,
    height: float = DEFAULT_AXES_HEIGHT_IN,
    left: float = DEFAULT_CANVAS_LEFT_IN,
    bottom: float = DEFAULT_CANVAS_BOTTOM_IN,
    right: float = DEFAULT_CANVAS_RIGHT_IN,
    top: float = DEFAULT_CANVAS_TOP_IN,
):
    """Resize a Matplotlib figure so the axes box has a fixed inch size.

    The axes rectangle itself remains fixed, making the visual plotting box
    consistent across figures. Pair this with save_adaptive_figure() so the
    exported canvas can expand naturally for titles, labels, legends, colorbars,
    and annotations without changing the plotting-box size.
    """

    axes_width, axes_height = axes_box_size(aspect, width=width, height=height)
    figure_width = left + axes_width + right
    figure_height = bottom + axes_height + top
    fig.set_size_inches(figure_width, figure_height, forward=True)
    ax.set_position([
        left / figure_width,
        bottom / figure_height,
        axes_width / figure_width,
        axes_height / figure_height,
    ])
    _refresh_tao_legend(ax)
    return fig, ax


def equal_xy_axes_box_size(
    x_range: float,
    y_range: float,
    *,
    x_width: float = DEFAULT_AXES_WIDTH_IN,
) -> tuple[float, float]:
    """Return axes-box size for equal-unit XY plots with fixed X width.

    Use when X and Y represent comparable physical lengths or positions and one
    data unit should have the same visual length in both directions. The X-axis
    box width stays at the default 3.0 in; the Y-axis height follows the data
    range ratio.
    """

    if x_range <= 0 or y_range <= 0:
        raise ValueError("x_range and y_range must be positive for equal XY axes")
    return (x_width, x_width * y_range / x_range)


def set_equal_xy_axes_box(
    fig,
    ax,
    *,
    xlim: tuple[float, float] | None = None,
    ylim: tuple[float, float] | None = None,
    x_width: float = DEFAULT_AXES_WIDTH_IN,
    left: float = DEFAULT_CANVAS_LEFT_IN,
    bottom: float = DEFAULT_CANVAS_BOTTOM_IN,
    right: float = DEFAULT_CANVAS_RIGHT_IN,
    top: float = DEFAULT_CANVAS_TOP_IN,
):
    """Resize a Matplotlib axes box for equal-unit XY geometry plots.

    The X-axis box width is fixed, while the Y-axis box height follows the
    plotted data range so equal X/Y units have equal visual length.
    """

    if xlim is None:
        xlim = ax.get_xlim()
    else:
        ax.set_xlim(*xlim)
    if ylim is None:
        ylim = ax.get_ylim()
    else:
        ax.set_ylim(*ylim)

    x_range = abs(float(xlim[1]) - float(xlim[0]))
    y_range = abs(float(ylim[1]) - float(ylim[0]))
    axes_width, axes_height = equal_xy_axes_box_size(x_range, y_range, x_width=x_width)
    figure_width = left + axes_width + right
    figure_height = bottom + axes_height + top
    fig.set_size_inches(figure_width, figure_height, forward=True)
    ax.set_position([
        left / figure_width,
        bottom / figure_height,
        axes_width / figure_width,
        axes_height / figure_height,
    ])
    ax.set_aspect("equal", adjustable="box")
    _refresh_tao_legend(ax)
    return fig, ax


def _set_axes_position_inches(fig, ax, bounds: tuple[float, float, float, float]):
    """Set an axes position from inch bounds in figure coordinates."""

    figure_width, figure_height = fig.get_size_inches()
    left, bottom, width, height = bounds
    ax.set_position([
        left / figure_width,
        bottom / figure_height,
        width / figure_width,
        height / figure_height,
    ])


def _measuring_renderer(fig):
    """Draw the figure and return a renderer for measuring its artists.

    Vector canvases (matplotlib.use("svg") or "pdf") have no get_renderer(),
    so the figure is then drawn on a temporary Agg canvas.
    """

    canvas = fig.canvas
    fig = canvas.figure  # the top-level figure, also when given a SubFigure
    if hasattr(canvas, "get_renderer"):
        canvas.draw()
        return canvas.get_renderer()

    from matplotlib.backends.backend_agg import FigureCanvasAgg

    try:
        agg = FigureCanvasAgg(fig)  # takes over fig.canvas
        agg.draw()
        return agg.get_renderer()
    finally:
        fig.set_canvas(canvas)


def add_matplotlib_colorbar(
    fig,
    ax,
    mappable,
    *,
    side: str = "right",
    width: float = COLORBAR_WIDTH_IN,
    pad: float = COLORBAR_PAD_IN,
    expand_canvas: bool = True,
    **kwargs,
):
    """Add a Tao Style colorbar without changing the fixed axes-box size.

    For a right-side vertical colorbar, the helper positions the colorbar in
    physical inch units relative to the axes box. If needed, it expands the
    canvas width and restores the original axes-box inch bounds, so portrait
    figures keep their fixed plotting-box width while avoiding colorbar overlap.
    """

    side = side.lower()
    if side not in {"right"}:
        raise ValueError("Only side='right' is currently supported")

    figure_width, figure_height = fig.get_size_inches()
    ax_pos = ax.get_position()
    ax_bounds = (
        ax_pos.x0 * figure_width,
        ax_pos.y0 * figure_height,
        ax_pos.width * figure_width,
        ax_pos.height * figure_height,
    )
    left, bottom, axes_width, axes_height = ax_bounds
    cbar_left = left + axes_width + pad
    cbar_bottom = bottom
    cbar_width = width
    cbar_height = axes_height
    required_width = cbar_left + cbar_width + DEFAULT_CANVAS_RIGHT_IN

    if expand_canvas and required_width > figure_width:
        fig.set_size_inches(required_width, figure_height, forward=True)
        _set_axes_position_inches(fig, ax, ax_bounds)
        figure_width = required_width

    cax = fig.add_axes([
        cbar_left / figure_width,
        cbar_bottom / figure_height,
        cbar_width / figure_width,
        cbar_height / figure_height,
    ])
    colorbar = fig.colorbar(mappable, cax=cax, **kwargs)
    colorbar.outline.set_linewidth(AXIS_LINE_WIDTH)
    _refresh_tao_legend(ax)  # the right side is now taken by the colorbar
    return colorbar


def add_matplotlib_3d_colorbar(
    fig,
    ax,
    mappable,
    *,
    width: float = COLORBAR_WIDTH_IN,
    pad: float = COLORBAR_3D_PAD_IN,
    shrink: float = 0.50,
    expand_canvas: bool = True,
    **kwargs,
):
    """Add a right-side colorbar that clears 3D tick and axis labels.

    Matplotlib measures colorbar pad from the axes rectangle, but 3D tick
    labels and axis titles are drawn outside that rectangle, so a plain
    fig.colorbar(pad=...) can overlap them, especially with box zoom. This
    helper measures the axes' tight bounding box, which includes the labels,
    places the colorbar to its right in inch units with a larger default gap than 2D colorbars, and expands the canvas
    width if needed. Call it after the 3D content, style, view angle, and
    box aspect are final, because the label extent depends on all of them.
    Axis titles that touch their tick labels are pushed outward first
    (separate_matplotlib_3d_axis_titles), so the measured extent is final.
    """

    separate_matplotlib_3d_axis_titles(ax)
    tight = ax.get_tightbbox(_measuring_renderer(fig))
    dpi = float(fig.dpi)
    figure_width, figure_height = fig.get_size_inches()
    ax_pos = ax.get_position()
    ax_bounds = (
        ax_pos.x0 * figure_width,
        ax_pos.y0 * figure_height,
        ax_pos.width * figure_width,
        ax_pos.height * figure_height,
    )
    labels_right_in = tight.x1 / dpi
    axes_bottom_in = ax_bounds[1]
    axes_height_in = ax_bounds[3]
    cbar_height = axes_height_in * shrink
    cbar_bottom = axes_bottom_in + (axes_height_in - cbar_height) / 2.0
    cbar_left = labels_right_in + pad
    required_width = cbar_left + width + DEFAULT_CANVAS_RIGHT_IN

    if expand_canvas and required_width > figure_width:
        fig.set_size_inches(required_width, figure_height, forward=True)
        _set_axes_position_inches(fig, ax, ax_bounds)
        figure_width = required_width

    cax = fig.add_axes([
        cbar_left / figure_width,
        cbar_bottom / figure_height,
        width / figure_width,
        cbar_height / figure_height,
    ])
    colorbar = fig.colorbar(mappable, cax=cax, **kwargs)
    colorbar.outline.set_linewidth(AXIS_LINE_WIDTH)
    return colorbar


def fixed_height_bbox_inches(fig, *, pad_inches: float | None = None):
    """Return a savefig bbox with fixed canvas height and adaptive width.

    The vertical export range is the full current figure height. The horizontal
    range expands as needed to include artists found by Matplotlib's tight-bbox
    pass, such as long y tick labels, y labels, outside legends, or colorbars.
    """

    from matplotlib import rcParams
    from matplotlib.transforms import Bbox

    if pad_inches is None:
        pad_inches = float(rcParams.get("savefig.pad_inches", 0.03))

    tight = fig.get_tightbbox(_measuring_renderer(fig))
    figure_width, figure_height = fig.get_size_inches()
    x0 = min(0.0, tight.x0 - pad_inches)
    x1 = max(float(figure_width), tight.x1 + pad_inches)
    return Bbox.from_extents(x0, 0.0, x1, float(figure_height))


def fixed_width_bbox_inches(fig, *, pad_inches: float | None = None):
    """Return a savefig bbox with fixed canvas width and adaptive height.

    This is the portrait counterpart to fixed_height_bbox_inches(). The
    horizontal export range is the full current figure width. The vertical range
    expands as needed to include artists found by Matplotlib's tight-bbox pass.
    """

    from matplotlib import rcParams
    from matplotlib.transforms import Bbox

    if pad_inches is None:
        pad_inches = float(rcParams.get("savefig.pad_inches", 0.03))

    tight = fig.get_tightbbox(_measuring_renderer(fig))
    figure_width, figure_height = fig.get_size_inches()
    y0 = min(0.0, tight.y0 - pad_inches)
    y1 = max(float(figure_height), tight.y1 + pad_inches)
    return Bbox.from_extents(0.0, y0, float(figure_width), y1)


def adaptive_bbox_inches(fig, *, pad_inches: float | None = None):
    """Return a tight savefig bbox with Tao Style's default safety margin."""

    from matplotlib import rcParams

    if pad_inches is None:
        pad_inches = float(rcParams.get("savefig.pad_inches", 0.03))

    fig.canvas.draw()
    return "tight", pad_inches


def _painted_bbox_inches(fig):
    """Return the bbox in inches of everything the figure draws, from its pixels.

    For 3D axes Matplotlib's tight bbox spans the whole axes rectangle, which
    is mostly blank around the projected box, and it can miss axis titles
    outside that rectangle. Render once with transparent backgrounds instead,
    on a region larger than the tight bbox, and measure what was painted.
    """

    import numpy as np
    from matplotlib.image import imread
    from matplotlib.transforms import Bbox

    dpi = 150
    region = Bbox.union([
        fig.get_tightbbox(_measuring_renderer(fig)),
        Bbox.from_bounds(0.0, 0.0, *fig.get_size_inches()),
    ]).padded(0.5)
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", dpi=dpi, bbox_inches=region, transparent=True)
    buffer.seek(0)
    painted = imread(buffer)[::-1, :, 3] > 0  # row 0 at the bottom
    rows, cols = (np.flatnonzero(painted.any(axis=axis)) for axis in (1, 0))
    if not rows.size:
        return region
    return Bbox.from_extents(
        region.x0 + cols[0] / dpi,
        region.y0 + rows[0] / dpi,
        region.x0 + (cols[-1] + 1) / dpi,
        region.y0 + (rows[-1] + 1) / dpi,
    )


def _resolve_default_figure_filename(filename, kwargs):
    """Append .svg when neither a suffix nor an explicit format is supplied.

    Leave file-like objects and explicitly formatted outputs unchanged. This
    keeps Tao Style's SVG default reliable even when callers use a bundled save
    helper without first applying matplotlib_rcparams().
    """

    if kwargs.get("format") is not None:
        return filename
    if not isinstance(filename, (str, os.PathLike)):
        return filename
    path = Path(filename)
    if path.suffix:
        return filename
    return path.with_suffix(".svg")


def save_adaptive_figure(fig, filename, *, pad_inches: float | None = None, **kwargs):
    """Save a Tao Style figure with fixed axes box and adaptive canvas.

    Use this after set_fixed_axes_box(). The axes box keeps its physical size,
    while the exported canvas is cropped around all visible content, including
    titles, tick labels, axis labels, legends, colorbars, and annotations.
    Figures with 3D axes are cropped to what is actually drawn, because the
    axes rectangle around a 3D box is mostly blank; 3D axis titles that touch
    their own tick labels are pushed outward first
    (separate_matplotlib_3d_axis_titles). 2D axes are unaffected.
    """

    for each in fig.axes:
        separate_matplotlib_3d_axis_titles(each)
    bbox_inches, resolved_pad = adaptive_bbox_inches(fig, pad_inches=pad_inches)
    if kwargs.get("bbox_inches") in (None, "tight") and any(
        getattr(ax, "name", None) == "3d" and ax.get_visible() for ax in fig.axes
    ):
        kwargs["bbox_inches"] = _painted_bbox_inches(fig).padded(resolved_pad)
    kwargs.setdefault("bbox_inches", bbox_inches)
    filename = _resolve_default_figure_filename(filename, kwargs)
    kwargs.setdefault("pad_inches", resolved_pad)
    return fig.savefig(filename, **kwargs)


def save_fixed_canvas_figure(
    fig,
    filename,
    *,
    aspect: str = DEFAULT_ASPECT,
    fixed_dimension: str = "auto",
    pad_inches: float | None = None,
    **kwargs,
):
    """Save a figure with a fixed exported canvas dimension.

    This is a legacy/special-purpose helper. Tao Style's default is now
    save_adaptive_figure(), which fixes the axes box and lets the canvas adapt
    to all visible content. Use this only when a target layout explicitly
    requires a fixed exported canvas height or width.
    """

    filename = _resolve_default_figure_filename(filename, kwargs)
    if aspect not in FIGURE_ASPECTS:
        allowed = ", ".join(sorted(FIGURE_ASPECTS))
        raise ValueError(f"Unknown aspect ratio {aspect!r}. Allowed: {allowed}")
    if fixed_dimension == "auto":
        fixed_dimension = "width" if aspect in FIXED_WIDTH_ASPECTS else "height"
    if fixed_dimension not in {"width", "height"}:
        raise ValueError("fixed_dimension must be 'auto', 'width', or 'height'")
    if fixed_dimension == "width":
        bbox_inches = fixed_width_bbox_inches(fig, pad_inches=pad_inches)
    else:
        bbox_inches = fixed_height_bbox_inches(fig, pad_inches=pad_inches)
    kwargs.setdefault("bbox_inches", bbox_inches)
    kwargs.setdefault("pad_inches", 0.0)
    return fig.savefig(filename, **kwargs)


def save_fixed_height_figure(fig, filename, *, pad_inches: float | None = None, **kwargs):
    """Save a Matplotlib figure with fixed height and adaptive width.

    Legacy helper. Prefer save_adaptive_figure() unless a target layout
    explicitly requires fixed exported canvas height.
    """

    kwargs.setdefault("bbox_inches", fixed_height_bbox_inches(fig, pad_inches=pad_inches))
    kwargs.setdefault("pad_inches", 0.0)
    filename = _resolve_default_figure_filename(filename, kwargs)
    return fig.savefig(filename, **kwargs)


def pt_to_px(points: float) -> float:
    """Convert typographic points to CSS pixels (96 px per inch), as Plotly needs."""

    return points * PX_PER_INCH / 72.0


def plotly_box_px(aspect: str = DEFAULT_ASPECT, box_width_in: float | None = None) -> tuple[int, int]:
    """Return the inner XY plot-box size in CSS px: axes_box_size() at 96 px/in.

    The default 3:2 box is 288 x 192 px and a 1:1 box is 192 x 192 px.
    ``box_width_in`` is the optional target-medium box width in inches, as in
    axes_box_size(width=...).
    """

    width_in, height_in = axes_box_size(aspect, width=box_width_in)
    return round(width_in * PX_PER_INCH), round(height_in * PX_PER_INCH)


def plotly_dimensions(
    aspect: str = DEFAULT_ASPECT,
    box_width_in: float | None = None,
    *,
    margin: dict[str, float] | None = None,
) -> dict[str, object]:
    """Return Plotly ``width``, ``height`` and ``margin`` around a fixed plot box.

    The canvas is the plot box from plotly_box_px() plus the margins, so wider
    margins grow the canvas instead of shrinking the box. ``margin`` overrides
    sides of PLOTLY_MARGIN_PX. Plotly's automargin shrinks the box rather than
    clipping when content outgrows a margin. apply_plotly_style() reserves
    room for legends and colorbars; for long tick labels or titles, check the
    rendered plot area and pass a larger margin.
    """

    box_width, box_height = plotly_box_px(aspect, box_width_in)
    sides = {**PLOTLY_MARGIN_PX, **(margin or {})}
    return {
        "width": box_width + sides["l"] + sides["r"],
        "height": box_height + sides["t"] + sides["b"],
        "margin": sides,
    }


def matplotlib_rcparams(serializable: bool = False, svg_fonttype: str = "path") -> dict[str, object]:
    """Return a starter rcParams dictionary for Tao Style plots.

    Matplotlib defaults to SVG when a filename has no extension. SVG export
    converts text to paths so font appearance does not depend on fonts installed
    where the file is opened. Explicit PDF export embeds TrueType text via
    ``pdf.fonttype = 42``.

    The color prop_cycle is a categorical fallback for one to three groups
    and repeats beyond that. Assign colors explicitly for more categories
    (tao palette) or any ordered family (ordered_series_colors), even when
    there are only two or three parameter values. rcParams cannot infer
    data semantics.
    """

    if svg_fonttype not in {"none", "path"}:
        raise ValueError("svg_fonttype must be 'none' or 'path'")

    if not serializable:
        try:
            ensure_matplotlib_font()
        except RuntimeError as exc:
            warnings.warn(
                f"Could not register bundled Helvetica: {exc}. Using the configured fallback stack.",
                RuntimeWarning,
                stacklevel=2,
            )

    # Matplotlib falls back glyph by glyph only between families named in
    # font.family. A generic "sans-serif" resolves to one font, and Chinese
    # text then renders as boxes. Families that are not installed are left out
    # because each one logs a findfont warning for every text object.
    font_family = installed_font_families(FONT_FAMILY)
    if serializable and FONT_FAMILY[0] not in font_family:
        font_family.insert(0, FONT_FAMILY[0])  # printed settings always name the profile font

    prop_cycle = _cycler_expr("color", PALETTE)
    if not serializable and _cycler_factory is not None:
        prop_cycle = _cycler_factory("color", PALETTE)

    params = {
        "figure.dpi": 150,
        "savefig.dpi": 300,
        "savefig.format": "svg",
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.03,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.edgecolor": AXIS_COLOR,
        "axes.labelcolor": AXIS_COLOR,
        "axes.linewidth": AXIS_LINE_WIDTH,
        "axes.grid": False,
        "grid.color": GRID_COLOR,
        "grid.linewidth": GRID_LINE_WIDTH,
        "grid.linestyle": GRID_LINE_STYLE,
        "axes.spines.left": True,
        "axes.spines.right": True,
        "axes.spines.top": True,
        "axes.spines.bottom": True,
        "axes.prop_cycle": prop_cycle,
        "font.family": font_family,
        "font.sans-serif": FONT_FAMILY,
        "mathtext.fontset": MATH_FONTSET,
        "font.size": TICK_LABEL_SIZE,
        "axes.titlesize": AXIS_LABEL_SIZE,
        "axes.labelsize": AXIS_LABEL_SIZE,
        "xtick.labelsize": TICK_LABEL_SIZE,
        "ytick.labelsize": TICK_LABEL_SIZE,
        "legend.fontsize": LEGEND_FONT_SIZE,
        "legend.edgecolor": AXIS_COLOR,
        "lines.linewidth": LINE_WIDTH,
        "lines.markersize": MARKER_SIZE,
        "lines.markeredgewidth": MARKER_EDGE_WIDTH,
        "xtick.color": AXIS_COLOR,
        "ytick.color": AXIS_COLOR,
        "xtick.direction": "in",
        "ytick.direction": "in",
        "xtick.top": True,
        "ytick.right": True,
        "xtick.minor.visible": True,
        "ytick.minor.visible": True,
        "xtick.major.size": MAJOR_TICK_LENGTH,
        "ytick.major.size": MAJOR_TICK_LENGTH,
        "xtick.minor.size": MINOR_TICK_LENGTH,
        "ytick.minor.size": MINOR_TICK_LENGTH,
        "xtick.major.width": MAJOR_TICK_WIDTH,
        "ytick.major.width": MAJOR_TICK_WIDTH,
        "xtick.minor.width": MINOR_TICK_WIDTH,
        "ytick.minor.width": MINOR_TICK_WIDTH,
        "legend.frameon": False,
        # A legend drawn with a frame (matplotlib_legend_kwargs(outside=True))
        # is opaque white with the axis-box stroke.
        "legend.framealpha": 1.0,
        "pdf.fonttype": 42,
        "pdf.use14corefonts": False,
        "ps.fonttype": 42,
        "ps.useafm": False,
        "svg.fonttype": svg_fonttype,
    }
    if _rc_key_supported("legend.linewidth"):  # Matplotlib >= 3.10
        params["legend.linewidth"] = AXIS_LINE_WIDTH
    return params


def _rc_key_supported(key: str) -> bool:
    """Whether the installed Matplotlib knows an rcParams key (True without Matplotlib)."""

    try:
        from matplotlib import rcParams
    except ImportError:
        return True
    return key in rcParams


def matplotlib_legend_kwargs(outside: bool = False, n_items: int | None = None) -> dict[str, object]:
    """Return static Tao Style legend keyword arguments for Matplotlib.

    This is a fallback for direct ``ax.legend(**kwargs)`` calls: frameless
    inside, or a rounded frame outside right with its top edge flush with the
    axes box. Prefer apply_matplotlib_legend(), which looks for empty space
    inside the axes first and aligns outside frames with the axes box.

    The frame takes its opaque white fill and black 0.6 pt stroke from
    matplotlib_rcparams(). Matplotlib before 3.10 has no ``legend.linewidth``
    rcParam; there, call ``legend.get_frame().set_linewidth(AXIS_LINE_WIDTH)``.
    """

    if outside:
        ncol = 1
        if n_items is not None and n_items > LEGEND_OUTSIDE_MAX_ROWS:
            ncol = math.ceil(n_items / LEGEND_OUTSIDE_MAX_ROWS)
        return {
            "loc": "upper left",
            "bbox_to_anchor": (1.02, 1.0),
            "frameon": True,
            "fancybox": True,
            "ncol": ncol,
            "borderaxespad": 0.0,
        }
    return {"frameon": False}


def apply_matplotlib_grid(ax, enabled: bool = True):
    """Apply Tao Style's optional 2D major-tick grid to a Matplotlib axes.

    Grid lines are disabled by default in the style profile. When enabled,
    show only major-tick grid lines with a thin gray dotted stroke.
    """

    ax.grid(False, which="minor")
    ax.grid(
        enabled,
        which="major",
        color=GRID_COLOR,
        linestyle=GRID_LINE_STYLE,
        linewidth=GRID_LINE_WIDTH,
    )
    return ax


class OutsideLegend:
    """Artists of an axes-aligned outside legend: one frame plus column legends."""

    def __init__(self, side: str, frame, legends: list, title=None):
        self.side = side
        self.frame = frame
        self.legends = legends
        self.title = title

    @property
    def artists(self) -> list:
        return [self.frame, *self.legends, *([self.title] if self.title is not None else [])]

    def remove(self) -> None:
        for artist in self.artists:
            try:
                artist.remove()
            except (ValueError, NotImplementedError):
                pass


def apply_matplotlib_legend(
    ax,
    outside: bool | None = None,
    *,
    side: str | None = None,
    ordered: bool = False,
    clearance: float | None = None,
    headroom: bool = True,
    **kwargs,
):
    """Place a Tao Style legend by available space, not by entry count.

    outside=None (default): look for an empty region inside the axes box that
    holds the whole legend with ``clearance`` inches between every entry and
    the data (default 0.03 in). If one exists, draw a frameless inside legend
    there; otherwise draw an outside legend. Axis limits and the axes box are
    never changed to make room for legends with more than three entries.

    Legends with at most three entries prefer the inside, 0.09 in from the data
    by default, as one horizontally centered row or one column aligned to the
    top of the axes box (in a corner when free, otherwise centered in the free
    stretch along the top edge), never a partial grid such as two entries over
    one. If no
    such slot is free and ``headroom`` is true, the y limits grow by the
    smallest amount (at most 30% of the y span, snapped outward to the next
    tick) that frees one: at the top, or at the bottom for a centered row when
    that is clearly smaller and the lower limit is not a linear zero. Shared y
    axes and scales other than linear/log are never extended. Only when that
    fails, typically with very long labels, does the legend go outside. This is
    a preference, not a rule: if the inside result looks worse, pass
    ``outside=True``. Pass ``headroom=False`` to keep limits that carry
    meaning, such as a 0–1 probability range.

    Outside legends get a rounded black 0.6 pt frame. Top/bottom frames span
    exactly the axes-box width with entries on an equal-width grid read row by
    row; a right frame keeps its natural height with its top edge flush with
    the axes box. ``side`` forces "right", "top" or "bottom"; otherwise ordered
    parameter sweeps (``ordered=True``) and portrait axes prefer the right,
    compact categorical legends prefer the top (bottom when the top is busy),
    and long labels go below instead of widening the canvas.

    outside=False keeps the legend inside (best empty slot, else loc="best");
    outside=True skips the inside search. ``handles`` and ``labels`` select the
    entries as in ``ax.legend`` (e.g. proxy artists) for inside and outside
    legends alike, and ``title`` / ``title_fontsize`` give either kind a title
    (centred above the entries inside an outside frame). Other keyword
    arguments go to the inside ``ax.legend`` call only; passing ``loc`` places
    an inside legend there directly. Call after data, limits and labels are final; the legend is
    re-laid out automatically when set_fixed_axes_box() later resizes the axes.

    Returns the inside ``Legend``, an ``OutsideLegend``, or None without labels.
    """

    if side is not None and side not in LEGEND_SIDES:
        raise ValueError(f"side must be one of {LEGEND_SIDES}, got {side!r}")
    _restore_legend_headroom(ax)
    ax._tao_style_legend_request = {
        "outside": outside,
        "side": side,
        "ordered": ordered,
        "clearance": clearance,
        "headroom": headroom,
        "kwargs": dict(kwargs),
    }
    _clear_tao_legend(ax)
    handles, labels = _legend_entries(ax, kwargs.pop("handles", None), kwargs.pop("labels", None))
    if not labels:
        return None

    fig = ax.figure.canvas.figure  # the top-level figure, also for axes in a SubFigure
    if outside is not True and side is None:
        if "loc" in kwargs:
            legend = ax.legend(handles, labels, **{"frameon": False, **kwargs})
            ax._tao_style_legend_artists = [legend]
            return legend
        if len(labels) <= LEGEND_FEW_MAX_ENTRIES:
            few_clearance = LEGEND_FEW_CLEARANCE_IN if clearance is None else clearance
            slot = _few_entry_legend_slot(fig, ax, handles, labels, few_clearance, headroom, kwargs)
        else:
            inside_clearance = LEGEND_INSIDE_CLEARANCE_IN if clearance is None else clearance
            slot = _find_inside_legend_slot(fig, ax, handles, labels, inside_clearance, kwargs)
        if slot is not None:
            ncol, x_frac, y_frac, *extra = slot
            legend = ax.legend(
                handles,
                labels,
                **{
                    "frameon": False,
                    **kwargs,
                    **(extra[0] if extra else {}),
                    "ncol": ncol,
                    "loc": "lower left",
                    "bbox_to_anchor": (x_frac, y_frac),
                    "borderaxespad": 0.0,
                },
            )
            ax._tao_style_legend_artists = [legend]
            return legend
        if outside is False:
            legend = ax.legend(handles, labels, **{"frameon": False, "loc": "best", **kwargs})
            ax._tao_style_legend_artists = [legend]
            return legend

    title = kwargs.pop("title", None)
    title_fontsize = kwargs.pop("title_fontsize", None)
    if kwargs:
        warnings.warn(
            "apply_matplotlib_legend: keyword arguments other than handles, labels, title and "
            f"title_fontsize apply to inside legends only and were ignored for the outside legend: "
            f"{sorted(kwargs)}",
            stacklevel=2,
        )
    result = _draw_outside_legend(fig, ax, handles, labels, side=side, ordered=ordered,
                                  title=title, title_fontsize=title_fontsize)
    ax._tao_style_legend_artists = result.artists
    return result


def _legend_entries(ax, handles=None, labels=None):
    """Legend handles and labels as ``ax.legend`` would pick them: explicit
    handles (labels from the handles unless given), explicit labels for the
    axes' artists in drawing order, or the labelled artists of the axes."""

    if handles is None and labels is None:
        return ax.get_legend_handles_labels()
    from matplotlib.legend import _parse_legend_args

    parsed = _parse_legend_args([ax], handles=handles, labels=labels)
    return list(parsed[0]), list(parsed[1])


def _refresh_tao_legend(ax) -> None:
    """Re-run apply_matplotlib_legend after the axes box changed size."""

    request = getattr(ax, "_tao_style_legend_request", None)
    if request is None or not getattr(ax, "_tao_style_legend_artists", None):
        return
    apply_matplotlib_legend(
        ax,
        request["outside"],
        side=request["side"],
        ordered=request["ordered"],
        clearance=request["clearance"],
        headroom=request.get("headroom", True),
        **request["kwargs"],
    )


def _clear_tao_legend(ax) -> None:
    for artist in getattr(ax, "_tao_style_legend_artists", None) or []:
        try:
            artist.remove()
        except (ValueError, NotImplementedError):
            pass
    ax._tao_style_legend_artists = []
    if ax.get_legend() is not None:
        ax.get_legend().remove()


def _legend_em_px(fig) -> float:
    from matplotlib import rcParams
    from matplotlib.font_manager import FontProperties

    size_pt = FontProperties(size=rcParams["legend.fontsize"]).get_size_in_points()
    return size_pt * fig.dpi / 72.0


def _overlapping_axes(fig, ax, renderer):
    """Twin axes drawn over the same box (their data and labels belong to ax)."""

    box = ax.get_window_extent(renderer)
    twins = []
    for other in fig.axes:
        if other is ax:
            continue
        ob = other.get_window_extent(renderer)
        if all(abs(a - b) <= 1.5 for a, b in zip(ob.bounds, box.bounds)):
            twins.append(other)
    return twins


def _legend_data_mask(fig, ax):
    """Boolean mask (row 0 = bottom) of pixels drawn by data inside the axes box.

    Renders the figure once on a temporary Agg canvas with axis lines, ticks,
    grids, backgrounds and legends hidden, so lines, markers, fills, error bars,
    images and annotations of ax and its twins count as occupied.
    """

    import numpy as np
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    from matplotlib.legend import Legend

    original_canvas = fig.canvas
    renderer = _measuring_renderer(fig)
    hidden = []

    def hide(artist):
        hidden.append((artist, artist.get_visible()))
        artist.set_visible(False)

    for each in (ax, *_overlapping_axes(fig, ax, renderer)):
        for spine in each.spines.values():
            hide(spine)
        hide(each.xaxis)
        hide(each.yaxis)
        hide(each.patch)
        for child in each.child_axes:
            hide(child)
        for artist in each.get_children():
            if isinstance(artist, Legend):
                hide(artist)
    try:
        agg = FigureCanvasAgg(fig)
        agg.draw()
        rgba = np.asarray(agg.buffer_rgba()).copy()
        box = ax.get_window_extent(agg.get_renderer())
    finally:
        for artist, visible in hidden:
            artist.set_visible(visible)
        fig.set_canvas(original_canvas)

    height = rgba.shape[0]
    x0, x1 = int(math.floor(box.x0)), int(math.ceil(box.x1))
    r0, r1 = height - int(math.ceil(box.y1)), height - int(math.floor(box.y0))
    patch = rgba[max(r0, 0):max(r1, 0), max(x0, 0):max(x1, 0)]
    occupied = (patch[..., :3] < 250).any(axis=-1) & (patch[..., 3] > 0)
    return occupied[::-1]


def _integral_image(mask):
    import numpy as np

    table = np.zeros((mask.shape[0] + 1, mask.shape[1] + 1), dtype=np.int64)
    table[1:, 1:] = mask.astype(np.int64).cumsum(0).cumsum(1)
    return table


def _occupied_count(table, x0, y0, x1, y1) -> int:
    height, width = table.shape[0] - 1, table.shape[1] - 1
    x0, x1 = max(0, int(x0)), min(width, int(math.ceil(x1)))
    y0, y1 = max(0, int(y0)), min(height, int(math.ceil(y1)))
    if x1 <= x0 or y1 <= y0:
        return 0
    return int(table[y1, x1] - table[y0, x1] - table[y1, x0] + table[y0, x0])


def _entry_clearance(table, x, y, entries, cap) -> float:
    """Largest free margin (px, up to cap) around every legend entry; -1 if hit."""

    def hits(margin):
        return any(
            _occupied_count(table, x + a - margin, y + b - margin, x + c + margin, y + d + margin)
            for a, b, c, d in entries
        )

    if hits(0.0):
        return -1.0
    if not hits(cap):
        return cap
    low, high = 0.0, cap
    while high - low > 0.5:
        mid = (low + high) / 2.0
        if hits(mid):
            high = mid
        else:
            low = mid
    return low


def _inside_legend_geometry(fig, ax, handles, labels, ncol, kwargs):
    """Frameless legend size and its visible entry boxes (handle + text) in px,
    relative to the legend's lower-left corner. Empty grid cells stay free."""

    legend = ax.legend(handles, labels, **{"frameon": False, **kwargs, "ncol": ncol})
    renderer = _measuring_renderer(fig)
    box = legend.get_window_extent(renderer)
    texts = legend.get_texts()
    em = texts[0].get_fontsize() * fig.dpi / 72.0
    lead = (legend.handlelength + legend.handletextpad) * em
    entries = []
    for text in texts:
        t = text.get_window_extent(renderer)
        entries.append((t.x0 - lead - box.x0, t.y0 - box.y0, t.x1 - box.x0, t.y1 - box.y0))
    legend.remove()
    return box.width, box.height, entries


def _find_inside_legend_slot(fig, ax, handles, labels, clearance, kwargs):
    """Best empty inside slot touching the axes edges, as (ncol, x_frac, y_frac)."""

    import numpy as np

    kwargs = {k: v for k, v in kwargs.items() if k not in ("ncol", "loc", "bbox_to_anchor")}
    mask = _legend_data_mask(fig, ax)
    table = _integral_image(mask)
    height, width = mask.shape
    if width < 2 or height < 2:
        return None
    em = _legend_em_px(fig)
    inset = 0.5 * em  # Matplotlib's default borderaxespad
    minimum = clearance * fig.dpi
    cap = max(LEGEND_INSIDE_CLEARANCE_CAP_IN * fig.dpi, minimum)
    steps = 51

    best = None
    for ncol in range(1, min(LEGEND_INSIDE_MAX_COLUMNS, len(labels)) + 1):
        w, h, entries = _inside_legend_geometry(fig, ax, handles, labels, ncol, kwargs)
        if (w * h > LEGEND_INSIDE_MAX_AREA_FRAC * width * height
                or w > width - 2 * inset or h > height - 2 * inset):
            continue
        left, right = inset, width - inset - w
        bottom, top = inset, height - inset - h
        xs = np.linspace(left, right, steps)
        ys = np.linspace(bottom, top, steps)
        candidates = ([(x, top) for x in xs] + [(x, bottom) for x in xs]
                      + [(left, y) for y in ys] + [(right, y) for y in ys])
        for x, y in candidates:
            room = _entry_clearance(table, x, y, entries, cap)
            if room < minimum:
                continue
            # Roomier slots first, then slots nearer an axes corner, then fewer columns.
            corner = math.hypot(min(x - left, right - x) / width, min(y - bottom, top - y) / height)
            score = -room / cap + corner + 0.1 * (ncol - 1) + (0.02 if y < height / 2 else 0.0)
            if best is None or score < best[0]:
                best = (score, ncol, x, y)
    if best is None:
        return None
    _, ncol, x, y = best
    return ncol, x / width, y / height


# Small preference among few-entry layouts when slots are otherwise equal.
_FEW_LAYOUT_PENALTY = {"top-column": 0.0, "top-row": 0.02, "bottom-row": 0.10}


def _few_entry_legend_slot(fig, ax, handles, labels, clearance, headroom, kwargs):
    """Inside slot for a legend with at most three entries.

    Returns (ncol, x_frac, y_frac, extra_legend_kwargs) or None.

    Allowed layouts: one column top-aligned anywhere along the top edge
    (a corner when free, between data elsewhere), or one horizontally centered
    row at the top or bottom edge; never a partial grid. At the current limits
    the roomiest slot wins, then the one nearest an axes corner. Otherwise,
    with ``headroom``, the y limits grow by the smallest amount that frees a
    slot, and a centered row wins over a column there.
    """

    kwargs = {k: v for k, v in kwargs.items() if k not in ("ncol", "loc", "bbox_to_anchor")}
    n = len(labels)
    column = _inside_legend_geometry(fig, ax, handles, labels, 1, kwargs)
    row = column if n == 1 else _inside_legend_geometry(fig, ax, handles, labels, n, kwargs)
    inset = 0.5 * _legend_em_px(fig)  # Matplotlib's default borderaxespad
    row_kwargs = {}
    if n > 1 and "columnspacing" not in kwargs:
        box_width = ax.get_window_extent(_measuring_renderer(fig)).width
        if row[0] > box_width - 2 * inset:  # tighten the row to the outside-grid gap
            row_kwargs = {"columnspacing": LEGEND_GRID_CELL_GAP_EM}
            row = _inside_legend_geometry(fig, ax, handles, labels, n, {**kwargs, **row_kwargs})
    minimum = clearance * fig.dpi
    cap = max(LEGEND_INSIDE_CLEARANCE_CAP_IN * fig.dpi, minimum)

    def layouts(width, height):
        """(kind, ncol, x, y, entries, extra_kwargs) candidates in px."""
        import numpy as np

        out = []
        cw, ch, centries = column
        if cw <= width - 2 * inset and ch <= height - 2 * inset:
            top = height - inset - ch
            for x in np.linspace(inset, width - inset - cw, 51):  # top-aligned, sliding
                out.append(("top-column", 1, float(x), top, centries, {}))
        rw, rh, rentries = row
        if rw <= width - 2 * inset and rh <= height - 2 * inset:
            x = (width - rw) / 2.0
            out.append(("top-row", n, x, height - inset - rh, rentries, row_kwargs))
            out.append(("bottom-row", n, x, inset, rentries, row_kwargs))
        return out

    def free(kinds):
        """{kind: (score, ncol, x_frac, y_frac, extra_kwargs)}, best slot per kind."""
        mask = _legend_data_mask(fig, ax)
        height, width = mask.shape
        if width < 2 or height < 2:
            return {}
        table = _integral_image(mask)
        found = {}
        track = []  # (x, y, room) of every column position, left to right
        for kind, ncol, x, y, entries, extra in layouts(width, height):
            if kind not in kinds:
                continue
            room = _entry_clearance(table, x, y, entries, cap)
            if kind == "top-column":
                track.append((x, y, room))
            if room < minimum:
                continue
            w = column[0] if kind == "top-column" else row[0]
            corner = min(x - inset, width - inset - w - x) / width
            score = -min(room, cap) / cap + corner + _FEW_LAYOUT_PENALTY[kind]
            if kind not in found or score < found[kind][0]:
                found[kind] = (score, ncol, x / width, y / height, extra)
        if "top-column" in found:
            # Away from a corner, center the column in the free stretch it sits in.
            score, ncol, x_frac, y_frac, extra = found["top-column"]
            best = min(range(len(track)), key=lambda i: abs(track[i][0] / width - x_frac))
            if 0 < best < len(track) - 1:
                floor = max(minimum, track[best][2] - 1.0)
                lo = hi = best
                while lo > 0 and track[lo - 1][2] >= floor:
                    lo -= 1
                while hi < len(track) - 1 and track[hi + 1][2] >= floor:
                    hi += 1
                if lo > 0 and hi < len(track) - 1:  # a stretch reaching a corner keeps the corner pull
                    mid = (lo + hi) // 2
                    found["top-column"] = (score, ncol, track[mid][0] / width, y_frac, extra)
        return found

    found = free(_FEW_LAYOUT_PENALTY)
    if found:
        kind = min(found, key=lambda k: found[k][0])
        return found[kind][1:]
    if not headroom:
        return None
    scale = ax.get_yscale()
    if scale not in ("linear", "log") or len(ax.get_shared_y_axes().get_siblings(ax)) > 1:
        return None

    log = scale == "log"
    original = tuple(ax.get_ylim())
    autoscale = ax.get_autoscaley_on()
    if log and min(original) <= 0:
        return None
    lo, hi = (math.log10(v) if log else float(v) for v in original)  # screen bottom, top
    span = hi - lo
    if not (math.isfinite(span) and span):
        return None

    def to_data(v):
        return 10.0 ** v if log else v

    def extend(side, frac):
        return (lo, hi + frac * span) if side == "top" else (lo - frac * span, hi)

    def fits(side, frac, names):
        a, b = extend(side, frac)
        ax.set_ylim(to_data(a), to_data(b))
        return bool(free(names))

    options = [("top", ("top-row", "top-column"))]
    if log or original[0] != 0:  # keep a linear zero baseline
        options.append(("bottom", ("bottom-row",)))
    best = None
    for side, names in options:
        if not fits(side, LEGEND_FEW_MAX_HEADROOM, names):
            continue
        low, high = 0.0, LEGEND_FEW_MAX_HEADROOM
        for _ in range(7):
            mid = 0.5 * (low + high)
            if fits(side, mid, names):
                high = mid
            else:
                low = mid
        if best is None or high < best[1] - 0.02:  # the top unless the bottom needs clearly less
            best = (side, high, names)
    if best is None:
        ax.set_ylim(original)
        ax.set_autoscaley_on(autoscale)
        return None

    side, frac, names = best
    a, b = extend(side, frac)
    ax.set_ylim(to_data(a), to_data(b))
    if side == "top":
        b = _snap_axis_limit(ax, b, b - a, log)
    else:
        a = _snap_axis_limit(ax, a, a - b, log)
    ax.set_ylim(to_data(a), to_data(b))
    found = free(names)
    if not found:  # snapping only adds room, but stay safe
        a, b = extend(side, frac)
        ax.set_ylim(to_data(a), to_data(b))
        found = free(names)
    ax._tao_style_legend_headroom = (original, tuple(ax.get_ylim()), autoscale)
    kind = next(k for k in names if k in found)  # a centered row first
    return found[kind][1:]


def _snap_axis_limit(ax, value, direction, log):
    """Move a y limit (data or log10 units) outward to the nearest minor or major tick.

    ``direction`` is the signed distance from the other limit to ``value``.
    """

    import numpy as np

    scale = max(1.0, abs(value))
    if log:  # ticks of the whole axis: a wide one has none between the decades
        lo, hi = sorted((value - direction, value + math.copysign(1.0, direction)))
        ticks = []
        for locator in (ax.yaxis.get_major_locator(), ax.yaxis.get_minor_locator()):
            try:
                values = locator.tick_values(10.0 ** lo, 10.0 ** hi)
            except Exception:
                continue
            ticks.extend(math.log10(v) for v in values if v > 0)
    else:
        step = None
        for locator in (ax.yaxis.get_minor_locator(), ax.yaxis.get_major_locator()):
            try:
                locs = np.sort(np.asarray(locator(), dtype=float))
            except Exception:
                continue
            if locs.size >= 2:
                step = float(np.min(np.diff(locs)))
                break
        if not step:
            return value
        ticks = [round(math.floor(value / step) * step, 12), round(math.ceil(value / step) * step, 12)]
    outward = [t for t in ticks if (t - value) * direction >= -1e-9 * scale]
    if not outward:
        return value
    return min(outward, key=lambda t: abs(t - value))


def _restore_legend_headroom(ax) -> None:
    """Undo a y-limit extension made for a short legend, unless limits changed since."""

    state = getattr(ax, "_tao_style_legend_headroom", None)
    if state is None:
        return
    ax._tao_style_legend_headroom = None
    original, extended, autoscale = state
    current = ax.get_ylim()
    if all(math.isclose(c, e, rel_tol=1e-9, abs_tol=1e-12) for c, e in zip(current, extended)):
        ax.set_ylim(original)
        ax.set_autoscaley_on(autoscale)


def _legend_entry_sizes(fig, ax, handles, labels):
    """Widths of single frameless entries and the tallest row height, in px."""

    from matplotlib.legend import Legend

    probes = []
    for handle, label in zip(handles, labels):
        probe = Legend(ax, [handle], [label], frameon=False, borderpad=0, borderaxespad=0)
        ax.add_artist(probe)
        probes.append(probe)
    renderer = _measuring_renderer(fig)
    extents = [probe.get_window_extent(renderer) for probe in probes]
    for probe in probes:
        probe.remove()
    return [e.width for e in extents], max(e.height for e in extents)


def _axes_outer_extents(fig, ax, renderer):
    """Right/top/bottom extents (px) of labels that belong to ax's own box.

    Uses titles, axis labels, tick labels, secondary axes and twins, but not
    a tick label that merely overhangs a corner of the box.
    """

    box = ax.get_window_extent(renderer)
    right, top, bottom = box.x1, box.y1, box.y0
    group = [ax, *_overlapping_axes(fig, ax, renderer)]
    for each in group:
        bbox = each.yaxis.get_tightbbox(renderer)
        if bbox is not None and each is not ax:
            right = max(right, bbox.x1)
        bbox = each.xaxis.get_tightbbox(renderer)
        if bbox is not None:
            top = max(top, bbox.y1)
            bottom = min(bottom, bbox.y0)
        for title in (each.title, getattr(each, "_left_title", None), getattr(each, "_right_title", None)):
            if title is not None and title.get_visible() and title.get_text():
                top = max(top, title.get_window_extent(renderer).y1)
        for child in each.child_axes:
            bbox = child.get_tightbbox(renderer)
            if bbox is None:
                continue
            if bbox.x1 > box.x1 + 1:
                right = max(right, bbox.x1)
            if bbox.y1 > box.y1 + 1:
                top = max(top, bbox.y1)
            if bbox.y0 < box.y0 - 1:
                bottom = min(bottom, bbox.y0)
    if ax.yaxis.get_label_position() == "right" or ax.yaxis.get_ticks_position() == "right":
        bbox = ax.yaxis.get_tightbbox(renderer)
        if bbox is not None:
            right = max(right, bbox.x1)
    return right, top, bottom


def _blocked_legend_sides(fig, ax, renderer):
    """Sides next to ax occupied by other axes such as colorbars or panels."""

    box = ax.get_window_extent(renderer)
    skip = {id(ax), *(id(a) for a in _overlapping_axes(fig, ax, renderer)),
            *(id(c) for c in ax.child_axes)}
    blocked = {"right": False, "top": False, "bottom": False}
    for other in fig.axes:
        if id(other) in skip:
            continue
        ob = other.get_window_extent(renderer)
        overlaps_rows = ob.y0 < box.y1 and ob.y1 > box.y0
        overlaps_cols = ob.x0 < box.x1 and ob.x1 > box.x0
        if overlaps_rows and ob.x0 >= box.x1 - 1:
            blocked["right"] = True
        if overlaps_cols and ob.y0 >= box.y1 - 1:
            blocked["top"] = True
        if overlaps_cols and ob.y1 <= box.y0 + 1:
            blocked["bottom"] = True
    return blocked


def _row_major_columns(n: int, ncol: int) -> tuple[list[list[int]], int]:
    rows = math.ceil(n / ncol)
    columns = [[r * ncol + c for r in range(rows) if r * ncol + c < n] for c in range(ncol)]
    return columns, rows


def _grid_legend_layout(widths, axes_width, em):
    """Most equal-width grid columns that fit the axes width, rows balanced."""

    n = len(widths)
    pad = LEGEND_FRAME_PAD_EM * em
    ncol = 1
    for candidate in range(n, 0, -1):
        columns, _ = _row_major_columns(n, candidate)
        cell = (axes_width - 2 * pad) / candidate
        widest = max(max(widths[i] for i in column) for column in columns)
        if widest + LEGEND_GRID_CELL_GAP_EM * em <= cell:
            ncol = candidate
            break
    if n <= LEGEND_FEW_MAX_ENTRIES and ncol < n:
        ncol = 1  # a short legend is one full row or one column, never two over one
    rows = math.ceil(n / ncol)
    return math.ceil(n / rows), rows


def _right_legend_layout(n, row_h, axes_height, em, spacing):
    pad = LEGEND_FRAME_PAD_EM * em
    rows_fit = max(1, int((axes_height - 2 * pad + spacing) // (row_h + spacing)))
    ncol = math.ceil(n / rows_fit)
    rows = math.ceil(n / ncol)
    columns = [list(range(c * rows, min((c + 1) * rows, n))) for c in range(ncol)]
    return [c for c in columns if c], rows


def _choose_outside_side(box, widths, right_width, ordered, top_busy, blocked, em):
    right_frac = right_width / box.width
    portrait = box.height > 1.05 * box.width
    if (ordered or portrait) and right_frac <= LEGEND_RIGHT_MAX_WIDTH_FRAC_ORDERED and not blocked["right"]:
        return "right"
    _, rows = _grid_legend_layout(widths, box.width, em)
    if rows <= LEGEND_TOP_MAX_ROWS:
        if not top_busy:
            return "top"
        if not blocked["bottom"]:
            return "bottom"
    if right_frac <= LEGEND_RIGHT_MAX_WIDTH_FRAC and not blocked["right"]:
        return "right"
    if not blocked["bottom"]:
        return "bottom"
    if not blocked["right"]:
        return "right"
    return "top"


def _draw_outside_legend(fig, ax, handles, labels, *, side=None, ordered=False, title=None,
                         title_fontsize=None) -> OutsideLegend:
    from matplotlib import rcParams
    from matplotlib.legend import Legend
    from matplotlib.patches import FancyBboxPatch

    n = len(labels)
    widths, row_h = _legend_entry_sizes(fig, ax, handles, labels)
    renderer = _measuring_renderer(fig)
    box = ax.get_window_extent(renderer)
    em = _legend_em_px(fig)
    pad = LEGEND_FRAME_PAD_EM * em
    spacing_em = float(rcParams["legend.labelspacing"])
    spacing = spacing_em * em
    right_extent, top_extent, bottom_extent = _axes_outer_extents(fig, ax, renderer)

    # Optional title: its own row, centred above the entries inside the frame.
    # Measured with a temporary text, drawn once the frame is placed.
    title_size = title_w = title_block = 0.0
    if title:
        title_size = title_fontsize or rcParams["legend.title_fontsize"] or rcParams["legend.fontsize"]
        probe = ax.text(0, 0, str(title), transform=ax.transAxes, fontsize=title_size)
        extent = probe.get_window_extent(renderer)
        probe.remove()
        title_w, title_block = extent.width, extent.height + spacing

    right_columns, right_rows = _right_legend_layout(n, row_h, box.height, em, spacing)
    right_widths = [max(widths[i] for i in column) for column in right_columns]
    right_width = (sum(right_widths) + LEGEND_RIGHT_COLUMN_GAP_EM * em * (len(right_columns) - 1)
                   + 2 * pad)
    if side is None:
        top_busy = top_extent > box.y1 + 0.06 * fig.dpi
        blocked = _blocked_legend_sides(fig, ax, renderer)
        top_busy = top_busy or blocked["top"]
        side = _choose_outside_side(box, widths, right_width, ordered, top_busy, blocked, em)

    def fx(px):
        return (px - box.x0) / box.width

    def fy(px):
        return (px - box.y0) / box.height

    legends = []

    def add_column(indices, x_px, top_px):
        legend = Legend(
            ax,
            [handles[i] for i in indices],
            [labels[i] for i in indices],
            loc="upper left",
            bbox_to_anchor=(fx(x_px), fy(top_px)),
            bbox_transform=ax.transAxes,
            frameon=False,
            borderpad=0,
            borderaxespad=0,
            labelspacing=spacing_em,
        )
        legend.set_zorder(5)
        ax.add_artist(legend)
        legends.append(legend)

    if side == "right":
        frame_h = title_block + right_rows * row_h + (right_rows - 1) * spacing + 2 * pad
        frame_w = max(right_width, title_w + 2 * pad)
        x0 = right_extent + LEGEND_OUTSIDE_GAP_RIGHT_IN * fig.dpi
        y0 = box.y1 - frame_h  # natural height, top edge flush with the axes box
        x = x0 + pad
        for column, column_width in zip(right_columns, right_widths):
            add_column(column, x, box.y1 - pad - title_block)
            x += column_width + LEGEND_RIGHT_COLUMN_GAP_EM * em
    else:
        ncol, _ = _grid_legend_layout(widths, box.width, em)
        columns, rows = _row_major_columns(n, ncol)
        widest = max(max(widths[i] for i in column) for column in columns)
        frame_w = max(box.width, ncol * (widest + LEGEND_GRID_CELL_GAP_EM * em) + 2 * pad,
                      title_w + 2 * pad)
        frame_h = title_block + rows * row_h + (rows - 1) * spacing + 2 * pad
        x0 = box.x0 + (box.width - frame_w) / 2.0
        if side == "top":
            y0 = top_extent + LEGEND_OUTSIDE_GAP_TOP_BOTTOM_IN * fig.dpi
        else:
            y0 = bottom_extent - LEGEND_OUTSIDE_GAP_TOP_BOTTOM_IN * fig.dpi - frame_h
        cell = (frame_w - 2 * pad) / ncol
        offset = (cell - widest) / 2.0  # one offset for all cells keeps handles on a grid
        for c, column in enumerate(columns):
            add_column(column, x0 + pad + c * cell + offset, y0 + frame_h - pad - title_block)

    # Rounded corners like Matplotlib's own legend frame. The patch lives in
    # axes coordinates, so express the radius in x units and let
    # mutation_aspect give the same physical radius vertically.
    radius = LEGEND_FRAME_ROUNDING_EM * em
    frame = FancyBboxPatch(
        (fx(x0), fy(y0)),
        frame_w / box.width,
        frame_h / box.height,
        boxstyle="round,pad=0,rounding_size=1",
        mutation_scale=radius / box.width,
        mutation_aspect=box.width / box.height,
        transform=ax.transAxes,
        clip_on=False,
        facecolor="white",
        edgecolor=AXIS_COLOR,
        linewidth=AXIS_LINE_WIDTH,
        zorder=4.9,
    )
    ax.add_patch(frame)
    title_artist = None
    if title:
        title_artist = ax.text(fx(x0 + frame_w / 2.0), fy(y0 + frame_h - pad), str(title),
                               transform=ax.transAxes, ha="center", va="top", fontsize=title_size,
                               clip_on=False, zorder=5)
    return OutsideLegend(side, frame, legends, title_artist)


def base10_log_tick_label(value: float, _position=None) -> str:
    """Return a plain-text log tick label: 10⁻⁶ for a decade, 2×10⁻⁶ between decades."""

    if value <= 0:
        return ""

    mantissa, exponent = f"{value:.5e}".split("e")
    decade = "10" + str(int(exponent)).translate(SUPERSCRIPT_TRANSLATION)
    return decade if float(mantissa) == 1 else f"{float(mantissa):g}×{decade}"


def log10_tick_values(
    vmin: float, vmax: float, room: float = 9, stretch: float = 1.25
) -> tuple[list[float], list[float]]:
    """Return the (labelled, unlabelled) tick values of a base-10 log axis.

    With two or more decades in view only decades are labelled: all of them,
    or every n-th one when they would crowd the axis, the others then being
    the unlabelled ticks. With fewer, multiples of a decade are labelled too:
    2 and 5, then further ones until three labels show. A range too narrow
    for those gets evenly spaced values, so the axis always shows numbers.

    ``room`` is the axis length in units of the space one decade label needs;
    a label such as 2×10⁻³ needs ``stretch`` times that space.
    """

    if min(vmin, vmax) <= 0:
        return [], []
    room = max(room, 2)
    lo, hi = sorted((math.log10(vmin), math.log10(vmax)))
    first, last = math.ceil(lo - 1e-9), math.floor(hi + 1e-9)
    decades = [10.0 ** k for k in range(first, last + 1)]

    step = min(math.ceil((hi - lo) / room), len(decades) - 1)
    if step > 1:
        start = -first % step  # exponents divisible by the step, such as 10⁻⁴, 10⁻², 10⁰
        if start + step >= len(decades):
            start = 0
        return decades[start::step], [v for i, v in enumerate(decades) if (i - start) % step]

    multiples = {
        digit * 10.0 ** k: digit
        for k in range(math.floor(lo), last + 1)
        for digit in range(2, 10)
        if lo - 1e-9 <= k + math.log10(digit) <= hi + 1e-9
    }
    labelled = list(decades)
    if len(decades) < 2:
        spacing = stretch * (hi - lo) / room
        for digits in LOG_LABEL_DIGITS:
            for value, digit in multiples.items():
                if digit in digits and all(abs(math.log10(value / v)) >= spacing for v in labelled):
                    labelled.append(value)
            if len(labelled) >= 3:
                break
        else:
            labelled = max(labelled, _even_log_ticks(lo, hi, spacing * stretch), key=len)
    return sorted(labelled), [value for value in multiples if value not in labelled]


def _even_log_ticks(lo: float, hi: float, spacing: float) -> list[float]:
    """Multiples of a round step between 10**lo and 10**hi, at least ``spacing`` decades apart.

    Where even the coarsest step is too dense, only its outermost two values stay.
    """

    vmin, vmax = 10.0 ** lo, 10.0 ** hi
    ticks: list[float] = []
    for intervals in range(6, 0, -1) if vmax > vmin else ():
        rough = (vmax - vmin) / intervals
        power = 10.0 ** math.floor(math.log10(rough))
        step = next(m * power for m in (1, 2, 5, 10) if m * power >= rough * (1 - 1e-9))
        inside = [i * step for i in range(math.ceil(vmin / step - 1e-6), math.floor(vmax / step + 1e-6) + 1)]
        if len(inside) < 2:
            break
        ticks = inside
        if all(math.log10(b / a) >= spacing for a, b in zip(ticks, ticks[1:])):
            return ticks
    return ticks[:1] + ticks[-1:]


def _log10_locator(minor: bool):
    """Matplotlib locator for the labelled or unlabelled ticks of log10_tick_values()."""

    import numpy as np
    from matplotlib.ticker import LogLocator

    class Log10Locator(LogLocator):
        def tick_values(self, vmin, vmax):
            room, stretch = 9, 1.25
            if self.axis is not None:
                room = self.axis.get_tick_space()
                if self.axis.axis_name == "y":
                    stretch = 1.0  # stacked labels only need their height
            return np.array(log10_tick_values(vmin, vmax, room, stretch)[1 if minor else 0])

        def __reduce__(self):  # a class defined in a function cannot be pickled by name
            return _log10_locator, (minor,), self.__dict__

    return Log10Locator(base=10)


def apply_matplotlib_log10_axis(ax, axis: str = "y"):
    """Apply Tao Style base-10 log ticks and labels to a Matplotlib axis.

    Ticks follow the current limits (log10_tick_values), so the limits may
    still change after this call.
    """

    from matplotlib.ticker import FuncFormatter, NullFormatter

    if axis == "x":
        ax.set_xscale("log")
        target_axis = ax.xaxis
    elif axis == "y":
        ax.set_yscale("log")
        target_axis = ax.yaxis
    else:
        raise ValueError("axis must be 'x' or 'y'")

    target_axis.set_major_locator(_log10_locator(minor=False))
    target_axis.set_minor_locator(_log10_locator(minor=True))
    target_axis.set_major_formatter(FuncFormatter(base10_log_tick_label))
    target_axis.set_minor_formatter(NullFormatter())
    return target_axis


def normalize_histogram_y_mode(mode: str) -> str:
    """Return a validated Tao Style histogram y-axis mode."""

    normalized = mode.strip().lower().replace("-", "_")
    aliases = {
        "counts": "count",
        "raw_count": "count",
        "raw_counts": "count",
        "density": "probability_density",
        "pdf": "probability_density",
        "probability_density": "probability_density",
        "normalized_density": "probability_density",
        "normalised_density": "probability_density",
    }
    normalized = aliases.get(normalized, normalized)
    if normalized not in HISTOGRAM_Y_MODES:
        allowed = ", ".join(HISTOGRAM_Y_MODES)
        raise ValueError(f"Unknown histogram y-axis mode {mode!r}. Allowed: {allowed}")
    return normalized


def histogram_ylabel(mode: str, unit: str = "Unit") -> str:
    """Return the y-axis label for a Tao Style histogram mode."""

    normalized = normalize_histogram_y_mode(mode)
    if normalized == "count":
        return "Count"
    return f"Probability Density [1/{unit}]"


def histogram_density(mode: str) -> bool:
    """Return the Matplotlib density flag for a Tao Style histogram mode."""

    normalized = normalize_histogram_y_mode(mode)
    return normalized == "probability_density"


def histogram_kwargs(mode: str) -> dict[str, bool]:
    """Return Matplotlib hist keyword arguments for a Tao Style y-axis mode."""

    return {"density": histogram_density(mode)}


def plot_matplotlib_histogram(
    ax,
    data,
    bins,
    mode: str = "count",
    *,
    unit: str = "Unit",
    color: str = PALETTE[0],
    label: str | None = None,
    fill_alpha: float = HISTOGRAM_FILL_ALPHA,
    linewidth: float = LINE_WIDTH,
    **kwargs,
):
    """Draw a Tao Style histogram as bin-edge steps with light fill.

    ``mode`` is "count" (raw bin counts) or "probability_density".
    """

    base_kwargs = histogram_kwargs(mode)
    base_kwargs.update(kwargs)
    fill = ax.hist(
        data,
        bins=bins,
        histtype="stepfilled",
        facecolor=color,
        edgecolor="none",
        alpha=fill_alpha,
        label=None,
        **base_kwargs,
    )
    outline = ax.hist(
        data,
        bins=bins,
        histtype="step",
        color=color,
        linewidth=linewidth,
        label=label,
        **base_kwargs,
    )
    ax.set_ylabel(histogram_ylabel(mode, unit=unit))
    return fill, outline


def apply_matplotlib_3d_style(
    ax,
    *,
    xlabel: str = "X",
    ylabel: str = "Y",
    zlabel: str = "Z",
    labelpad: float = -3.0,
    zlabelpad: float | None = -6.0,
    tick_pad: float = -1.5,
    zoom: float | None = 1.2,
    max_ticks: int | None = 5,
    projection: str = "ortho",
    zaxis_side: str = "left",
):
    """Apply Tao typography to Matplotlib's default 3D axes style.

    Z axis line, ticks and label default to the screen-left side. Set the
    view angle before calling; reapply set_matplotlib_3d_zaxis_side() after
    changing the view. Pass zaxis_side="default" to keep native placement.

    The Z axis title needs a tighter pad than X/Y: Matplotlib offsets each
    axis title from the outer edge of its tick labels, and Z tick numbers
    are horizontal text whose width, not height, sets that edge, so a
    uniform labelpad leaves the Z title visually far from its numbers.
    ``zlabelpad`` defaults tighter than ``labelpad``; pass None to reuse
    ``labelpad``. Keeping Z tick text short via unit scaling also narrows
    the gap.

    Orthographic projection is the Tao Style default: the vertical Z axis
    stays vertical on screen and heights remain comparable along the depth
    direction. Pass projection="persp" (optionally with a larger
    focal_length via ax.set_proj_type) only for presentation-style depth.

    Space is reclaimed in layers rather than with aggressive negative padding:
    ``zoom`` enlarges the axes rectangle (via _enlarge_3d_axes; outer
    whitespace is removed by content-adaptive cropping at save time),
    ``max_ticks`` limits major-tick density so tick text stays short, and the
    mild negative pads close the remaining gap. Minor ticks are off, because
    mplot3d draws a pane grid line at each of them. The zoom and pad defaults are
    starting values; verify them at the final view angle and label length.
    Where a title would touch its own tick labels, save_adaptive_figure() and
    add_matplotlib_3d_colorbar() raise that title's labelpad automatically.
    ``zoom`` uses axes enlargement rather than set_box_aspect(zoom=) on
    purpose: the latter grows the box inside the same axes rectangle, which
    then cuts off data near the box corners.

    The three inner panes are transparent with black edges, so the box reads
    as a wireframe. Call add_matplotlib_3d_box_edge() afterwards to stroke the
    pane edges Matplotlib skips.

    For equal-unit spatial data where X, Y, and Z require true scale, call
    set_equal_xyz_box_aspect() after this function and after setting limits.
    """

    if projection:
        ax.set_proj_type(projection)

    if zoom is not None and zoom != 1.0:
        _enlarge_3d_axes(ax, zoom)

    from matplotlib.ticker import MaxNLocator, NullLocator

    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        if max_ticks is not None:
            axis.set_major_locator(MaxNLocator(max_ticks))
        axis.set_minor_locator(NullLocator())  # mplot3d draws a grid line at minor ticks too

    ax.set_xlabel(xlabel, labelpad=labelpad)
    ax.set_ylabel(ylabel, labelpad=labelpad)
    ax.set_zlabel(zlabel, labelpad=labelpad if zlabelpad is None else zlabelpad)
    ax.tick_params(labelsize=TICK_LABEL_SIZE, colors=AXIS_COLOR, pad=tick_pad)
    ax.grid(True)

    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        try:
            # Transparent inner panes with a black edge: the three faces read
            # as a wireframe box rather than shaded panels. Any other alpha
            # would override the transparent face, which then hides half of
            # the edges behind it. add_matplotlib_3d_box_edge strokes the one
            # edge Matplotlib skips on each pane, so the box closes.
            axis.pane.set_alpha(None)
            axis.pane.set_facecolor((1.0, 1.0, 1.0, 0.0))
            axis.pane.set_edgecolor(AXIS_COLOR)
            axis.pane.set_linewidth(AXIS_LINE_WIDTH)
        except AttributeError:
            pass
        try:
            axis.line.set_color(AXIS_COLOR)
            axis.line.set_linewidth(AXIS_LINE_WIDTH)
        except AttributeError:
            pass
        try:
            axis._axinfo["grid"]["color"] = (0.62, 0.62, 0.62, 1.0)
            axis._axinfo["grid"]["linestyle"] = ":"
            axis._axinfo["grid"]["linewidth"] = 0.2
            axis._axinfo["tick"]["inward_factor"] = 0.0
            axis._axinfo["tick"]["outward_factor"] = 0.2
        except (AttributeError, KeyError):
            pass

    for label in (ax.xaxis.label, ax.yaxis.label, ax.zaxis.label):
        label.set_size(AXIS_LABEL_SIZE)
        label.set_color(AXIS_COLOR)

    set_matplotlib_3d_zaxis_side(ax, zaxis_side)
    return ax


def _3d_title_gaps(ax, renderer) -> dict:
    """Smallest gap (px) between each visible 3D axis title and its own tick
    labels, keyed by axis; negative values overlap."""

    gaps = {}
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        label = axis.label
        if not (axis.get_visible() and label.get_visible() and label.get_text()):
            continue
        title = label.get_window_extent(renderer)
        lo, hi = sorted(axis.get_view_interval())
        tolerance = 1e-9 * max(abs(lo), abs(hi), 1.0)
        nearest = None
        # Read majorTicks directly: get_ticklabels() reruns the 2D tick update,
        # which resets the projected label positions of the last draw.
        for tick in axis.majorTicks:
            text, loc = tick.label1, tick.get_loc()
            if loc is None or not lo - tolerance <= loc <= hi + tolerance:
                continue
            if not (text.get_visible() and text.get_text()):
                continue
            box = text.get_window_extent(renderer)
            gap = max(box.x0 - title.x1, title.x0 - box.x1, box.y0 - title.y1, title.y0 - box.y1)
            nearest = gap if nearest is None else min(nearest, gap)
        if nearest is not None:
            gaps[axis] = nearest
    return gaps


def separate_matplotlib_3d_axis_titles(
    ax,
    *,
    min_gap_pt: float = AXIS_TITLE_3D_MIN_GAP_PT,
    step: float = 1.0,
    max_extra: float = 6.0,
) -> dict[str, float]:
    """Push 3D axis titles outward until they clear their own tick labels.

    mplot3d centers each axis title on its axis, so with the compact negative
    labelpad a tick label near the middle of an axis can touch the title (an
    "X" beside "0.0" reads like X⁰·⁰). A title closer than ``min_gap_pt`` to
    one of its tick labels gets ``step`` more labelpad at a time, at most
    ``max_extra``, until it clears; otherwise it keeps the widest gap found.
    Titles that already clear are left alone. Run it once the view, limits
    and box aspect are final; add_matplotlib_3d_colorbar() and
    save_adaptive_figure() call it. Returns {axis name: new labelpad} for the
    titles it moved; 2D and hidden 3D axes are skipped.
    """

    if getattr(ax, "name", None) != "3d" or not getattr(ax, "_axis3don", True):
        return {}
    fig = ax.figure
    min_gap = min_gap_pt * fig.dpi / 72.0
    gaps = _3d_title_gaps(ax, _measuring_renderer(fig))
    start = {axis: axis.labelpad for axis, gap in gaps.items() if gap < min_gap}
    best = {axis: (axis.labelpad, gaps[axis]) for axis in start}
    pending = set(start)
    for k in range(1, int(round(max_extra / step)) + 1):
        if not pending:
            break
        for axis in pending:
            axis.labelpad = start[axis] + k * step
        gaps = _3d_title_gaps(ax, _measuring_renderer(fig))
        for axis in list(pending):
            gap = gaps.get(axis)
            if gap is not None and gap > best[axis][1]:
                best[axis] = (axis.labelpad, gap)
            if gap is None or gap >= min_gap:
                pending.discard(axis)
    moved = {}
    for axis, (pad, _) in best.items():
        axis.labelpad = pad
        if pad != start[axis]:
            moved[axis.axis_name] = pad
    ax.stale = True
    return moved


def set_matplotlib_3d_zaxis_side(ax, side: str = "left"):
    """Place Z axis, tick labels and title on a screen side at the current view.

    Native lower/upper positions (Matplotlib >=3.8) are not screen-left/right
    across all azimuths, so compare their rendered projections. Older versions
    use the two instance-local juggled edge orders instead. Two canvas draws
    allow the native renderer to position text and ticks without monkeypatching
    draw methods or changing the data/camera. Reapply after changing the view.
    """
    if side not in {"left", "right", "default"}:
        raise ValueError("zaxis_side must be 'left', 'right', or 'default'")

    axis = ax.zaxis
    native_positions = hasattr(axis, "_tick_position")

    def select(position):
        if native_positions:
            axis.set_ticks_position(position)
            axis.set_label_position(position)
        else:
            # Per-axis state; do not modify Axis._AXINFO shared by other plots.
            axis._axinfo["juggled"] = position

    if side == "default":
        select("default" if native_positions else (0, 2, 1))
        return ax

    candidates = ("lower", "upper") if native_positions else ((0, 2, 1), (1, 2, 0))
    projected = []
    for position in candidates:
        select(position)
        _measuring_renderer(ax.figure)  # draw, so the axis line is projected
        points = axis.line.get_transform().transform(axis.line.get_xydata())
        projected.append((float(points[:, 0].mean()), position))
    choose = min if side == "left" else max
    select(choose(projected, key=lambda item: item[0])[1])
    ax.stale = True
    return ax


def _enlarge_3d_axes(ax, scale: float):
    """Enlarge the 3D axes rectangle about its center to reclaim whitespace.

    Used instead of set_box_aspect(zoom=), which grows the box inside the same
    axes rectangle and cuts off data near the box corners. The enlarged
    rectangle may extend past the figure edges; save_adaptive_figure() crops
    to the drawn content.
    """

    pos = ax.get_position()
    cx = pos.x0 + pos.width / 2.0
    cy = pos.y0 + pos.height / 2.0
    new_w = pos.width * scale
    new_h = pos.height * scale
    ax.set_position([cx - new_w / 2.0, cy - new_h / 2.0, new_w, new_h])
    return ax


def add_matplotlib_3d_box_edge(
    ax,
    fig=None,
    *,
    color: str = AXIS_COLOR,
    linewidth: float = AXIS_LINE_WIDTH,
):
    """Close the 3D wireframe box by stroking all four edges of each pane.

    Matplotlib draws each pane as an open outline that skips one edge, so at
    many view angles a vertical box edge is missing. The panes follow the
    view, so the box stays closed when the view angle changes later. ``fig``
    is not needed; it is accepted so that existing calls keep working.
    """

    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.pane.set_closed(True)
        axis.pane.set_edgecolor(color)
        axis.pane.set_linewidth(linewidth)
    return ax


def set_equal_xyz_box_aspect(
    ax,
    *,
    xlim: tuple[float, float] | None = None,
    ylim: tuple[float, float] | None = None,
    zlim: tuple[float, float] | None = None,
    zoom: float = 1.0,
):
    """Set the 3D box aspect so one data unit has equal visual length on X, Y, and Z.

    Use for equal-unit 3D data where X, Y, and Z all represent comparable
    physical lengths, positions, spatial coordinates, or geometry dimensions
    that require true scale. Matplotlib's default box stretches each axis
    independently and distorts such data. Call this after setting the
    displayed limits and after apply_matplotlib_3d_style(), because both set
    the box aspect.

    ``zoom`` defaults to 1.0 (ratio only, no scaling): reclaim whitespace by
    enlarging the axes rectangle via apply_matplotlib_3d_style's ``zoom`` (or
    _enlarge_3d_axes) instead, because a larger box zoom cuts off data near
    the box corners.
    """

    if xlim is None:
        xlim = ax.get_xlim3d()
    else:
        ax.set_xlim3d(*xlim)
    if ylim is None:
        ylim = ax.get_ylim3d()
    else:
        ax.set_ylim3d(*ylim)
    if zlim is None:
        zlim = ax.get_zlim3d()
    else:
        ax.set_zlim3d(*zlim)

    ranges = (
        abs(float(xlim[1]) - float(xlim[0])),
        abs(float(ylim[1]) - float(ylim[0])),
        abs(float(zlim[1]) - float(zlim[0])),
    )
    if min(ranges) <= 0:
        raise ValueError("x, y, and z ranges must be positive for equal XYZ aspect")
    try:
        ax.set_box_aspect(ranges, zoom=zoom)
    except TypeError:
        ax.set_box_aspect(ranges)
    return ax


def hide_matplotlib_3d_axes(ax):
    """Hide Matplotlib 3D axes, ticks, panes, and grid for data-first 3D figures."""

    ax.set_axis_off()
    ax.grid(False)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        try:
            axis.pane.set_visible(False)
            axis.line.set_color((1, 1, 1, 0))
        except AttributeError:
            pass
        try:
            axis._axinfo["grid"]["color"] = (1, 1, 1, 0)
            axis._axinfo["tick"]["color"] = (1, 1, 1, 0)
        except (AttributeError, KeyError):
            pass
    ax.set_facecolor((1, 1, 1, 0))
    return ax


def add_matplotlib_3d_xyz_marker(
    fig,
    *,
    elev: float,
    azim: float,
    position=(0.155, 0.145, 0.125, 0.125),
    length: float = 0.78,
    label_size: float = 6.5,
    linewidth: float = 0.8,
    projection: str = "ortho",
):
    """Add a compact in-figure XYZ direction marker for hidden-axis 3D figures.

    Use the same elev, azim, and projection as the main 3D view so the marker
    directions match the data body.
    """

    marker = fig.add_axes(position, projection="3d")
    marker.view_init(elev=elev, azim=azim)
    marker.set_proj_type(projection)
    hide_matplotlib_3d_axes(marker)

    label_pos = length + 0.14
    label_kw = {"color": AXIS_COLOR, "fontsize": label_size, "ha": "center", "va": "center"}
    marker.quiver(0, 0, 0, length, 0, 0, color=AXIS_COLOR, linewidth=linewidth, arrow_length_ratio=0.22)
    marker.quiver(0, 0, 0, 0, length, 0, color=AXIS_COLOR, linewidth=linewidth, arrow_length_ratio=0.22)
    marker.quiver(0, 0, 0, 0, 0, length, color=AXIS_COLOR, linewidth=linewidth, arrow_length_ratio=0.22)
    marker.text(label_pos, 0, 0, "X", **label_kw)
    marker.text(0, label_pos, 0, "Y", **label_kw)
    marker.text(0, 0, label_pos, "Z", **label_kw)
    marker.set_xlim(0, 1.0)
    marker.set_ylim(0, 1.0)
    marker.set_zlim(0, 1.0)
    marker.set_box_aspect((1, 1, 1))
    return marker


def apply_matplotlib_hidden_3d_style(
    ax,
    fig=None,
    *,
    elev: float | None = None,
    azim: float | None = None,
    projection: str = "ortho",
):
    """Apply Tao Style's optional hidden-axis 3D layout helpers."""

    ax.set_proj_type(projection)
    hide_matplotlib_3d_axes(ax)
    if fig is not None and elev is not None and azim is not None:
        add_matplotlib_3d_xyz_marker(fig, elev=elev, azim=azim, projection=projection)
    return ax


def plotly_axis_style(grid: bool = False) -> dict[str, object]:
    """Return Tao Style 2D axis settings for Plotly xaxes/yaxes, in CSS px.

    Profile point sizes are converted with pt_to_px(): 0.6 pt lines and major
    ticks, 0.3 pt minor ticks, 2.5/1.5 pt tick lengths, 8 pt tick labels and
    9 pt axis titles. Nested dicts merge into existing axis titles and fonts.
    """

    return {
        "showline": True,
        "showticklabels": True,
        "linecolor": AXIS_COLOR,
        "linewidth": pt_to_px(AXIS_LINE_WIDTH),
        "mirror": "allticks",
        "ticks": "inside",
        "ticklen": pt_to_px(MAJOR_TICK_LENGTH),
        "tickwidth": pt_to_px(MAJOR_TICK_WIDTH),
        "tickcolor": AXIS_COLOR,
        "tickfont": {"size": pt_to_px(TICK_LABEL_SIZE), "color": AXIS_COLOR},
        "title": {
            "font": {"size": pt_to_px(AXIS_LABEL_SIZE), "color": AXIS_COLOR},
            "standoff": pt_to_px(4.0),  # Matplotlib's default label padding
        },
        "minor": {
            "ticks": "inside",
            "ticklen": pt_to_px(MINOR_TICK_LENGTH),
            "tickwidth": pt_to_px(MINOR_TICK_WIDTH),
            "tickcolor": AXIS_COLOR,
            "showgrid": False,
        },
        "showgrid": grid,
        "gridcolor": GRID_COLOR,
        "gridwidth": pt_to_px(GRID_LINE_WIDTH),
        "griddash": "dot",
        "zeroline": False,
        "automargin": True,
    }


def plotly_legend_style(
    outside: bool = False,
    side: str = "right",
    ncol: int | None = None,
    *,
    box_px: tuple[float, float] | None = None,
) -> dict[str, object]:
    """Return Tao Style legend settings for Plotly.

    Inside legends have no border and sit at the top right of the plot box;
    without a position Plotly would put them outside and shrink the box.
    Outside legends get a white frame with the 0.6 pt axis stroke and follow
    the Matplotlib side rules: "right" is
    vertical with its top edge at the plot-area top, 0.06 in from the box;
    "top" and "bottom" are horizontal and, when ``ncol`` is given, use equal
    ``entrywidth`` fractions so the entries span the plot-area width. Offsets
    are fractions of the plot box ``box_px`` (default: the 3:2 box); a bottom
    legend starts below the default x-title band. Plotly cannot round legend
    corners or measure empty space, so choose inside vs outside by
    inspection, and check a bottom legend against the x title.
    """

    if not outside:
        return {
            "xanchor": "right",
            "x": 0.98,
            "yanchor": "top",
            "y": 0.98,
            "bgcolor": "rgba(0,0,0,0)",
            "borderwidth": 0,
        }
    if side not in LEGEND_SIDES:
        raise ValueError(f"side must be one of {LEGEND_SIDES}, got {side!r}")
    box_width, box_height = box_px or plotly_box_px()
    frame = {
        "bgcolor": "white",
        "bordercolor": AXIS_COLOR,
        "borderwidth": pt_to_px(AXIS_LINE_WIDTH),
    }
    if side == "right":
        return {
            "orientation": "v",
            "xanchor": "left",
            "x": 1.0 + LEGEND_OUTSIDE_GAP_RIGHT_IN * PX_PER_INCH / box_width,
            "yanchor": "top",
            "y": 1.0,
            **frame,
        }
    if side == "top":
        y = 1.0 + LEGEND_OUTSIDE_GAP_TOP_BOTTOM_IN * PX_PER_INCH / box_height
    else:
        y = -PLOTLY_MARGIN_PX["b"] / box_height  # below the x tick labels and title
    style = {
        "orientation": "h",
        "xanchor": "left",
        "x": 0.0,
        "yanchor": "bottom" if side == "top" else "top",
        "y": y,
        **frame,
    }
    if ncol:
        style["entrywidthmode"] = "fraction"
        style["entrywidth"] = (1.0 - PLOTLY_LEGEND_FRAME_PX[0] / box_width) / ncol
    return style


def plotly_layout_style(
    aspect: str = DEFAULT_ASPECT,
    box_width_in: float | None = None,
    *,
    margin: dict[str, float] | None = None,
) -> dict[str, object]:
    """Return Tao Style layout settings that are independent of data traces.

    In CSS px: the canvas around the fixed plot box (plotly_dimensions), the
    shared font stack led by the document-local "Tao Helvetica" alias at
    8 pt, black text, and template "none" so Plotly's default template adds
    no styling of its own.
    """

    return {
        **plotly_dimensions(aspect, box_width_in, margin=margin),
        "template": "none",
        "plot_bgcolor": "white",
        "paper_bgcolor": "white",
        "colorway": PALETTE,
        "font": {"family": PLOTLY_FONT_FAMILY, "size": pt_to_px(TICK_LABEL_SIZE), "color": AXIS_COLOR},
        "hoverlabel": {"font": {"family": PLOTLY_FONT_FAMILY}},
        "legend": plotly_legend_style(False),
    }


def plotly_colorbar_style() -> dict[str, object]:
    """Return Tao Style settings for a vertical Plotly colorbar, in CSS px.

    Same geometry as add_matplotlib_colorbar(): 0.08 in wide, as high as the
    plot box and 0.12 in to its right, with a black 0.6 pt outline and inside
    ticks. The title runs along the right side, so its length needs no room.
    """

    return {
        "x": 1.0,
        "xpad": COLORBAR_PAD_IN * PX_PER_INCH,
        "ypad": 0,
        "thickness": COLORBAR_WIDTH_IN * PX_PER_INCH,
        "outlinecolor": AXIS_COLOR,
        "outlinewidth": pt_to_px(AXIS_LINE_WIDTH),
        "ticks": "inside",
        "ticklen": pt_to_px(MAJOR_TICK_LENGTH),
        "tickwidth": pt_to_px(MAJOR_TICK_WIDTH),
        "tickcolor": AXIS_COLOR,
        "tickfont": {"size": pt_to_px(TICK_LABEL_SIZE), "color": AXIS_COLOR},
        "ticksuffix": " ",  # Plotly puts the title only 2 px from the tick labels
        "title": {"side": "right", "font": {"size": pt_to_px(AXIS_LABEL_SIZE), "color": AXIS_COLOR}},
    }


def _plotly_colorbars(fig) -> list:
    """Return the visible vertical colorbars that belong to 2D traces."""

    bars = []
    for trace in fig.data:
        if "xaxis" not in trace or trace.visible is False:
            continue
        for source in (trace, trace.marker if "marker" in trace else None):
            if source is None or "colorbar" not in source:
                continue
            if source.coloraxis:
                shared = fig.layout[source.coloraxis]
                shown, bar = shared.showscale is not False, shared.colorbar
            else:
                shown, bar = source.showscale, source.colorbar
                if shown is None:  # Plotly's default; a marker bar shows once it is configured
                    shown = source is trace or bool(bar.to_plotly_json())
            if shown and bar.orientation != "h":
                bars.append(bar)
    return bars


def _plotly_legend_names(fig) -> list[str]:
    """Return the legend entries, or [] when Plotly draws no legend.

    Plotly's default shows a legend from two traces on; traces with their own
    colorbar, such as heatmaps, do not count unless they ask for an entry.
    """

    names, count = [], 0
    for index, trace in enumerate(fig.data):
        entry = getattr(trace, "showlegend", None)
        if trace.visible is False or (entry is None and "colorbar" in trace):
            continue
        count += 2 if entry else 1
        if entry is not False:
            names.append(trace.name or f"trace {index}")
    shown = fig.layout.showlegend
    return names if (count > 1 if shown is None else shown) else []


def _plotly_text_size(texts: list[str]) -> tuple[float, int]:
    """Estimate the width (CSS px) and line count of the largest legend label.

    The character widths are rounded up from Helvetica, so the estimate is
    slightly generous.
    """

    def em(char: str) -> float:
        if unicodedata.east_asian_width(char) in "WF":
            return 1.0
        if char in " .,:;|'!ijltfI/[]":
            return 0.28
        if char in "mMW%@":
            return 0.9
        return 0.72 if char.isupper() else 0.56

    labels = [re.split(r"<br\s*/?>", text) for text in texts]
    lines = [re.sub(r"</?[a-zA-Z][^>]*>", "", line) for label in labels for line in label]
    width = max((sum(map(em, line)) for line in lines), default=0.0)
    return width * pt_to_px(LEGEND_FONT_SIZE), max(map(len, labels), default=1)


def _plotly_outside_legend(names, title, side, ncol, box) -> tuple[dict[str, object], float]:
    """Return the style of an outside Plotly legend and the canvas room it needs."""

    width, lines = _plotly_text_size(names)
    if side == "right":
        room = LEGEND_OUTSIDE_GAP_RIGHT_IN * PX_PER_INCH + PLOTLY_LEGEND_FRAME_PX[0]
        room += max(width + PLOTLY_LEGEND_SYMBOL_PX, _plotly_text_size([title])[0])
    else:
        if ncol is None and names:  # as many equal columns as fit, in balanced rows
            fit = max(1, int((box[0] - PLOTLY_LEGEND_FRAME_PX[0]) // (width + PLOTLY_LEGEND_SYMBOL_PX)))
            ncol = math.ceil(len(names) / math.ceil(len(names) / fit))
        rows = math.ceil(len(names) / (ncol or 1))
        room = LEGEND_OUTSIDE_GAP_TOP_BOTTOM_IN * PX_PER_INCH + PLOTLY_LEGEND_FRAME_PX[1]
        room += rows * (PLOTLY_LEGEND_ROW_PX + PLOTLY_LEGEND_LINE_PX * (lines - 1))
        room += PLOTLY_LEGEND_TITLE_PX if title else 0
    legend = plotly_legend_style(True, side, ncol, box_px=box)
    if title:
        legend["title"] = {"side": "top center", "font": {"size": pt_to_px(LEGEND_FONT_SIZE)}}
    return legend, math.ceil(max(room + PLOTLY_AUTOMARGIN_PAD_PX, PLOTLY_OUTSIDE_LEGEND_ROOM_PX[side]))


def apply_plotly_style(
    fig,
    aspect: str = DEFAULT_ASPECT,
    *,
    box_width_in: float | None = None,
    margin: dict[str, float] | None = None,
    legend_outside: bool | None = None,
    legend_side: str | None = None,
    legend_ncol: int | None = None,
    legend_room: float | None = None,
    grid: bool = False,
):
    """Apply Tao Style layout, fonts, 2D axes and colorbars to a Plotly figure.

    Call it after adding the traces, because the canvas grows by the room
    their legend and colorbars need. The inner XY plot box then keeps
    axes_box_size(aspect) at 96 px/in (288 x 192 px for 3:2). ``margin`` sets
    the room for tick labels and axis titles.

    Plotly cannot find empty space inside the axes, so a legend goes outside
    by default: to the right, or on top when the right side holds a colorbar
    or a second y axis, or is too short for the entries. ``legend_side`` picks
    the side, ``legend_ncol`` the columns of a top or bottom legend (default:
    as many as fit), and ``legend_room`` replaces the estimated room in px.
    ``legend_outside=False`` puts the legend inside the box without a frame,
    at the top right until you move it.

    Trace styling, log tick labels, colorscales and 3D scenes still follow
    references/plotly.md.
    """

    box = plotly_box_px(aspect, box_width_in)
    bars = _plotly_colorbars(fig)
    right_axis = any(axis.side == "right" for axis in fig.select_yaxes())
    names = _plotly_legend_names(fig)

    sides = dict(PLOTLY_MARGIN_PX)
    if right_axis:
        sides["r"] = sides["l"]
    sides.update(margin or {})

    if legend_outside is None:
        legend_outside = bool(names) or legend_side is not None
    legend = plotly_legend_style(False)
    if legend_outside:
        side = legend_side
        if side is None:
            too_tall = len(names) * PLOTLY_LEGEND_ROW_PX + PLOTLY_LEGEND_FRAME_PX[1] > box[1]
            side = "top" if bars or right_axis or too_tall else "right"
        title = fig.layout.legend.title.text or ""
        legend, room = _plotly_outside_legend(names, title, side, legend_ncol, box)
        if side == "bottom":  # start below this figure's x-title band
            legend["y"] = -sides["b"] / box[1]
        sides[{"right": "r", "top": "t", "bottom": "b"}[side]] += room if legend_room is None else legend_room

    if any(bar.x is None or bar.x >= 1 for bar in bars):
        sides["r"] += PLOTLY_COLORBAR_ROOM_PX
    for bar in bars:
        style = plotly_colorbar_style()
        for key in ("x", "ticksuffix"):  # keep the caller's own, such as x next to a subplot
            if bar[key] is not None:
                del style[key]
        bar.update(style)

    fig.update_layout(**plotly_layout_style(aspect, box_width_in, margin=sides))
    fig.update_layout(legend=legend)
    axis_style = plotly_axis_style(grid=grid)
    fig.update_xaxes(**axis_style)
    fig.update_yaxes(**axis_style)
    return fig


def series_colors(n: int) -> list[str]:
    """Return the Tao Style per-count color order for n independent categories.

    The color set and its order both depend on the series count; do not
    truncate or extend another count's sequence. The rcParams prop_cycle
    already matches these orders for one to three series. With more than
    three ordinary series, Tao Style prefers the tao palette taken in order
    (categorical_palette("tao")). For an ordered parameter, instead call
    ordered_series_colors(values), even for only two or three series.
    """

    if n < 1:
        raise ValueError("n must be at least 1")
    if n not in SERIES_COLOR_ORDERS:
        raise ValueError(
            "No per-count order for more than 3 ordinary series; "
            "use categorical_palette('tao') in order for independent categories, "
            "or ordered_series_colors(values) for an ordered parameter"
        )
    return list(SERIES_COLOR_ORDERS[n])


def categorical_palette(name: str = "default") -> list[str]:
    """Return a preferred Tao Style categorical palette."""

    if name not in CATEGORICAL_PALETTES:
        allowed = ", ".join(sorted(CATEGORICAL_PALETTES))
        raise ValueError(f"Unknown categorical palette {name!r}. Allowed: {allowed}")
    return CATEGORICAL_PALETTES[name]


def gradient_colormap(name: str = "tao-blue") -> list[str]:
    """Return a preferred Tao Style color gradient as a plain color list."""

    if name not in GRADIENT_COLORMAPS:
        allowed = ", ".join(sorted(GRADIENT_COLORMAPS))
        raise ValueError(f"Unknown gradient colormap {name!r}. Allowed: {allowed}")
    return GRADIENT_COLORMAPS[name]


def gradient_stops(name: str = "tao-blue") -> list[tuple[float, str]]:
    """Return evenly spaced (position, color) stops for a Tao Style gradient."""

    colors = gradient_colormap(name)
    last = len(colors) - 1
    return [(i / last, color) for i, color in enumerate(colors)]


def matplotlib_colormap(
    name: str = "tao-blue",
    n: int = 256,
    *,
    start: float = 0.0,
    stop: float = 1.0,
):
    """Build a Tao gradient, optionally sampling only its start/stop interval.

    Defaults preserve the full scalar-field colormap. For single-hue gradients
    such as tao-blue, start=0.4 skips the near-white end on white backgrounds.
    The ordered-series default uses the full tao gradient without that crop.
    Use the same interval for curves and any accompanying colorbar.
    """

    from matplotlib.colors import LinearSegmentedColormap
    import numpy as np

    if not 0.0 <= start < stop <= 1.0:
        raise ValueError("gradient interval must satisfy 0 <= start < stop <= 1")
    if n < 2:
        raise ValueError("n must be at least 2")
    cmap = LinearSegmentedColormap.from_list(f"tao-{name}", gradient_stops(name), N=n)
    if start == 0.0 and stop == 1.0:
        return cmap
    return LinearSegmentedColormap.from_list(
        f"tao-{name}-{start:g}-{stop:g}", cmap(np.linspace(start, stop, n)), N=n
    )


def ordered_series_colors(
    values: Iterable[float],
    *,
    name: str = "tao",
    vmin: float | None = None,
    vmax: float | None = None,
    start: float | None = None,
    stop: float = 1.0,
) -> list[tuple[float, float, float, float]]:
    """Map a known ordered parameter to RGBA colors in the original order.

    This helper does not infer relationships from data or numeric sample IDs.
    The caller must establish a shared quantitative parameter (or known ordinal
    ranks). Numeric spacing is preserved through linear normalization. Equal
    values share a color. Default tao spans the full blue-to-red gradient;
    start=None resolves to 0.0 for tao or 0.4 for single-hue alternatives.
    A degenerate range uses tao's low endpoint (blue by default), or the dark
    endpoint of a single-hue alternative. Pass a shared vmin/vmax across
    panels, including panels with only one value.

    Reject missing/nonfinite parameters and out-of-range values rather than
    inventing ranks or silently clipping. For a colorbar use Normalize(vmin,
    vmax) and matplotlib_colormap(name, start=resolved_start, stop=stop),
    with resolved_start following the same rule above. For deliberate log
    normalization, use LogNorm with that colormap directly.
    """

    from matplotlib.colors import Normalize

    try:
        parameters = [float(value) for value in values]
    except (TypeError, ValueError) as exc:
        raise ValueError("values must be a nonempty sequence of finite numbers") from exc
    if not parameters or not all(math.isfinite(value) for value in parameters):
        raise ValueError("values must be a nonempty sequence of finite numbers")
    lo = min(parameters) if vmin is None else float(vmin)
    hi = max(parameters) if vmax is None else float(vmax)
    if not (math.isfinite(lo) and math.isfinite(hi) and math.isfinite(hi - lo)) or lo > hi:
        raise ValueError("vmin/vmax must define a finite, nondecreasing range")
    if any(value < lo or value > hi for value in parameters):
        raise ValueError("parameter values must lie within vmin/vmax")
    if start is None:
        start = 0.0 if name == "tao" else 0.4
    cmap = matplotlib_colormap(name, start=start, stop=stop)
    if lo == hi:
        return [cmap(0.0 if name == "tao" else 1.0) for _ in parameters]
    norm = Normalize(vmin=lo, vmax=hi)
    return [cmap(float(norm(value))) for value in parameters]


def _cycler_expr(key: str, values: list[str]) -> str:
    """Return a cycler expression string for JSON and mplstyle output."""

    quoted = ", ".join(repr(value) for value in values)
    return f"cycler('{key}', [{quoted}])"


def _mplstyle_value(value: object) -> str:
    """Render one rcParams value for a .mplstyle file.

    Matplotlib treats everything after an unquoted ``#`` as a comment, so hex
    colors must be double-quoted, including those inside a cycler expression.
    """

    if isinstance(value, list):
        return ", ".join(_mplstyle_value(item) for item in value)
    rendered = str(value)
    if "#" not in rendered:
        return rendered
    if rendered.startswith("#"):
        return f'"{rendered}"'
    return rendered.replace("'", '"')  # cycler('color', ['#...']) -> double quotes


def _as_mplstyle(style: dict[str, object]) -> str:
    lines = [f"{key}: {_mplstyle_value(style[key])}" for key in sorted(style)]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Print starter Tao Style plotting settings.")
    parser.add_argument(
        "--target",
        choices=("matplotlib", "plotly"),
        default="matplotlib",
        help="Style target to print.",
    )
    parser.add_argument(
        "--format",
        choices=("json", "mplstyle"),
        default="json",
        help="Output format.",
    )
    parser.add_argument(
        "--aspect",
        choices=sorted(FIGURE_ASPECTS),
        default=DEFAULT_ASPECT,
        help="Output figure width:height ratio.",
    )
    args = parser.parse_args()

    if args.target == "plotly":
        if args.format == "mplstyle":
            parser.error("--format mplstyle is only valid with --target matplotlib")
        box = plotly_box_px(args.aspect)
        print(
            json.dumps(
                {
                    "plot_box_px": box,
                    "layout": plotly_layout_style(args.aspect),
                    "xaxis": plotly_axis_style(),
                    "yaxis": plotly_axis_style(),
                    "legend": {
                        "inside": plotly_legend_style(False),
                        "outside": plotly_legend_style(True, box_px=box),
                        "outside_top": plotly_legend_style(True, "top", box_px=box),
                        "outside_bottom": plotly_legend_style(True, "bottom", box_px=box),
                    },
                    "colorbar": plotly_colorbar_style(),
                    "gradients": GRADIENT_COLORMAPS,
                    "palettes": CATEGORICAL_PALETTES,
                    "series_orders": SERIES_COLOR_ORDERS,
                },
                indent=2,
                sort_keys=True,
            )
        )
        return

    style = matplotlib_rcparams(serializable=True)
    if args.format == "json":
        print(
            json.dumps(
                {
                    "aspect": args.aspect,
                    "axes_box_size": axes_box_size(args.aspect),
                    "canvas_rule": "adaptive_to_visible_content",
                    "figure_size": figure_size(args.aspect),
                    "legend": {
                        "inside": matplotlib_legend_kwargs(False),
                        "outside": matplotlib_legend_kwargs(True),
                        "placement": "apply_matplotlib_legend: inside when empty space fits, "
                                     "else outside right/top/bottom with an axes-aligned rounded frame; "
                                     "<=3 entries prefer inside (0.09 in, centered row or top-aligned column, "
                                     "y headroom up to 30% when needed)",
                    },
                    "gradients": GRADIENT_COLORMAPS,
                    "palettes": CATEGORICAL_PALETTES,
                    "series_orders": SERIES_COLOR_ORDERS,
                    "histogram": {
                        "y_modes": HISTOGRAM_Y_MODES,
                        "fill_alpha": HISTOGRAM_FILL_ALPHA,
                        "labels": {
                            mode: histogram_ylabel(mode)
                            for mode in HISTOGRAM_Y_MODES
                        },
                    },
                    "rcParams": style,
                },
                indent=2,
                sort_keys=True,
            )
        )
    else:
        print(_as_mplstyle(style), end="")


if __name__ == "__main__":
    main()
