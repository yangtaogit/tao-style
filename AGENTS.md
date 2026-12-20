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
2. Read `references/style-profile.md` for the shared palette, gradients, and fonts.
3. For scientific plotting work, read `references/scientific-plotting.md`, then `references/matplotlib.md` (Matplotlib helper) or `references/plotly.md` (Plotly and interactive HTML).
4. For scientific slide reports in PowerPoint, HTML, or Beamer, read `references/scientific-slides.md`.
5. For academic documents or `tao-document` work, read `references/academic-documents.md`.
6. Use `scripts/apply_tao_style.py` as the Python/Matplotlib implementation helper.

## Active Style Modules

- Scientific plotting is the mature first module.
- Scientific slides in PowerPoint, HTML, or Beamer are the active second module, all based on the templates in `https://github.com/yangtaogit/tao-slides`.
- Academic documents with the `https://github.com/yangtaogit/tao-document` template are the active third module.

## Where Rules Live

Every rule has one home. Do not restate rules in this file or copy them between references; link to the home instead.

| Rule | Home |
|---|---|
| Invocation, consent and template questions, workflow order | `SKILL.md` |
| Palette and gradient values, fonts, font loading, general principles | `references/style-profile.md` |
| Plotting rules and their values for any stack (axes, ticks, color decisions, lines, histograms, legend, axes box, 3D, export, QA) | `references/scientific-plotting.md` |
| Matplotlib helper usage, call order, and Matplotlib-only parameters | `references/matplotlib.md` |
| Plotly mapping and interactive HTML export | `references/plotly.md` |
| Slides (PowerPoint, HTML, Beamer); academic documents | `references/scientific-slides.md`; `references/academic-documents.md` |

When a value changes, update its home, the matching constant in `scripts/apply_tao_style.py`, and `README.md` where it shows the value, then regenerate the affected examples.

## README Audience Policy

- Keep `README.md` user-facing: describe what the Skill does, show examples, and explain installation, updating, and usage.
- Do not put personal development notes, local WSL paths, validation workflows, repository maintenance rules, or release-management reminders in `README.md` unless they are necessary for users.
- Put agent/developer-facing instructions in `AGENTS.md` instead.
- When the Skill changes, update corresponding user-facing README content only if public behavior, installation, usage, or documented style output changes.
- Keep README Chinese first; keep the English version synchronized when changing user-facing content.

## Development Workflow

- Keep reusable rules in `references/`, each in its home from "Where Rules Live".
- Keep `SKILL.md` concise and runtime-only; detailed examples, palettes, export presets, and font notes belong in `references/` or `assets/`, and maintenance notes belong here.
- Do not add unrelated documentation files; installed files should directly support the workflow.
- Keep deterministic plotting helpers in `scripts/apply_tao_style.py`, grouped by backend when needed. Add helpers for non-Matplotlib stacks only when repeated use justifies them.
- Keep formal examples in `example/`; keep throwaway visual tests in `test/`.
- `test/` is ignored by git and is not installed.
- When a visual preference is confirmed, update its home reference.
- When scientific plotting behavior changes, update `references/scientific-plotting.md` (and `references/matplotlib.md` or `references/plotly.md` for implementation details) and regenerate affected examples.
- When scientific slide behavior changes, update `references/scientific-slides.md`.
- When academic document behavior changes, update `references/academic-documents.md`.
- When helper behavior changes, update `scripts/apply_tao_style.py` and `references/matplotlib.md`, and run representative examples.
- Do not commit throwaway files from `test/`.

## Open Preferences

Not yet specified by Tao; until confirmed, the Skill uses conservative defaults.

- Scientific plotting: default journal and slide figure sizes; a diverging colormap for signed data; further multi-panel details.
- Scientific slides: preferred report structure for group meetings, conference talks, and thesis/defense talks; title slide metadata style; default section slide style; default bibliography style; whether backup slides are generated by default.
- Generated images, scientific diagrams, and documents: refine when Tao adds explicit preferences.

## Repository Layout

```text
tao-style/
|-- SKILL.md                          # Skill entry point and usage workflow
|-- AGENTS.md                         # Project guidance for coding agents
|-- agents/openai.yaml                # Codex UI metadata
|-- references/style-profile.md       # Shared palette, gradients, and fonts
|-- references/scientific-plotting.md # Scientific plotting rules for any stack
|-- references/matplotlib.md          # Matplotlib helper usage and call order
|-- references/plotly.md              # Plotly mapping and interactive HTML export
|-- references/scientific-slides.md   # Scientific slides: PowerPoint, HTML, Beamer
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
