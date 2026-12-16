#!/usr/bin/env python3
"""Example: legend placement decided by empty space, not by entry count.

apply_matplotlib_legend() puts a frameless legend inside when an empty region
keeps at least 0.03 in around every entry; otherwise it goes outside in a
rounded frame: top/bottom frames span the axes-box width, a right frame keeps
its natural height with its top edge flush with the axes box. Legends with at
most three entries prefer the inside, 0.09 in from the data, as one centered
row or one top-aligned column, adding a little y headroom when the data fill
the box; very long labels still go outside.

Writes one SVG per case: legend_<case>.svg.
"""

from __future__ import annotations

from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from apply_tao_style import (  # noqa: E402
    LINE_STYLES,
    LINE_WIDTH,
    OutsideLegend,
    apply_matplotlib_legend,
    axes_box_size,
    categorical_palette,
    matplotlib_rcparams,
    ordered_series_colors,
    save_adaptive_figure,
    series_colors,
    set_fixed_axes_box,
)

MATERIALS = ["Si", "Ge", "GaAs", "InP", "GaN", "SiC"]


def categorical_styles(n: int):
    colors = series_colors(n) if n <= 3 else categorical_palette("tao")[:n]
    return [(color, LINE_STYLES[i % len(LINE_STYLES)]) for i, color in enumerate(colors)]


def inside_sweep(ax):
    """Ordered sweep whose curves decay quickly, leaving the upper right empty."""

    concentrations = np.arange(1, 8)  # mM
    x = np.linspace(0, 10, 300)
    for i, (c, color) in enumerate(zip(concentrations, ordered_series_colors(concentrations))):
        y = (0.45 + 0.08 * i) * np.exp(-x / (0.5 + 0.22 * i))
        ax.plot(x, y, color=color, linewidth=LINE_WIDTH, label=f"{c} mM")
    ax.set(xlim=(0, 10), ylim=(0, 1.0), xlabel="Time [s]", ylabel="Normalized Signal [a.u.]")
    return True


def inside_long_labels(ax):
    """Long labels still fit inside: the decays leave a large empty corner."""

    rng = np.random.default_rng(7)
    x = np.linspace(0, 10, 300)
    models = {
        "Single exponential, τ = 2.1 s": np.exp(-x / 2.1),
        "Double exponential": 0.6 * np.exp(-x / 1.0) + 0.4 * np.exp(-x / 5.0),
        "Stretched exponential, β = 0.7": np.exp(-(x / 2.5) ** 0.7),
        "Power law, α = 1.3": 1 / (1 + x / 0.9) ** 1.3,
        "Lorentzian relaxation": 1 / (1 + (x / 2.4) ** 2),
        "Measured average (N = 12)": np.exp(-x / 2.3) + 0.02 * rng.standard_normal(x.size),
    }
    for (label, y), (color, style) in zip(models.items(), categorical_styles(len(models))):
        ax.plot(x, y, color=color, linestyle=style, linewidth=LINE_WIDTH, label=label)
    ax.set(xlim=(0, 10), ylim=(0, 1.05), xlabel="Time [s]", ylabel="Normalized Signal [a.u.]")
    return False


def absorption(ax):
    x = np.linspace(300, 900, 400)
    centers = [420, 480, 540, 610, 680, 760]
    for i, (label, (color, style)) in enumerate(zip(MATERIALS, categorical_styles(len(MATERIALS)))):
        y = 0.25 + 0.7 * np.exp(-((x - centers[i]) / (60 + 8 * i)) ** 2) + 0.05 * np.sin(x / 40 + i)
        ax.plot(x, y, color=color, linestyle=style, linewidth=LINE_WIDTH, label=label)
    ax.set(xlim=(300, 900), ylim=(0, 1.1), xlabel="Wavelength [nm]", ylabel="Absorbance [a.u.]")


def outside_top(ax):
    """Peaks fill the box; a compact categorical legend goes on top."""

    absorption(ax)
    return False


def outside_bottom(ax):
    """Same data with a secondary photon-energy axis on top: the legend moves below."""

    absorption(ax)
    secondary = ax.secondary_xaxis(
        "top",
        functions=(lambda w: 1239.84 / np.maximum(w, 1e-9), lambda e: 1239.84 / np.maximum(e, 1e-9)),
    )
    secondary.set_xlabel("Photon Energy [eV]")
    secondary.set_xticks([1.5, 2.0, 2.5, 3.0, 4.0])
    secondary.tick_params(direction="in", which="both")
    ax.tick_params(top=False, which="both")
    return False


def inside_headroom(ax):
    """Three curves fill the box: a short legend stays inside, with headroom added."""

    rng = np.random.default_rng(3)
    x = np.linspace(0, 10, 500)
    for i, (label, (color, style)) in enumerate(zip(["Sensor A", "Sensor B", "Sensor C"], categorical_styles(3))):
        y = 0.95 * np.sin(2 * np.pi * x / (2.6 + 0.5 * i) + 1.3 * i) + 0.06 * rng.standard_normal(x.size)
        ax.plot(x, y, color=color, linestyle=style, linewidth=LINE_WIDTH, label=label)
    ax.set(xlim=(0, 10), ylim=(-1.15, 1.15), xlabel="Time [s]", ylabel="Voltage [V]")
    return False


def outside_right(ax):
    """Portrait ordered sweep: the curves fill the box, leaving no inside slot."""

    depths = np.arange(10, 71, 10)  # m
    x = np.linspace(0, 40, 300)
    for d, color in zip(depths, ordered_series_colors(depths)):
        ax.plot(x, 115 + 0.8 * x + 2.5 * (d - 10), color=color, linewidth=LINE_WIDTH, label=f"{d} m")
    ax.set(xlim=(0, 40), ylim=(100, 300), xlabel="Temperature [°C]", ylabel="Pressure [kPa]")
    return True


CASES = [
    # name, aspect, draw function, expected placement
    ("inside_sweep", "3:2", inside_sweep, "inside"),
    ("inside_long_labels", "3:2", inside_long_labels, "inside"),
    ("inside_headroom", "3:2", inside_headroom, "inside"),
    ("outside_top", "3:2", outside_top, "top"),
    ("outside_bottom", "3:2", outside_bottom, "bottom"),
    ("outside_right", "2:3", outside_right, "right"),
]


def main() -> None:
    plt.rcParams.update(matplotlib_rcparams(svg_fonttype="path"))
    for name, aspect, draw, expected in CASES:
        fig, ax = plt.subplots(figsize=axes_box_size(aspect))
        set_fixed_axes_box(fig, ax, aspect)
        ordered = draw(ax)
        ax.minorticks_on()
        legend = apply_matplotlib_legend(ax, ordered=ordered)
        placed = legend.side if isinstance(legend, OutsideLegend) else "inside"
        if placed != expected:
            print(f"warning: legend_{name} placed {placed}, expected {expected}", file=sys.stderr)
        output = Path(__file__).with_name(f"legend_{name}.svg")
        save_adaptive_figure(fig, output)
        plt.close(fig)
        print(output)


if __name__ == "__main__":
    main()
