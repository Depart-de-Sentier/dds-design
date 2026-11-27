# Départ de Sentier — Design System

Version 1.4.0 · 2026-11-27 · Canonical specification. Where any template, `DdS Design Theme.md`, `dds.css` or `Guidelines.pdf` disagrees with this file, this file wins and the conflict is flagged.

Character: modern, minimal, clarity-first. Calm earthy palette, one typeface, generous spacing, soft green-tinted shadows, topographic contour texture used sparingly.

## 1. Colour tokens

| Token | Value | Role |
|---|---|---|
| color-primary (dark green) | #3C5343 | Logo, headings, primary buttons, dark panels |
| color-surface (beige) | #F0EBE1 | Default page / slide / document accent background |
| color-accent (sage) | #84AE99 | Single accent: tags, focus rings, underlines, decorative fills |
| color-text (charcoal) | #2B2B2B | Body text on light surfaces |
| color-green-700 | #2D3F33 | Pressed state, deep panels |
| color-green-500 | #4A6652 | Hover for primary |
| color-sage-600 | #6D9886 | Hover for sage |
| color-white | #FFFFFF | Raised cards on beige only; text on dark green |
| color-surface-subtle | #E8E6D9 | Subtle raised surface |
| color-surface-muted | #E0DED1 | Muted fill, placeholders |
| color-border | #D4D2C5 | Hairline borders |
| color-text-muted | #555555 | Secondary text |
| color-text-on-dark | #FFFFFF (92% for secondary) | Text on dark green |

No other colours. No blues, purples, teals, invented accents, or decorative gradients.

### Contrast (WCAG 2.2 AA, measured)

| Pair | Ratio | Use |
|---|---|---|
| #2B2B2B on #F0EBE1 | ≈12:1 | Body text: pass |
| #3C5343 on #F0EBE1 | ≈7:1 | Headings, links: pass |
| #555555 on #F0EBE1 | ≈6.3:1 | Muted text: pass |
| #FFFFFF on #3C5343 | 8.4:1 | Text on dark: pass |
| #2B2B2B on #84AE99 | 5.7:1 | Text on sage: pass |
| #84AE99 on #3C5343 | 3.4:1 | Large text / UI only |
| #84AE99 on #F0EBE1 | ≈2.1:1 | Never for text |
| #FFFFFF on #84AE99 | 2.5:1 | Never for text |

Rule (CR-001, approved): sage never carries text on light surfaces; text on sage fills is charcoal, never white. Sage on dark green only for large text or UI marks.

## 2. Typography

- Family: Nunito, all outputs. Web stack: `'Nunito', system-ui, -apple-system, 'Segoe UI', sans-serif`. Weights 300 / 400 / 600 / 700.
- Office (PowerPoint, Word): Nunito in both theme font slots (major and minor), fonts embedded on save. Fallback Arial, only where Nunito cannot be embedded or installed. HTML email: Nunito with Arial fallback (most clients ignore web fonts).
- Headings: 600, color-primary, tracking −0.01 to −0.02em, sentence case.
- Display: 300 at large sizes (hero, title slides, section titles). Never 300 for body.
- Body: 16px / line-height 1.7 on screen; leads 1.8.
- Eyebrow / meta: uppercase, small, 600, tracking 0.05em (e.g. slide eyebrows "WHO WE ARE").
- Scale (rem): xs .75 · sm .875 · base 1 · lg 1.25 · xl 1.5 · 2xl 1.75 · 3xl 2 · 4xl 2.5 · 5xl 3.
- Print sizes: see section 8.

## 3. Space, radius, shadow, motion, layout

