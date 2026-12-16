#!/usr/bin/env python3
"""Example: temperature-driven colors; the legend goes wherever empty space allows."""

from __future__ import annotations

from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from apply_tao_style import (  # noqa: E402
    DEFAULT_ASPECT,
    LINE_STYLE,
    LINE_WIDTH,
    apply_matplotlib_legend,
    axes_box_size,
    save_adaptive_figure,
    set_fixed_axes_box,
    ordered_series_colors,
    matplotlib_rcparams,
)


def main() -> None:
    x = np.linspace(0, 12, 320)
    temperatures = np.arange(80, 221, 20)
    # The shared temperature parameter, not the curve count, calls for a gradient.
    colors = ordered_series_colors(temperatures)

    plt.rcParams.update(matplotlib_rcparams(svg_fonttype="path"))
    fig, ax = plt.subplots(figsize=axes_box_size(DEFAULT_ASPECT))

    for index, (temperature, color) in enumerate(zip(temperatures, colors)):
        amplitude = 0.34 + 0.0022 * (temperature - temperatures[0])
        baseline = 0.018 * index
        y = baseline + amplitude * np.exp(-x / (3.8 + 0.012 * temperature))
        y *= 1.0 + 0.12 * np.sin(1.1 * x + index * 0.28)
        ax.plot(
            x,
            y,
            color=color,
            linestyle=LINE_STYLE,
            linewidth=LINE_WIDTH,
            label=f"{temperature} K",
        )

    ax.set_xlabel("Time [s]")
    ax.set_ylabel("Normalized Signal [a.u.]")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 0.95)
    ax.minorticks_on()
    # Parameter sweep: an outside legend would prefer the right side.
    apply_matplotlib_legend(ax, ordered=True)

    set_fixed_axes_box(fig, ax, DEFAULT_ASPECT)

    output = Path(__file__).with_suffix(".svg")
    save_adaptive_figure(fig, output)
    plt.close(fig)
    print(output)


if __name__ == "__main__":
    main()
