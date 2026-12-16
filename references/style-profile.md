# Tao Style Profile

Status: active style profile. Follow the confirmed rules in this file and the referenced module files. When an area is not specified, use a conservative publication-style default and state the assumption only if it materially affects the result.

## Invocation

- Ask whether to use Tao Style when the user requests a plot, figure, diagram, generated image, scientific slide report, or academic document and has not already opted in or out.
- For scientific slide reports, ask whether to use Beamer when the output format is not already specified.
- For academic documents, ask whether to use the `yangtaogit/tao-document` template when the template is not already specified.
- Apply Tao Style directly when the user invokes `$tao-style`, says "Tao Style", or asks for "my style".
- Combine any needed questions—style opt-in, output format or template, and required details—into one concise message instead of asking sequentially.

## Scientific Plot Defaults

See `references/scientific-plotting.md` for the active plotting workflow and backend guidance. Keep confirmed reusable preferences here so future modules, such as LaTeX Beamer or document templates, can share the same visual identity.

- Default backend: Python/Matplotlib when the user does not specify a plotting stack.
- Default output: when no format is specified, save only one SVG file and do not generate additional PNG, PDF, TIFF, or preview copies. Use another format only when explicitly requested or required by the target medium.
- Font-stable export: convert default SVG text to paths. Embed fonts when PDF is explicitly requested. Keep editable SVG/PDF text only when explicitly requested and when the target environment has the required fonts.
- Histograms: if the y-axis mode is unspecified and not clear from context, default to raw `Count` and state the assumption; ask only when normalization materially affects the result. Render default histograms as stepped bin outlines with light fill, not as connected bin-center lines.

## Plotly and Interactive HTML

- Prefer Plotly for interactive HTML figures and apply the shared visual profile using [plotly.md](plotly.md).
- Keep Helvetica specified in HTML. Share one document-local font stylesheet and one Plotly JS library across output pages, without installing fonts or repeating payloads in every HTML. Retain offline use and deliver the companion files with the HTML.
- Convert point-based sizes to CSS pixels and preserve the inner XY plotting-box dimensions; keep graph data serialized once per figure.
- Accept native Plotly 3D rendering differences from Matplotlib. Preserve the accepted appearance instead of modifying camera, lighting, ticks or coordinate-box rendering merely for a closer visual match.

## Typography

- Primary Latin font: Helvetica.
- The Skill bundles Helvetica under `assets/fonts/helvetica/`. Load it only in the current rendering process when the backend supports local registration; `matplotlib_rcparams()` does this automatically for Matplotlib, and `python scripts/manage_fonts.py --check` verifies availability. Never copy bundled fonts into system or user font directories. Use and disclose a compatible fallback only if process-local loading is unsupported or fails.
- Primary CJK font: 宋体, using `SimSun` on Windows, `Songti SC` on macOS, and `Noto Serif CJK SC` as a Linux fallback when 宋体 is unavailable.
- Math font: Computer Modern.
- Coordinate-axis labels and tick labels: prefer ordinary text fonts over math fonts; for log axes, use plain-text superscripts such as `10⁻⁶` with a sans fallback that supports the required glyphs.
- Axis label size: `9 pt`.
- Tick label size: `8 pt`.
- Legend size: `8 pt`.
- Annotation size: start from `8 pt` and verify readability at the final figure size.
- Titles are not required by default; when used, keep them compact and visually consistent with the axis-label scale.

## Lines, Markers, and Error Bars

- Ordinary continuous curves and fitted curves: default line width `1.0 pt`.
- Dense 2D XY data: prefer line-only plots to avoid overcrowded markers.
- Multi-curve categorical line styles: solid, dashed, dotted, then dash-dot.
- Multi-curve gradient color schemes: use solid lines for all curves.
- Major tick length: `2.5 pt`. Minor tick length: `1.5 pt`.
- Grid lines are off by default; when needed, use only major-tick grid lines with color `#9E9E9E`, dotted linestyle `":"`, and linewidth `0.2 pt`. Do not show minor-tick grid lines.
- Marker size: `3.2 pt`.
- Marker edge width: `0.7 pt`.
- Error bar line width: `0.6 pt`.
- Error bar cap size: `1.6 pt`.
- Smoothing or interpolation: do not smooth raw scientific data unless the user explicitly requests it or the method is stated.
- Uncertainty: show error bars, confidence intervals, or shaded bands when they are part of the data and improve interpretation.

