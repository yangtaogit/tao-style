# tao-style Agent Notes

This repository is Tao's personal visual-style Skill. Use these notes when a new AI coding session opens this project.

## Project State

- Repository path: the git checkout that contains this file; the location differs between machines, so run the commands below from the repository root.
- Remote: `git@github.com:yangtaogit/tao-style.git`
- Skill name: `tao-style`
- Release tags: check `git tag --sort=-creatordate` for the current tagged release; do not assume this note is authoritative.
- Default install targets (from `scripts/install_skill.py`):
  - Codex: `~/.codex/skills/tao-style`, or `$CODEX_HOME/skills/tao-style` when `CODEX_HOME` is set
  - Claude Code: `~/.claude/skills/tao-style`

## What To Read First

1. Read `SKILL.md` for trigger behavior and workflow.
2. Read `references/style-profile.md` for cross-cutting Tao Style preferences.
3. For scientific plotting work, read `references/scientific-plotting.md`.
4. For scientific slide reports or Beamer work, read `references/scientific-slides.md`.
5. For academic documents or `tao-document` work, read `references/academic-documents.md`.
6. Use `scripts/apply_tao_style.py` as the Python/Matplotlib implementation helper.

## Active Style Modules

- Scientific plotting is the mature first module.
- Scientific slides/Beamer is the active second module.
- Academic documents with the `tao-document` template are the active third module.
- When generating scientific slide reports, ask whether to use Beamer if the output format is not specified.
- If Beamer is chosen, base the report on `https://github.com/yangtaogit/tao-slides` after inspecting the template structure.
- When generating academic documents, ask whether to use `https://github.com/yangtaogit/tao-document/` if no template is specified; inspect the template structure before generating.

## Important Scientific Plotting Rules

