# Tao Style Profile

The visual identity shared by every Tao Style module: palette, gradients, fonts, and general principles. Module rules live in [scientific-plotting.md](scientific-plotting.md) (implemented in [matplotlib.md](matplotlib.md) and [plotly.md](plotly.md)), [scientific-slides.md](scientific-slides.md), and [academic-documents.md](academic-documents.md).

## Color

- Core anchors (`tao-core`): deep blue `#2A2F80`, black `#000000`, gray `#808080`.
- Emphasis: muted red `#B04A4A`, only for explicit emphasis; it is never part of the ordinary sequence.
- Series colors for independent categories, per count: 1 series `#2A2F80`; 2 series `#2A2F80`, `#808080`; 3 series `#2A2F80`, `#808080`, `#000000`.
- Tao palette (`tao`): `#2A2F80`, `#3953A5`, `#4378BC`, `#6FCCDE`, `#99CB6F`, `#F6EB14`, `#F67F21`, `#EE2024`, `#7D1415`. Taken discretely in order, it is the categorical fallback above three groups; interpolated across its full range, it is the default gradient for ordered parameter sweeps, progressing from deep blue through cyan, green, yellow, and orange to red. This is a color-sequence encoding, not a light-to-dark scale.
- Single-hue gradients, optional alternatives:
  - Tao blue (`tao-blue`), based on deep blue `#2A2F80`: `#EEF1F8`, `#C8D2EA`, `#8799CF`, `#4E5CA4`, `#2A2F80`.
  - Tao gray (`tao-gray`), near-white to black: `#EDEDED`, `#C9C9C9`, `#9A9A9A`, `#5F5F5F`, `#000000`.
- Family gradients for data whose semantics call for green or red: tao green (`tao-green`) `#EFF9EA`, `#C7EBB4`, `#92D982`, `#55BE55`, `#2BA13C`, `#158029`, `#0E5A20`; tao red (`tao-red`) `#FCEFEC`, `#F8C4BA`, `#F09083`, `#DD4B3E`, `#9E1A15`. These two are deliberately brighter than the categorical colors; the emphasis red `#B04A4A` is a categorical color and not part of the tao red gradient.
- Which encoding to use, how to sample gradients, and where colorbars go are plotting decisions in [scientific-plotting.md](scientific-plotting.md#color).
- Accessibility: prefer colorblind-aware palettes and avoid encoding critical distinctions by color alone.
- Contrast: ensure text, markers, and lines remain readable on the final background.

## Typography

- Latin text: Helvetica.
- CJK text: 宋体, using `SimSun` on Windows, `Songti SC` on macOS, and `Noto Serif CJK SC` as a Linux fallback when 宋体 is unavailable; in code, list the names in that order.
- Mathematics: Computer Modern, for real mathematical expressions.
- The Skill bundles Helvetica under `assets/fonts/helvetica/`. Load it only in the current rendering process when the backend supports local registration ([matplotlib.md](matplotlib.md) for Matplotlib, a document-local `@font-face` in [plotly.md](plotly.md) for HTML). Never copy bundled fonts into system or user font directories; keep font selection explicit in code and prefer backend-local loading over environment-wide installation.
- Use a Helvetica-compatible fallback such as `Arimo`, `Noto Sans`, or `Nimbus Sans` only when the backend cannot load local fonts, process-local loading fails, or the bundled files are unavailable. Disclose the substitution, and prefer a fallback with complete superscript glyphs when log-axis labels need them.

## Generated Images and Diagrams

- Generated images and diagrams are part of Tao Style, but their detailed specification is intentionally lighter than the scientific plotting module.
- Use the same general visual identity when relevant: clean composition, restrained colors, readable labels, and clear spatial hierarchy.
- Text in generated images: avoid unless necessary; if necessary, verify spelling and legibility.
- Scientific diagrams: prioritize clarity, correct labels, and clean spatial hierarchy over decoration.