## Color

- Core color anchors (`tao-core`): deep blue `#2A2F80`, black `#000000`, gray `#808080`. Use muted red `#B04A4A` only for explicit emphasis; it is never part of the ordinary sequence.
- Choose the encoding by semantics before counting series. Respect an explicit user color mapping first. Independent categories use discrete colors; datasets varying a shared quantitative parameter or a known ordered level use an ordered gradient, even with only two or three series. Mere curve similarity, statistical correlation, numeric sample IDs, or a large series count does not establish such an order.
- Independent categories: retain the per-count defaults. 1 series: `#2A2F80`. 2 series: `#2A2F80`, `#808080`. 3 series: `#2A2F80`, `#808080`, `#000000`. For more than three categories use the tao palette discretely in order, not as a continuous scale.
- Ordered series: use the full `tao` gradient by default, progressing from deep blue through cyan, green, yellow, and orange to red as the parameter increases. This is a color-sequence encoding, not a light-to-dark scale. `tao-blue` and `tao-gray` remain optional single-hue alternatives. Map actual numeric values, not input order or equally spaced ranks; equal values share a color. Use known ranks only for genuinely ordinal levels. A single distinct value needs one color, not an artificial gradient. Keep the mapping consistent across comparable panels.
- If the relationship is unknown, use categorical colors; ask only when that choice would materially affect the interpretation. Follow [scientific-plotting.md](scientific-plotting.md#color) for the decision workflow, mixed factors, and readable gradient sampling.
- Tao palette: `#2A2F80`, `#3953A5`, `#4378BC`, `#6FCCDE`, `#99CB6F`, `#F6EB14`, `#F67F21`, `#EE2024`, `#7D1415`. Use it discretely as the categorical fallback above three groups, and interpolate across its full range as the default gradient for ordered parameter sweeps.
- Sequential scalar fields and heatmaps may still use full tao blue or tao gray gradients; parameter-sweep colorbars must match the curves' tao mapping. Single-hue thin curves on white should avoid their near-white end; do not apply that crop to the full tao gradient.
- Preferred tao blue gradient, based on deep blue `#2A2F80`: `#EEF1F8`, `#C8D2EA`, `#8799CF`, `#4E5CA4`, `#2A2F80`.
- Preferred tao gray gradient: near-white to black, `#EDEDED`, `#C9C9C9`, `#9A9A9A`, `#5F5F5F`, `#000000`.
- Additional family gradients for data whose semantics call for green or red: tao green `#EFF9EA`, `#C7EBB4`, `#92D982`, `#55BE55`, `#2BA13C`, `#158029`, `#0E5A20`; tao red `#FCEFEC`, `#F8C4BA`, `#F09083`, `#DD4B3E`, `#9E1A15`. These two are deliberately brighter than the categorical colors; the emphasis red `#B04A4A` is a categorical color and not part of the tao red gradient.
- Colorbar placement: put colorbars outside the right side of the corresponding axes, vertical, with a black outline matching the axes box. For portrait single-panel figures, keep the axes-box width fixed and allow the canvas to expand rightward for the colorbar instead of squeezing or overlapping the axes.
- Accessibility: prefer colorblind-aware palettes and avoid encoding critical distinctions by color alone.
- Contrast: ensure text, markers, and lines remain readable on the final background.

## Layout and Composition

- Margins: avoid clipped labels and overly tight legends.
- Multi-panel spacing: choose by panel count, shared axes, label space, legend placement, and the data relationship; multi-panel canvases are not constrained by the single-plot ratio rule.
- Shared axes: use when it improves comparison and does not hide important scale differences.
- Axes box size: fix the physical size of the single-plot XY axes box rather than the whole canvas; use `2.0 in` as the default reference size when the target medium is not specified.
- Aspect ratio: use `3:2` by default for a single-plot axes box, giving `3.0 in x 2.0 in`; keep `2.0 in` as the fixed axes-box height for `1:1`, `3:2`, and `5:3` (`2.0 in x 2.0 in`, `3.0 in x 2.0 in`, `3.33 in x 2.0 in`); for portrait ratios, keep `2.0 in` as the fixed axes-box width (`2:3 = 2.0 in x 3.0 in`, `3:5 = 2.0 in x 3.33 in`). Do not fix exported canvas height or width by default; after the axes box is fixed, crop the canvas adaptively around all visible content with a small safety margin. Titles, labels, legends, colorbars, annotations, and long tick labels must expand the surrounding canvas without changing the fixed axes-box size. For equal-unit XY plots where X and Y are comparable physical lengths or positions, do not use the default single-plot ratios; fix the X-axis box width at `3.0 in` and set the Y-axis box height from the displayed range ratio so one data unit has equal visual length in X and Y. Multi-panel canvases should be sized by layout, panel axes boxes, label space, and data relationship rather than the single-plot default.
- Legend placement is a preferred default, not a fixed rule: apply it first, then adjust by the appearance of the rendered figure. Decide by empty space, not entry count, and never compress the data area to make room for four or more entries. If an empty region inside the axes box holds the legend with at least `0.03 in` around every entry, place it there without a frame. Legends with at most three entries prefer the inside, at least `0.09 in` from the data, as one horizontally centered row or one top-aligned column, in a corner when free or between data along the top edge (never two entries over one); when the data fill the box, extend the y limits slightly (at most 30% of the span, snapped to the next tick) to make room. This is a preference, not a requirement: appearance comes first, so very long labels or a legend that would look crowded inside go outside. Otherwise place it outside in a white, rounded, black `0.6 pt` frame: right for ordered parameter sweeps and portrait axes, top for compact categorical legends (bottom when the top is busy or the labels are long). Top/bottom frames span exactly the axes-box width with entries on an equal-width grid; a right frame keeps its natural height with its top edge flush with the axes-box top, splitting into columns only when it would exceed the axes-box height.
- Matplotlib 3D Z axis: place the axis line, ticks, tick labels and Z title on the screen-left side by default, keeping right-side colorbars outside the plot. Set the view before styling and use the adaptive save helper to include the left-side title. This preference does not change Plotly native 3D rendering.
- 3D axes: use orthographic projection and a transparent black wireframe coordinate box by default. Preserve equal physical scale when X/Y/Z use comparable units, keep colorbars outside plotted content, and use hidden axes only when Tao asks. Follow `references/scientific-plotting.md` for the complete 3D rules and helper call sequence, including `add_matplotlib_3d_box_edge(ax, fig)`.
- Annotations: keep them close to the data they describe and avoid covering important points.

## Generated Images and Diagrams

- Generated images and diagrams are part of Tao Style, but the current detailed specification is intentionally lighter than the scientific plotting module.
- Use the same general visual identity when relevant: clean composition, restrained colors, readable labels, and clear spatial hierarchy.
- Text in generated images: avoid unless necessary; if necessary, verify spelling and legibility.
- Scientific diagrams: prioritize clarity, correct labels, and clean spatial hierarchy over decoration.

## Scientific Slides and Beamer

- See `references/scientific-slides.md` for the active slide-report workflow.
- Beamer template: use `https://github.com/yangtaogit/tao-slides` when Tao chooses Beamer for a scientific slide report.
- For plots included in slides, apply the scientific plotting module unless Tao asks otherwise.

## Academic Documents

- See `references/academic-documents.md` for the active academic-document workflow.
- Document template: use `https://github.com/yangtaogit/tao-document` when Tao chooses the document template.
- For plots included in documents, apply the scientific plotting module unless Tao asks otherwise.

## Matplotlib Starter Defaults

Use the resolved `<skill-root>/scripts/apply_tao_style.py` as the Matplotlib implementation of the current scientific plotting profile. Update that script whenever confirmed reusable Matplotlib defaults change.

## Open Areas

- Further refine generated-image, scientific-diagram, multi-panel, slide, and document details when Tao adds explicit preferences.
- Add backend-specific helper scripts for non-Matplotlib stacks only when repeated use justifies them.