- Default plotting backend: Python/Matplotlib unless the user's stack is already different.
- Default single-plot axes-box reference size: `2.0 in`; default `3:2` axes box is `3.0 in x 2.0 in`. Do not fix exported canvas height or width by default; save with content-adaptive cropping so titles, labels, legends, colorbars, and annotations expand the canvas while preserving the axes-box size.
- Equal-unit XY plots are an exception: when X/Y are comparable physical lengths or positions, fix the X-axis box width at `3.0 in`, compute Y-axis box height as `3.0 in * Y range / X range`, and use equal data aspect.
- Common landscape/square ratios use the same default axes-box height: `1:1 = 2.0 in x 2.0 in`, `3:2 = 3.0 in x 2.0 in`, `5:3 = 3.33 in x 2.0 in`. Common portrait ratios use the same default axes-box width: `2:3 = 2.0 in x 3.0 in`, `3:5 = 2.0 in x 3.33 in`.
- Axis label font size: `9 pt`; tick label size: `8 pt`; legend size: `8 pt`.
- Preferred Latin font: Helvetica; preferred Chinese font: 宋体; math font: Computer Modern.
- Keep bundled fonts project-local. `matplotlib_rcparams()` registers `assets/fonts/helvetica/` only in the current Matplotlib process; `python3 scripts/manage_fonts.py --check` verifies availability. Never copy fonts into system or user font directories. If process-local loading fails or the backend does not support it, explicitly select and disclose a compatible fallback such as Arimo, Noto Sans, or Nimbus Sans.
- Default figure export: when the user does not specify a format, save only one SVG and do not also generate PNG, PDF, TIFF, or preview copies. Convert default SVG text to paths. Generate other formats only when explicitly requested or required by the target medium; explicitly requested PDF output should embed fonts. Keep editable SVG/PDF text only when explicitly requested and target fonts are available.
- Axis box: black boxed axes, inward ticks on all sides, axis linewidth `0.6 pt`, major tick width `0.6`, major tick length `2.5 pt`, minor tick width `0.3`, minor tick length `1.5 pt`, no grid by default.
- Units use square brackets: `Quantity [Unit]`.
- Log tick labels use plain-text superscripts such as `10⁻⁶`, not Matplotlib mathtext.
- Histogram y-axis mode: default to raw `Count` and state the assumption when unspecified; ask only when normalization materially affects the result. The normalized mode is `Probability Density [1/Unit]`.
- Default histograms use stepped bin outlines with light fill, not connected bin-center lines.
- 2D grid lines are off by default; when needed, use major-tick grid lines only: gray `#9E9E9E`, dotted `":"`, linewidth `0.2 pt`, no minor-tick grid.
- Dense 2D data should usually use line-only rendering to avoid marker crowding.
- Multiple ordinary or fitted curves with categorical colors use both color and line style; line styles are solid, dashed, dotted, then dash-dot. If a gradient color scheme is used, all curves stay solid.
- Choose series colors by semantics before count. Independent categories retain 1: `#2A2F80`; 2: `#2A2F80`, `#808080`; 3: `#2A2F80`, `#808080`, `#000000` via `series_colors(n)`. More than three independent categories use the tao palette discretely in order. A shared quantitative parameter or known ordered levels use the full tao gradient even for two or three curves; use `ordered_series_colors(values)` for value-based mapping. Similar curves, correlation, numeric IDs, and large counts alone do not establish order. Follow `references/scientific-plotting.md` for shared ranges, mixed factors, and fallback decisions.
- Ordered parameter sweeps default to the full tao blue-cyan-green-yellow-orange-red gradient, sampled over 0–1. Tao blue/gray single-hue gradients remain optional; do not automatically trim the full tao gradient using the single-hue near-white cutoff. Muted red `#B04A4A` is only for explicit emphasis, distinct from the tao gradient's red high-value end.
- Colorbar: outside right, vertical, black outline matching the axes box; portrait figures with right-side colorbars should expand canvas width rather than overlap or shrink the axes box.
- Legend: these placement rules are Tao's preferred default, not fixed; apply them first, then adjust by the appearance of the rendered figure (`side=`, `outside=`, `loc=`, `headroom=`). Decide inside vs outside by empty space, not entry count, and never compress the data area for it when there are four or more entries. Inside (frameless) when an empty region keeps at least `0.03 in` around every entry; otherwise outside in a rounded black `0.6 pt` frame. Legends with at most three entries prefer the inside at `0.09 in` from the data, as one centered row or one top-aligned column (a corner when free, otherwise anywhere along the top edge, e.g. between data in the middle; never two over one), adding y headroom (at most 30% of the span, snapped to the next tick) when needed; this is a preference, not a rule: appearance comes first, so very long labels or a crowded result go outside (`outside=True`), and `headroom=False` keeps meaningful limits. Right for ordered sweeps and portrait axes with natural height and top edge flush with the axes box; top for compact categorical legends, bottom when the top is busy or labels are long, with top/bottom frames spanning exactly the axes-box width. `apply_matplotlib_legend(ax, ordered=...)` implements this and re-lays out after `set_fixed_axes_box` or `add_matplotlib_colorbar`; `handles`/`labels` and `title`/`title_fontsize` work for inside and outside legends, other keyword arguments only inside.
- Matplotlib 3D Z axis: default screen-left for axis line, ticks and title (`zaxis_side="left"` in `apply_matplotlib_3d_style`). Set the view first; after changing it, reapply `set_matplotlib_3d_zaxis_side`. Use `save_adaptive_figure` to include 3D titles in tight export bounds. Do not transfer this preference to Plotly.
- 3D plots: use orthographic projection `projection="ortho"` by default (Z stays vertical, heights comparable); perspective only for presentation-style depth; transparent panes (`1,1,1,0`) with black `0.6 pt` pane edges and axis lines so the box reads as a black wireframe; close the rear vertical edge Matplotlib leaves unstroked with `add_matplotlib_3d_box_edge(ax, fig)` (after view angle and box aspect are final, before the colorbar); major-tick grid only with color `#9E9E9E`, dotted linestyle `":"`, and linewidth `0.2 pt`; no other manual frames; inward ticks using `inward_factor=0.0` and `outward_factor=0.2`; reclaim space in layers: `apply_matplotlib_3d_style(..., zoom=1.2)` enlarges the axes rectangle (not `set_box_aspect(zoom=)`, which misaligns the rear box edge) plus content-adaptive cropping, about five major ticks per axis with unit-scaled short tick text, then mild `tick_pad=-1.5` and `labelpad=-3.0`, with a tighter `zlabelpad=-6.0` for the Z title because Z tick numbers are horizontal text whose width sets the title offset (starting values, verify at the final view angle); right-side colorbars positioned from the axes' tight bounding box, not the axes rectangle, so they never overlap 3D tick or axis labels (helper `add_matplotlib_3d_colorbar`, default `pad=0.28 in`, `shrink=0.50` for a compact bar that does not tower over the box, expands canvas rightward when needed; add after content, view angle, box aspect, and box edge are final).
- Equal-unit 3D plots are an exception to the default box: when X/Y/Z all represent comparable physical lengths, positions, spatial coordinates, or geometry dimensions requiring true scale, set the box aspect from the displayed data ranges (`set_box_aspect((x_range, y_range, z_range))` or helper `set_equal_xyz_box_aspect`) so one data unit has equal visual length on all three axes; ask before cropping if the ratio is extreme.
- Hidden-axis 3D/4D plots are optional, not default. Use them only when Tao asks to hide coordinates or emphasize the data body. Hide the main coordinate box, add a compact in-figure `XYZ` marker using the same view, place colorbar/marker in empty regions without covering data, and save with content-adaptive cropping plus a small safety margin.

