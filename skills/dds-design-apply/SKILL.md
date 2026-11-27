---
name: dds-design-apply
description: Convert any document, slide deck, webpage, UI, chart, invoice, certificate or graphic into the Départ de Sentier (DdS) design system. Use when asked to restyle, rebrand or make something DdS-styled.
---

# Apply the DdS design system

Turns any input (Word/PDF/Markdown document, PowerPoint/Google Slides deck, URL or HTML page, app UI or screenshot, chart, invoice, certificate, social/email graphic) into a DdS-styled output.

## 0. Load the rules

All values (colours, fonts, sizes, margins, logo, components) live in `design-system.md`. This skill holds only the procedure, so the spec is the single place to change rules.

1. Find the spec, in this order: `design-system.md` at the root of the `dds-design` repo; the DdS Design project on claude.ai (`claude/design-system.md`, read with the Projects tool). If neither is reachable, stop and ask the user for it. Do not work from memory.
2. Read the sections for the output type: 1–6 always; 7 for format settings; 8 for A4 documents, invoices, certificates; 9 for slides.
3. Use the assets and templates next to the spec:
   - Logo: `assets/logo/dds-logo-green.png` (project file `Green Logo2x.png`, unmodified) and `assets/logo/dds-logo-white.png`.
   - Slides: `templates/powerpoint/DdS_ppt_template.pptx`.
   - Word: `templates/word/DdS General Report Template.docx`, `templates/word/DdS Meeting Minutes Template_YYYYMMDD_MeetingName.docx`.
   - Web: `tokens/dds-tokens.css` (generated from `tokens/tokens.json`).
4. Templates and tokens implement the spec. If one disagrees with `design-system.md`, follow the spec and flag the conflict.
5. Never change the system silently. If the spec does not cover a case, use the calmest option built from existing tokens, mark it `TODO(dds)` in code or as a comment, and list it in the report as a proposed rule.

## 1. Workflow

1. Identify input type and target format. Default: keep the input's format (docx in, docx out; pptx in, pptx out; URL in, HTML out). If the user names another format, use that.
2. Extract content and structure: heading hierarchy, lists, tables, figures, charts, metadata. Keep content verbatim. Do not rewrite copy unless asked; flag copy that breaks DdS voice (spec section 6) as suggestions.
3. Map each element to a spec token or component. Replace every off-palette colour and every non-Nunito font.
4. Build from the matching template, using the format skill (docx, pptx, xlsx, pdf) or HTML:
   - Web / UI: import `tokens/dds-tokens.css` and use the variables, never raw hex in components. Build components as in spec section 4. For a URL, keep the page's information architecture and copy; for a framework codebase, map to native components.
   - Slides: start from the PPT template and its layouts; apply section 9 sizes scaled to the canvas in `ppt/presentation.xml` (`sldSz`).
   - Word / reports / minutes: start from the Word templates; apply section 8.
   - Invoices and certificates: section 8 (QR-bill zone, address window, certificate layout).
   - Charts: series colours and labelling per section 7; load the dataviz skill.
5. Verify (section 2 below).
6. Report briefly: which spec tokens and sections were used, conflicts found, uncovered cases with proposed rules, substitutions (for example Lucide icons, Arial fallback).

## 2. Verify before delivering

1. Render the output (HTML via Playwright screenshot; pptx/docx/pdf converted to images) and look at it.
2. Run the dds-design-review checks on the result: colours and fonts against the spec, contrast of every text/background pair, minimum sizes for the medium, logo file, size and clear space, page size and margins, no autofit shrinking in slides.
3. Fix every failure before delivery; list anything left unresolved in the report.

## 3. Changing the system

Spec changes go to the user as a change request: what changes, why, affected outputs, before/after. Only after approval: update `design-system.md`, add a `CHANGELOG.md` entry (date, version, change, reason), update `tokens/tokens.json` and rerun `python tokens/build_css.py` if tokens changed, and update affected templates.
