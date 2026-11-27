# DdS design system

The design system of Départ de Sentier (DdS): the rules, the tokens, the templates and the logo used for everything DdS produces, from slides and reports to web tools such as Sentier.

## What is here

| Path | What it is | Who uses it |
|---|---|---|
| `design-system.md` | The specification. Every colour, font, size, margin and component rule. If anything else in this repo disagrees with it, the spec is right. | Everyone |
| `CHANGELOG.md` | Every approved change to the spec, with date, version and reason. | Everyone |
| `assets/logo/` | `dds-logo-green.png` (the master file, unmodified) and `dds-logo-white.png` (for dark green backgrounds). Both include the required clear space as padding. | Everyone |
| `templates/powerpoint/` | `DdS_ppt_template.pptx`, 20 × 11.25 in canvas. | Slides |
| `templates/word/` | General report and meeting minutes templates, A4. | Documents |
| `tokens/tokens.json` | Design tokens in the W3C design tokens format, derived from the spec. | Web |
| `tokens/dds-tokens.css` | CSS custom properties generated from `tokens.json`. Do not edit by hand. | Web |
| `skills/` | Two Claude skills: `dds-design-apply` (restyle anything into DdS design) and `dds-design-review` (audit a file against the spec). | Claude users |

## Quick start

### Slides and documents

Copy a template from `templates/`, do not edit the template itself. Install the full Nunito family from [Google Fonts](https://fonts.google.com/specimen/Nunito) first: the templates use Nunito Light and Nunito SemiBold, which fall back to another font if only regular Nunito is installed. In PowerPoint and Word, turn on "Embed fonts in the file" before sending files to people outside DdS.

### Web interfaces

```html
<link rel="stylesheet" href="tokens/dds-tokens.css">
```

```css
.button-primary {
  background: var(--color-primary);
  color: var(--color-text-on-dark);
  border-radius: var(--radius);
  font-family: var(--font-sans);
}
```

Use the variables, never raw hex values. Components (buttons, cards, tags, inputs, links) are described in section 4 of the spec. Two accessibility rules to remember: sage (`--color-accent`) is never a text colour on beige or white, and text on a sage fill is charcoal, never white.

The four old names used by the current website stylesheet (`--color-dark-green`, `--color-beige`, `--color-sage`, `--color-charcoal`) are kept as aliases so `dds.css` keeps working while it migrates.

### Claude skills

- Claude apps (claude.ai, desktop): zip a skill folder (for example `skills/dds-design-apply/`) and upload it under Customize > Skills. Team and Enterprise members can also share a skill directly from there.
- Claude Code: link the skills into the project skills folder once, from the repo root:

  ```bash
  mkdir -p .claude/skills && ln -s ../../skills/dds-design-apply ../../skills/dds-design-review .claude/skills/
  ```

The skills read `design-system.md` from this repo, so they follow the spec without being edited when it changes.

## Changing the system

1. Open an issue or pull request describing the change: what changes, why, which outputs are affected, before and after.
2. Once approved, update `design-system.md` and add an entry to `CHANGELOG.md`.
3. If tokens change, update `tokens/tokens.json` and run `python tokens/build_css.py`.
4. Update any affected template.

Keep the system small: reuse an existing token before adding one, and check WCAG 2.2 AA contrast for every colour change.

## Logo and licence

Logo rules (colours, clear space, sizes, placement) are in sections 5 and 8 of the spec. This repo has no licence file yet; until one is added, ask DdS before reusing its contents outside DdS work.