## README Audience Policy

- Keep `README.md` user-facing: describe what the Skill does, show examples, and explain installation, updating, and usage.
- Do not put personal development notes, local WSL paths, validation workflows, repository maintenance rules, or release-management reminders in `README.md` unless they are necessary for users.
- Put agent/developer-facing instructions in `AGENTS.md` instead.
- When the Skill changes, update corresponding user-facing README content only if public behavior, installation, usage, or documented style output changes.
- Keep README Chinese first; keep the English version synchronized when changing user-facing content.

## Development Workflow

- Keep reusable rules in `references/`.
- Keep deterministic plotting helpers in `scripts/apply_tao_style.py`.
- Keep formal examples in `example/`; keep throwaway visual tests in `test/`.
- `test/` is ignored by git and is not installed.
- When a visual preference is confirmed, update `references/style-profile.md` and the relevant module reference.
- When scientific plotting behavior changes, update `references/scientific-plotting.md` and regenerate affected examples.
- When scientific slide behavior changes, update `references/scientific-slides.md`.
- When academic document behavior changes, update `references/academic-documents.md`.
- When helper behavior changes, update `scripts/apply_tao_style.py` and run representative examples.
- Do not commit throwaway files from `test/`.

## Repository Layout

```text
tao-style/
|-- SKILL.md                          # Skill entry point and usage workflow
|-- AGENTS.md                         # Project guidance for coding agents
|-- agents/openai.yaml                # Codex UI metadata
|-- references/style-profile.md       # Overall tao Style preferences
|-- references/scientific-plotting.md # Scientific plotting rules
|-- references/scientific-slides.md   # Scientific report / slides and Beamer rules
|-- references/academic-documents.md  # Academic document and tao-document rules
|-- scripts/apply_tao_style.py        # Python plotting style helper
|-- scripts/manage_fonts.py           # Process-local Matplotlib font registration
|-- scripts/install_skill.py          # Install/update script
|-- example/                          # Committed plotting examples and SVG outputs
|-- assets/                           # Logos and bundled fonts
`-- test/                             # Local debugging scripts and outputs; ignored by git
```

A `copy` installation copies `SKILL.md`, `agents/`, `assets/`, `references/`, and `scripts/`. `README.md`, `example/`, and `test/` are development/support files and are not required at runtime. `agents/openai.yaml` is Codex UI metadata; in Claude Code it is only a supporting file and does not affect how Claude Code reads `SKILL.md`.

## Local Validation

Run Skill validation after changing `SKILL.md`, `references/`, `scripts/`, install behavior, or agent metadata:

```bash
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
```

Under WSL with Windows Codex, the validator is `/mnt/c/Users/yangt/.codex/skills/.system/skill-creator/scripts/quick_validate.py`.

Compile Python helpers and examples when scripts change:

```bash
python3 -m py_compile scripts/apply_tao_style.py example/*.py
```

Regenerate examples when plotting behavior changes:

```bash
for script in example/*.py; do python3 "$script"; done
```

## Local Install And Sync

Update the installed skills after copy-installable changes:

```bash
python3 scripts/install_skill.py --target all --mode copy --force
```

Under WSL, the Windows Codex Desktop target:

```bash
python3 scripts/install_skill.py --target codex --mode copy --skills-dir /mnt/c/Users/yangt/.codex/skills --force
```

For local debugging where edits should take effect immediately:

```bash
python3 scripts/install_skill.py --target claude-code --mode symlink --force
```
