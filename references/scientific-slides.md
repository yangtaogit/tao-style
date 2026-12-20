# Scientific Slides

## Scope

Use this reference when Tao asks for a scientific slide report, research presentation, seminar slides, group meeting slides, or defense-style slides, in PowerPoint, HTML, or Beamer.

## Output Format Protocol

- Tao Style supports three slide formats, each with a template in `yangtaogit/tao-slides` (`https://github.com/yangtaogit/tao-slides`): PowerPoint, HTML, and Beamer.
- When Tao asks to generate a slides report or scientific presentation and has not specified a format, ask which of the three to use.
- If the user already gives a template, venue requirement, or target format, follow that instruction directly. Another format, such as Markdown slides, is built as requested while keeping confirmed Tao Style visual preferences where practical.
- When an available skill handles the format, follow its creation and QA workflow while the template and Tao Style set the visual choices.

## tao-slides Templates

- Before generating, retrieve or locate `tao-slides` and read its README and `AGENTS.md`: they define the page size, font sizes, fonts, layout, and content rules for all three templates. When they differ from this file, the template's rules win.
- Templates: PowerPoint `powerpoint/slides.pptx`; HTML `html/report-template.html`; Beamer `beamer/` (`slides.tex` in English, `slides_chinese.tex` in Chinese, built with XeLaTeX through the template's `Makefile`).
- Do not invent template file names, layouts, class names, theme names, Makefile targets, or package options when the template is unavailable. If network access is unavailable and no local copy exists, ask Tao for the template files or permission to proceed with a minimal temporary deck.
- Work in a copy or a new project directory rather than editing the template source in place, unless Tao explicitly asks to modify the template.
- Preserve the template's masters, layouts, macros, theme settings, fonts, colors, logos, and page numbering unless Tao asks to change them. Slide text keeps the template fonts; Tao Style typography applies to the figures.
- PowerPoint: reuse the template's title, subtitle, text boxes, and bullet levels as native, editable text.
- HTML: the deck plays directly in a browser without a build step; check its keyboard navigation and print layout after editing.
- Beamer: compile with the template's documented command (`make`, `make cn`). If no command is documented, inspect the project for `Makefile`, `latexmkrc`, build scripts, or main `.tex` files before choosing a compiler.

## Slide Content Style

- Prefer a clear research narrative: motivation, problem, method, key results, implications, and next steps.
- Keep each slide focused on one main message.
- Use concise slide text; move derivations, implementation details, or long explanations to backup slides when needed.
- Use section or transition slides only when they help the audience follow the report structure.
- Keep equations readable and avoid dense multi-line derivations on main-result slides.
- Keep code snippets short and include them only when implementation details matter.

## Figures and Tables

- Use Tao Style scientific plotting rules for newly generated plots unless Tao asks otherwise.
- Use vector figures: SVG in PowerPoint and HTML, inserted with proportional scaling and without frames or backgrounds, never replaced by PNG, JPEG, or screenshots; PDF in Beamer, because LaTeX does not include SVG directly. Interactive HTML figures follow [plotly.md](plotly.md#compact-offline-html-export).
- Size each figure for its slide placeholder before plotting, as described in [scientific-plotting.md](scientific-plotting.md#axes-box-canvas-and-colorbars), rather than scaling it on the slide.
- Keep figure labels, units, legends, and annotations readable at slide size.
- Use `Quantity [Unit]` axis label format for scientific plots in slides.
- Avoid overcrowding slides with many panels; split across slides or use a staged explanation when comparison would become hard to read.
- For tables, prefer compact tables that support the slide's main message; move full tables to backup slides.

## QA Checklist

- Slides do not have overfull text boxes, clipped figures, or unreadable labels.
- The title, author, affiliation, date, and section structure match Tao's request.
- The template's masters or theme, fonts, colors, and page numbers are intact.
- PowerPoint: the `.pptx` opens, text and lists are native and editable, and figures are vector SVG.
- HTML: the deck plays in a browser with keyboard navigation, and figures load from stable relative paths.
- Beamer: the deck compiles without LaTeX errors, figures are included from stable relative paths, bibliography and citations compile if references are used, and the output includes the source `.tex` project and a compiled PDF when the environment supports compilation.
