---
name: dds-design-review
description: Audit an existing file, webpage, deck, template or UI against the DdS design system and list each deviation with a concrete fix. Use when asked to check, review or audit something for DdS brand compliance.
---

# Review against the DdS design system

Produces a deviation list, not a restyled file. To fix the deviations, use the dds-design-apply skill. The dds-design-apply skill also runs these checks as its final step.

## 1. Load the spec

Find `design-system.md`: at the root of the `dds-design` repo, or in the DdS Design project on claude.ai (`claude/design-system.md`). If neither is reachable, stop and ask. All expected values come from the spec; this skill holds only the checks. The spec also overrides templates, `tokens/`, the website's `dds.css` and the old `Guidelines.pdf`.

## 2. Extract what the file actually uses

- HTML/CSS/URL: every colour (hex, rgb, hsl, named), font-family, weight, size, border, radius, shadow, gradient. Note whether values come from CSS variables (`tokens/dds-tokens.css`) or are hard-coded.
- pptx/docx/xlsx: unzip; read the theme (`*/theme/theme1.xml`: clrScheme, fontScheme), `styles.xml`, slide masters and layouts, and direct formatting (`a:srgbClr`, `w:color`, `w:shd`, `a:latin`, `w:rFonts`, `sz`, `w:sz`). Page size and margins from `w:pgSz` / `w:pgMar`; slide canvas from `ppt/presentation.xml` (`sldSz`).
- PDF: fonts with `pdffonts`, page size with `pdfinfo`; render pages and sample colours.
- Images/screenshots: inspect visually; sample colours with Pillow when exact values matter.

## 3. Checks

1. Colours: every value is a spec token. Watch for superseded values listed in the spec's open items and changelog, and for Office default theme colours (4472C4, ED7D31, 44546A and similar).
2. Fonts: Nunito only (Arial only as declared fallback). Watch for Play, Aptos, Helvetica Neue, Montserrat, Varela Round, Raleway, Urbane Rounded.
3. Contrast: compute WCAG 2.2 ratios for every text/background pair (≥ 4.5 body, ≥ 3 large text and UI marks). Sage is never text on light surfaces or on slides.

   ```python
   def lum(h):
       c=[int(h.lstrip('#')[i:i+2],16)/255 for i in (0,2,4)]
       c=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]
       return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
   def ratio(a,b):
       la,lb=sorted([lum(a),lum(b)],reverse=True); return (la+0.05)/(lb+0.05)
   ```

4. Sizes: print sizes and minimums (spec section 8); slide sizes and minimums scaled to the canvas (section 9); any `normAutofit fontScale` in slides.
5. Page and layout: A4, margins, footer, logo file, size, position and clear space (section 8); slide layouts match the template.
6. Charts: series colours, direct labels, colour never the only carrier.
7. Copy: sentence case, no emoji, no hype, typos, "Départ de Sentier" accents.

## 4. Report

A table, most severe first:

| # | Location | Found | Spec | Fix | Severity |
|---|---|---|---|---|---|
| 1 | Heading 2 style, styles.xml | color #0F4761 | color-primary #3C5343 | set Heading 2 colour to theme dk2 | high |

Severity: high = accessibility failure, text below a minimum size, wrong logo, off-palette colour or wrong font in visible text; medium = wrong weight/size/spacing/radius, autofit shrinking, direct formatting overriding the theme, superseded token; low = copy tone, case, typos, minor spacing.

Then, briefly: conflicts between the file's template and the spec (the spec wins); cases the spec does not cover, each as a proposed change request (what, why, affected outputs, before/after); redundancy or inconsistency across templates. Never edit `design-system.md` without the user's approval.
