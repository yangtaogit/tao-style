# Plotly and Interactive HTML

Read this reference when using Plotly or producing interactive scientific HTML figures. Apply the palette and fonts from [style-profile.md](style-profile.md) and the plotting rules from [scientific-plotting.md](scientific-plotting.md); the implementation below translates them to Plotly. Prefer Plotly when Tao requests interactive HTML. Keep Matplotlib as the default for unspecified static plotting tasks.

## Existing Helper Coverage

`scripts/apply_tao_style.py::apply_plotly_style()` sets the trace-independent layer: template `"none"`, white backgrounds, the font stack led by the `Tao Helvetica` alias, profile point sizes converted to CSS px, black boxed 2D axes with mirrored inward major and minor ticks, the categorical colorway, the legend, the colorbars of 2D traces, and a canvas sized as the fixed inner plot box plus margins. Call it after adding the traces and any legend title: the canvas then grows by the room the legend and colorbars need, and the box keeps its size. It does not style traces, log tick labels, colorscales or 3D scenes: apply those at the Plotly source layer, and do not assume Matplotlib rcParams affect Plotly. Give long tick labels or axis titles extra room with `margin=`.

Keep installed usage self-contained: read bundled references and helpers relative to the loaded skill root. Development tests are not installed and must not be runtime dependencies.

## Typography and Units

- Retain Helvetica as the specified Latin font in HTML. Do not remove the font requirement just to reduce file size; use shared resources instead. Keep the shared profile's CJK and mathematical font choices when those characters or expressions occur.
- Load bundled `assets/fonts/helvetica/Helvetica.ttf` with a document-local `@font-face` alias such as `Tao Helvetica`. Use that alias first in `layout.font.family` and hover-label fonts, followed by compatible fallbacks. Axis titles, ticks, legends, annotations and colorbars should inherit it unless a glyph-specific fallback is needed. Never install fonts into system or user font directories.
- Store the font data once in a shared `tao-fonts.css`, referenced by each HTML. A base64 font data URL inside that shared CSS is suitable for offline `file://` viewing; do not repeat the font payload inside every HTML. If using separate font URLs, verify loading in the actual viewing environment.
- Wait for the specific font to load **before** `Plotly.newPlot`, including WebGL figures. `document.fonts.ready` alone may resolve before an unused font is requested. For the alias above, use `await document.fonts.load('12px "Tao Helvetica"')`.
- Plotly numeric sizes use CSS pixels. Convert profile points with `px = pt * 96 / 72`; do not copy point values directly into pixel properties. Axis labels use 12 px; ticks, legends and ordinary annotations use approximately 10.67 px. Browser zoom affects apparent physical size.

## 2D Axes, Traces and Layout