- Spacing: 8 / 16 / 24 / 40 / 64 / 96 px (xs → 2xl).
- Radius: 6 small · 8 default (buttons, inputs, cards) · 12 feature cards · pill for tags/badges.
- Shadows, green-tinted only: sm `0 2px 12px rgba(60,83,67,.06)`, md `0 4px 16px rgba(60,83,67,.08)`, lg `0 8px 24px rgba(60,83,67,.15)`.
- Motion: 0.2s ease for colour/shadow/transform; fade-in-up 8–10px over 0.4s on enter. Nothing bouncy.
- Layout: max content width 1080px, 40px side padding. Signature two-up split (dark green half / beige half) for equal-weight choices.

## 4. Components

- Button: primary solid dark green, white text; hover green-500 and lift 1–2px. Accent: sage fill, charcoal text (CR-001), hover sage-600. Outline: dark green border and text.
- Card: white on beige, 1px color-border hairline; hover border sage plus shadow-md. Dark cards lift 4px on hover. No coloured left borders, no heavy borders, no frosted glass.
- Tag: pill, sage (charcoal text), green (white text) or outline.
- Badge: status pill, optional pulsing sage dot.
- Input: labelled; border turns sage on focus; no glow.
- Link: dark green, underline; hover keeps dark green text and turns the underline sage (CR-001).
- Tables (documents): header row dark green with white text, or bold dark green on beige; hairline color-border rules; no zebra colours outside the palette.

## 5. Brand graphics and imagery

- Logo: dark green on light; white on dark green. Source: project file `Green Logo2x.png`, repo `Depart-de-Sentier/dds-logo`. Never recolour outside these two, stretch, or add effects.
- Topographic contour pattern (from the logo mark): background texture at 8–12% opacity, mainly on dark sections and title/closing slides. Never loud, never behind body text at full strength.
- Icons: sparse inline SVG, monochrome currentColor, 1.5–2px stroke, rounded caps. Lucide as substitute set, flagged.
- No emoji.
- Photography: calm landscape/nature (Guidelines.pdf examples), credited.

## 6. Voice and copy

Calm, sincere, plain-spoken, first-person plural. No hype, no exclamation marks. Sentence case for headings, buttons, nav; Title Case only for proper nouns (Brightcon, Sentier, Brightway, Agribalyse). Keep French accents: Départ de Sentier. Meta separated by mid-dot `·`.

## 7. Output formats

- Web: CSS custom properties exactly as in section 1–3.
- PowerPoint theme colours: dk1 #2B2B2B · lt1 #FFFFFF · dk2 #3C5343 · lt2 #F0EBE1 · accent1 #3C5343 · accent2 #84AE99 · accent3 #2D3F33 · accent4 #6D9886 · accent5 #555555 · accent6 #D4D2C5 · hlink #3C5343 · folHlink #2D3F33. Fonts: major and minor Nunito.
- Word: theme as above; styles Title, Subtitle, Heading 1–3, Normal, table style per section 4. Footer: "Départ de Sentier, Dorfsteig 8, 5223 Riniken AG, Switzerland · www.d-d-s.ch · VAT CHE-329.638.515".
- Invoices and certificates: A4 portrait unless the template says otherwise, print-safe (no full-bleed fills required for meaning, text ≥ 4.5:1).
- Charts: palette order dark green, sage, charcoal #555555, border #D4D2C5; colour never the only carrier (direct labels, patterns or markers).
- File naming (minutes): `DdS Meeting Minutes_YYYYMMDD_MeetingName`.

## 8. Print (A4)

Type scale (Nunito):

| Style | Size / weight | Colour | Spacing |
|---|---|---|---|
| Title | 28 pt Light 300, line 1.15 | color-primary | |
| Subtitle | 14 pt Regular 400 | color-text-muted | |
| Heading 1 | 18 pt SemiBold 600 | color-primary | 18 pt before, 6 pt after |
| Heading 2 | 14 pt SemiBold 600 | color-primary | 14 pt before, 4 pt after |
| Heading 3 | 11 pt SemiBold 600 | color-primary | 10 pt before, 3 pt after |
| Body (Normal) | 10.5 pt Regular, line spacing 1.4 | color-text | 6 pt after |
| Table, caption | 9 pt | color-text / muted | |
| Eyebrow | 8.5 pt SemiBold, uppercase, +0.05em (Word: expanded 0.5 pt) | color-primary | |
| Footer | 8 pt | color-text-muted | |

