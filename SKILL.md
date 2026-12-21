---
name: tao-style
description: Portable personal visual-style guidance for Tao's preferred output style. Use when the assistant is asked to create, edit, format, or export scientific plots, charts, data visualizations, figure panels, publication graphics, scientific slide reports and presentations in PowerPoint, HTML, or Beamer, academic documents, manuscripts, reports, notes, handouts, diagrams, generated images, LaTeX/Beamer visual themes, or other artifacts where fonts, colors, labels, line widths, layout, or export settings matter. Apply directly when the user explicitly invokes $tao-style or asks to use Tao Style. When selected implicitly because the task may benefit from Tao Style, ask for confirmation and do not apply Tao Style until the user agrees.
---

# Tao Style

## Overview

Use this skill to apply Tao's personal visual style across portable AI tools and local development environments. Treat the references as the authoritative style specification: follow confirmed rules exactly, keep genuinely unspecified areas conservative, and avoid inventing strict requirements when the style has not been specified yet.

Resolve bundled resources relative to this `SKILL.md`; do not assume the current working directory, WSL, Python command name, or any fixed local path is available.

## First Response Protocol

- Treat an explicit invocation such as `$tao-style`, "use Tao Style", "my style", or "use my saved style" as consent and apply it without an additional style-confirmation question.
- When this skill is selected implicitly because a plot, chart, scientific figure, diagram, image, presentation, or document may benefit from Tao Style, ask once whether to use it. Do not apply any Tao Style rules until the user agrees.
- If the user asks to generate a scientific slide report or presentation without specifying the output format, ask whether to use PowerPoint, HTML, or Beamer.
- If the user asks to generate an academic document, manuscript, report, note, or handout and has not specified a template, ask whether to use the `yangtaogit/tao-document` template.
- If the user says yes, apply Tao Style as described below; if no, proceed with the requested output without Tao Style.
- If a required style detail is explicitly unspecified and materially affects the result, ask one concise question or use a neutral publication-style default and state the assumption.
- Combine any needed questions—style opt-in, output format or template, and required details—into one concise message instead of asking sequentially.
- Treat preferences stated for the current artifact as task-local unless Tao explicitly asks to save, remember, or update them as persistent Tao Style preferences.

## Composition with Artifact Skills

- Treat Tao Style as the visual-specification layer, not as a replacement for an available artifact-specific workflow.
- When another available skill handles the requested format—such as presentations, documents, PDFs, generated images, or interactive visualizations—follow that skill's creation, editing, rendering, and QA requirements while applying Tao Style to visual choices.
- If requirements conflict, follow the user's explicit request first, then the artifact-specific workflow, then Tao Style defaults.

## Plotting Workflow

1. Read `references/style-profile.md` for the palette and fonts, and `references/scientific-plotting.md` for the plotting rules.
2. Match the user's existing plotting stack. Default to Python/Matplotlib when the user leaves the stack open, but do not force Matplotlib when the task is already in R, MATLAB, Julia, C++, Gnuplot, LaTeX, Plotly, or another tool. For Matplotlib, read `references/matplotlib.md` and use the bundled helper; for Plotly or interactive HTML, read `references/plotly.md`.
3. Load the bundled fonts only within the current rendering process (the Matplotlib helper does this). Never copy bundled fonts into system or user font directories; if local loading is unsupported or fails, use a compatible fallback and disclose the substitution.
4. Prefer styling at the source plotting layer, such as Matplotlib rcParams, Seaborn themes, Plotly templates, ggplot themes, MATLAB defaults, Makie themes, ROOT styles, or pgfplots settings, instead of post-processing rendered images.
5. Choose series colors from data semantics before series count, following the Color rules in `references/scientific-plotting.md`. Then apply typography, line widths, marker sizes, tick style, legend placement, panel labels, and export settings consistently.
6. When the user does not specify an output format, save only one SVG file, without PNG, PDF, TIFF, or preview copies. Generate another format only when explicitly requested or required by the target medium; interactive HTML requests use the shared-resource export in `references/plotly.md`.
7. Check that labels, units, legends, annotations, color scales, and tick text remain readable at the target output size.
8. Verify the rendered figure when possible, especially for clipping, overlapping text, low contrast, and illegible symbols. Legend placement rules are preferred defaults: if the rendered figure looks better with the legend elsewhere, adjust it.

## Scientific Slides Workflow

1. Read `references/style-profile.md` and `references/scientific-slides.md`, and follow its template protocol: inspect the `yangtaogit/tao-slides` template for the chosen format (PowerPoint, HTML, or Beamer) before using it, and generate content in a copy or a new project directory. Other requested formats keep Tao Style visual preferences where practical.
2. For plots included in slides, apply the scientific plotting workflow unless the user asks otherwise.

## Academic Documents Workflow

1. Read `references/style-profile.md` and `references/academic-documents.md`, and follow its template protocol: inspect the `yangtaogit/tao-document` template before using it, and generate content in a copy or a new project directory.
2. For plots included in documents, apply the scientific plotting workflow unless the user asks otherwise.

## Saving Preferences

When Tao explicitly asks to save, remember, or update a persistent preference, record it where that rule lives: `references/style-profile.md` for the palette, fonts, and general principles; the module reference for module rules; and `scripts/apply_tao_style.py` as well when a Matplotlib default changes.

## Resource Map

- `references/style-profile.md`: shared palette, gradients, fonts, and general visual principles.
- `references/scientific-plotting.md`: scientific plotting rules for any plotting stack.
- `references/matplotlib.md`: Python/Matplotlib implementation with the bundled helper, including an end-to-end template.
- `references/plotly.md`: Plotly style mapping, shared-font/offline HTML export, and accepted native 3D rendering differences.
- `references/scientific-slides.md`: scientific slide rules for PowerPoint, HTML, and Beamer, including the `yangtaogit/tao-slides` templates.
- `references/academic-documents.md`: academic document rules, including the `yangtaogit/tao-document` template.
- `scripts/apply_tao_style.py`: Matplotlib style helper with a Plotly starter; import it or print its settings as JSON or mplstyle.
- `scripts/manage_fonts.py`: registers the bundled fonts only in the current Matplotlib process and verifies availability.
- `assets/fonts/helvetica/`: bundled Helvetica font files.
