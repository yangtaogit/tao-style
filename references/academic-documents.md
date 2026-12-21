# Academic Documents

Use this reference when Tao asks to create, edit, format, or export an academic document, manuscript, report, note, handout, or document-style deliverable.

## Template Selection

- When Tao asks for an academic document and no template is specified, ask whether to use the `yangtaogit/tao-document` template.
- If the user already gives a template, venue requirement, or target format, follow that instruction directly.

## Template Protocol

- When the `yangtaogit/tao-document` template is used, its source is the separate repository `https://github.com/yangtaogit/tao-document`. Its files, layout, and build commands are documented there, not here.
- Before generating content, fetch or locate the template and read its README, `AGENTS.md` if present, and its examples, class/style files, and assets. When they differ from this file, the template's rules win.
- Do not assume or invent template filenames, directory layout, document class, package choices, or build commands without checking the actual template. If network access is unavailable and no local copy exists, ask Tao for the template files or permission to proceed with a minimal temporary document.
- Generate content in a copied template or a new project directory. Do not directly modify the template source unless Tao explicitly asks to modify the template itself.

## Relationship to Tao Style

- Apply the confirmed typography, color, figure, table, and export preferences from `references/style-profile.md` where they fit the document format.
- Figures inserted into documents should follow `references/scientific-plotting.md` unless Tao provides existing figures or asks for another style.
- Keep document layout decisions subordinate to the chosen template when the template already defines page geometry, heading hierarchy, captions, bibliography style, or build workflow.

## Unknowns

- Treat document-specific fonts, page geometry, heading style, caption style, table style, bibliography style, and export targets as template-defined until Tao confirms additional preferences.