Minimum printed size: 8 pt.

Margins:
- Reports, minutes, invoices: A4 portrait, 25 mm all sides (measure 160 mm). Footer baseline 12 mm from bottom edge.
- Certificates: A4 landscape, 20 mm all sides.

Logo:
- Clear space unit x = cap height of the wordmark letters (≈31% of logo height). Keep x free on all sides.
- Minimum size: 30 mm wide in print, 120 px on screen.
- File: use `Green Logo2x.png` (green) unmodified; it carries about 0.9x clear space as built-in padding. Sizes below are the visible logo width, excluding that padding.
- Placement: reports, minutes, invoices 55 mm wide, top right, aligned to the right margin, 15 mm from top edge (sits in the top margin), first page only. Certificates 60 mm wide, centred at the top margin.

Certificates: white page, no full-bleed fill; contour texture at 9% opacity in two opposite corners.

Invoices:
- If a Swiss QR-bill is used, the bottom 105 mm (receipt 62 mm + payment part 148 mm) is reserved. Its layout and fonts follow the SIX QR-bill style guide, not this system. DdS content ends above 192 mm.
- Recipient address on the right (118 mm from left, 50 mm from top, 72 × 30 mm), pending check against DdS envelopes.

## 9. Projected slides

Reference: `DdS ppt template.pptx`, canvas 20 × 11.25 in (16:9). Sizes below are for this canvas. For a standard 13.333 × 7.5 in canvas divide by 1.5.

| Element | Size (template canvas) | Colour |
|---|---|---|
| Title slide: title | 80 pt | color-primary |
| Title slide: presenter | 42.75 pt | color-primary |
| Title slide: event | 26 pt | color-text-muted |
| Eyebrow (above slide title) | 18 pt, uppercase, wide tracking | color-primary on beige; white on dark green |
| Slide title | 58 pt | color-primary |
| Subtitle | 32 pt | color-primary |
| Body / bullets | 30 pt (problem-statement text 33 pt) | color-text; bullets sage |
| Card name / role (team slide) | 18 pt | color-primary / color-text-muted |
| Section header title | 85 pt | white on dark green |
| Closing title / message | 83 pt / 36 pt | white on dark green |
| Slide number | 18 pt | color-primary |

Minimums (template canvas, standard-canvas equivalent in brackets):
- Any text: 18 pt (12 pt).
- Body text: 27 pt (18 pt).
- Chart and table labels: 21 pt (14 pt); source lines may use the 18 pt minimum.

Rules:
- Text on slides meets WCAG 2.2 AA; sage is never a text colour on slides, on any background. Sage is used only for bullets and decorative marks.
- Muted grey #555555 only for secondary text (event line, roles, sources).
- No automatic text shrinking (autofit with font scale) in templates: resize the box or cut text instead, so minimums hold.
- Theme colours and fonts as in section 7. Logo and slide layouts follow the template (logo top-left on the title slide, small logo top-right on content slides, white logo on the closing slide).
- Charts: lines and axes at least 3 pt on this canvas (2 pt standard), direct labels, colour never the only carrier.
- Density: at most 6 bullets or about 40 words per content slide.

## 10. Open items

- CR-001 implementation: website (`dds.css`), Sentier and conference UIs still use sage link-hover text and white-on-sage buttons; to be updated to section 4.
- Invoice address window position to be verified against DdS envelopes; QR-bill dimensions to be confirmed against the current SIX style guide.
- PPT template copy: "Presentation Title" should be sentence case; slide 4 "methodological rational" should be "rationale".
- `dds.css` and `DdS Design Theme.md` still use beige #F0EEE1; to be updated to #F0EBE1.
- Guidelines.pdf lists Urbane Rounded and hex #F0E9E1; superseded by this file.