- Use white plot/paper backgrounds. Prevent a default template from adding unwanted styling, for example with `template="none"`.
- Box XY axes with black lines, `showline=True`, `ticks="inside"`, `mirror="allticks"` and `zeroline=False`. Keep both major and minor grid lines off by default; enable minor inward ticks for continuous axes where readable.
- Convert the axis, tick, and grid widths and lengths from [scientific-plotting.md](scientific-plotting.md#axes-and-ticks) (`apply_plotly_style` does this); when grids are requested, use major grids only, dotted.
- Fix the **inner XY plotting box**, not the canvas ratio. Convert `axes_box_size(aspect)` to CSS pixels at 96 px/in (`plotly_box_px(aspect)`): the default 3×2 in box is 288×192 px, and a 1:1 box is 192×192 px. Preserve the profile's portrait and equal-unit exceptions. Do not generalize a particular test heatmap's dimensions to all spatial plots.
- Add margins for labels, legends and colorbars around the fixed box. Expand the canvas when outside content needs room; do not let automatic margins squeeze the box. Plotly's automargin shrinks the box rather than clipping when content outgrows a margin, so check the rendered plot area (for example Plotly's internal `gd._fullLayout._size.w` and `.h` in the browser) and text bounds, then enlarge that margin. Responsive pages may scroll around a fixed-size plot; do not silently stretch its scientific aspect ratio.
- For comparable X/Y physical units, apply `scaleanchor`/`scaleratio=1` and size the box from the displayed ranges as in [scientific-plotting.md](scientific-plotting.md#axes-box-canvas-and-colorbars).
- Choose categorical versus gradient colors from the semantic decision rules in [scientific-plotting.md](scientific-plotting.md#color), not from trace count alone. Set per-series colors explicitly: ordered parameter values require a shared numeric mapping even for two or three curves; categorical counts exclude auxiliary traces for fits, bands, or errors. Use categorical dashes `solid`, `dash`, `dot`, then `dashdot`; gradient-ordered curves stay solid. Plotly's default colorway cannot infer these relationships.
- Apply 1.0 pt curve width, 3.2 pt marker size and 0.7 pt marker-edge width after conversion. For error bars use `thickness=0.6*96/72` and cap `width=1.6*96/72`. Preserve actual uncertainties and use line-only rendering for dense curves.
- Histograms retain raw Count unless density is requested. Render a light-filled outline along bin edges, not connected bin centers. Precompute counts with the original bin edges when reproducing another backend; do not silently rebin or normalize. For bands, group the band and its curve so legend toggles preserve their relationship.
- Log axes: `log10_tick_values(vmin, vmax)` from the helper returns the labelled and unlabelled tick values by the shared [log-axis rules](scientific-plotting.md#axes-and-ticks), for `tickvals` and `minor.tickvals`; `base10_log_tick_label(value)` writes each label in the ordinary font, such as `10⁻⁶`, for `ticktext`. Cover the displayed range, and verify zoomed-axis labels when interactive zoom is required.
- Inside legends have no border. Follow the shared placement rule in [scientific-plotting.md](scientific-plotting.md#legend): inside when empty space fits, otherwise outside with a black 0.6 pt frame. Plotly cannot detect empty space, so `apply_plotly_style` places legends outside by default: on the right, or on top when the right side holds a colorbar or a second y axis, or is too short for the entries. `legend_side=` picks the side; a top or bottom frame is as wide as the plot box, with `legend_ncol=` equal columns (default: as many as fit). When the rendered plot has an empty region for the legend, pass `legend_outside=False` (frameless, top right) and move it there with `fig.update_layout(legend=...)`. Break a label that is wider than the plot box with `<br>`. Plotly cannot round legend corners.
- Set heatmap/surface `colorscale` explicitly from `gradient_stops(...)` or the profile. Put vertical colorbars outside right with a black outline matching the axis box, and explicit label/tick sizes; `apply_plotly_style` does this for 2D traces and shared color axes with `plotly_colorbar_style()`. Avoid smoothing raw heatmaps unless requested or scientifically justified.

## Native 3D Rendering

- Use `scene.camera.projection.type="orthographic"`, visible native coordinates, transparent panes (`showbackground=False`), black axis lines and restrained major grid lines. Apply font sizes to scene axes separately; XY-axis updates do not style a 3D scene.
- Keep colorbars outside the data and labels, and preserve equal physical scale when coordinates have comparable units. Use `scene.aspectmode="data"` or a manual aspect ratio from displayed ranges as appropriate. Canvas dimensions and camera framing may be chosen for readability; the single-panel XY box rule does not constrain 3D scenes.
- **Native Plotly/Matplotlib rendering differences are accepted.** Do not change the accepted Plotly surface appearance, camera, lighting, coordinate-box edges or ticks solely to imitate Matplotlib. Do not add custom frame traces or port Matplotlib's rear-edge repair to force visual equivalence. This does not waive data accuracy, meaningful scale or readable labels.
- If the installed Plotly version cannot draw dotted 3D grids, use thin gray solid grids. Backend-native surface shading, tick placement and box appearance are normal differences, not defects requiring further adjustment.
- Keep 3D rotation and hover available. Hide axes only when Tao explicitly asks, following the shared hidden-axis rules where practical.

## Compact Offline HTML Export

- For interactive requests, deliver HTML without unsolicited static SVG/PNG/PDF copies. Use one shared, version-matched `plotly.min.js` in the output directory rather than embedding the full library in every page. Generate the JS from the same installed Plotly used to generate the figures, for example with `plotly.offline.get_plotlyjs()`.
- Reference the shared `plotly.min.js` and `tao-fonts.css` with relative paths. This is an offline folder bundle: when delivering or sharing, include the HTML and both companion files. Prefer this bundle over CDN dependencies by default. If Tao explicitly requires a single self-contained file, embed its resources once and accept the larger size.
- Serialize each figure only once. Reuse its `data` and `layout` in `Plotly.newPlot`; do not emit the entire figure JSON twice to access each property. Share one JS/font payload across plots in a combined page as well.
- Keep hover, zoom, pan, legend toggles and 3D rotation available as appropriate. A compact modebar with `displaylogo=False` is suitable. Preserve data precision and sampling when reducing file size.
- Example page initialization after loading the shared stylesheet and JS:

```javascript
async function renderFigure(figure) {
  // Pass the figure object that was serialized once into the page.
  await document.fonts.load('12px "Tao Helvetica"');
  await Plotly.newPlot('figure', figure.data, figure.layout,
    {displaylogo: false, responsive: false, scrollZoom: true});
}
```

- A toolbar SVG download does not automatically embed shared webfonts or convert text to paths. Do not describe it as the profile's font-stable publication SVG without separately verifying font preservation.

## Verification

Verify the exported folder in a browser, including offline loading of JS and the actual font face, labels/colorbars, fixed XY box sizes and relevant interactions. Test hover, legend toggles, zoom and rotation as applicable. When comparing to another backend, verify the numerical data, uncertainties and bins, rather than requiring pixel-identical rendering. Temporary screenshots are for QA; do not deliver extra image formats unless requested.
