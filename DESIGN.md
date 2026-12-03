---
name: "Luís Melo: GitHub profile metro map"
description: "One metro map on GitHub's own ground: four coloured lines, ink stations, outlined Hanken Grotesk, dark and light, wide and narrow."
colors:
  ink: "#1f2328"
  muted: "#59636e"
  control-red: "#d1372a"
  homelab-blue: "#0969da"
  observability-green: "#1a7f37"
  public-yellow: "#f2b600"
  on-line: "#ffffff"
  ink-dark: "#f0f6fc"
  muted-dark: "#9198a1"
  control-red-dark: "#ff5c4d"
  homelab-blue-dark: "#4aa3ff"
  observability-green-dark: "#3fd684"
  public-yellow-dark: "#ffcf24"
  on-line-dark: "#0d1117"
typography:
  display:
    fontFamily: "Hanken Grotesk"
    fontSize: "168px"
    fontWeight: 800
    lineHeight: 0.88
    letterSpacing: "-0.045em"
  headline:
    fontFamily: "Hanken Grotesk"
    fontSize: "40px"
    fontWeight: 800
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Hanken Grotesk"
    fontSize: "28px"
    fontWeight: 800
    letterSpacing: "-0.01em"
  lead:
    fontFamily: "Hanken Grotesk"
    fontSize: "27px"
    fontWeight: 600
    lineHeight: 1.3
  label:
    fontFamily: "Hanken Grotesk"
    fontSize: "22px"
    fontWeight: 600
  body:
    fontFamily: "Hanken Grotesk"
    fontSize: "21px"
    fontWeight: 400
    lineHeight: 1.48
  caption:
    fontFamily: "Hanken Grotesk"
    fontSize: "19px"
    fontWeight: 400
  small:
    fontFamily: "Hanken Grotesk"
    fontSize: "18px"
    fontWeight: 400
    lineHeight: 1.33
  plate:
    fontFamily: "Hanken Grotesk"
    fontSize: "19px"
    fontWeight: 800
  button:
    fontFamily: "Hanken Grotesk"
    fontSize: "24px"
    fontWeight: 800
rounded:
  plate: "18px"
  button: "31px"
  line-bend: "44px"
  line-bend-narrow: "30px"
spacing:
  sheet-wide: "1200px"
  sheet-narrow: "600px"
  margin-wide: "56px"
  margin-narrow: "26px"
  station-pitch: "112px"
  station-pitch-narrow: "104px"
  label-offset: "34px"
  repo-row: "150px"
  repo-row-narrow: "190px"
  toolbox-row-gap: "54px"
components:
  line-plate-control:
    backgroundColor: "{colors.control-red}"
    textColor: "{colors.on-line}"
    typography: "{typography.plate}"
    rounded: "{rounded.plate}"
    height: "36px"
    padding: "0 17px"
  line-plate-homelab:
    backgroundColor: "{colors.homelab-blue}"
    textColor: "{colors.on-line}"
    typography: "{typography.plate}"
    rounded: "{rounded.plate}"
    height: "36px"
    padding: "0 17px"
  line-plate-observability:
    backgroundColor: "{colors.observability-green}"
    textColor: "{colors.on-line}"
    typography: "{typography.plate}"
    rounded: "{rounded.plate}"
    height: "36px"
    padding: "0 17px"
  line-plate-public:
    backgroundColor: "{colors.public-yellow}"
    textColor: "{colors.ink}"
    typography: "{typography.plate}"
    rounded: "{rounded.plate}"
    height: "36px"
    padding: "0 17px"
  line-plate-outline:
    textColor: "{colors.ink}"
    typography: "{typography.plate}"
    rounded: "{rounded.plate}"
    height: "36px"
    padding: "0 17px"
  button-linkedin:
    backgroundColor: "{colors.public-yellow}"
    textColor: "{colors.on-line-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.button}"
    height: "62px"
    padding: "0 29px"
  station:
    backgroundColor: "{colors.ink}"
    size: "18px"
  station-public:
    backgroundColor: "{colors.ink}"
    size: "20px"
  interchange:
    backgroundColor: "{colors.ink}"
    size: "34px"
  station-label:
    textColor: "{colors.ink}"
    typography: "{typography.title}"
  station-note:
    textColor: "{colors.muted}"
    typography: "{typography.caption}"
---

# Design System: Luís Melo: GitHub profile metro map

## Overview

**Creative North Star: "The Transit Map"**

The profile is a single metro map. A reader takes in the name and role, follows the red control line down through the private projects to where it meets the blue homelab line, rides on to the green observability line and the yellow public repositories line, and can leave for LinkedIn from the one yellow button. Structure is carried by the lines themselves: where a topic starts, a plate names it; where two topics meet, an interchange marks it; where knowledge is still being built, the line turns to dots.

The map is drawn by `tools/render.py` and nothing else. GitHub's Markdown sanitizer allows no CSS, scripts or web fonts, so each sheet is built on one canvas with lettering outlined to paths, then cropped into SVG slices that `README.md` stacks edge to edge; slices exist so that the button and each repository station can be links. The slices have no background and sit on GitHub's canvas in either theme, which is why every colour has a light and a dark value.

This system replaced an earlier ink-linework "Drawing Sheet" that the owner rejected as dry, text-heavy and lifeless. The confirmed rejections on the other side are the dark-dashboard decorations the owner called AI slop: glows, a fake live terminal, number tiles, icons in cards, chips, a ticker, and slogan copy. The map answers both: colour and presence, very little text.

**Key Characteristics:**
- One drawing: a metro map on GitHub's own ground, transparent in both themes.
- Four line colours with fixed meaning, plus ink and one muted grey.
- Lines 14 units thick with round caps and rounded bends; ink station dots; ringed interchanges.
- Hanken Grotesk outlined to paths, in three weights: 800, 600, 400.
- Two sheets, 1200 and 600 units wide, each in dark and light, cut into linkable slices.
- Flat: no panels, cards, shadows, gradients or motion.

## Colors

Signal colours on a borrowed ground: four saturated line colours, one ink, one grey, each defined twice so the same map reads on GitHub's white and on its dark canvas. Values are the `PAL` dictionary in `tools/render.py`; the frontmatter mirrors it and `-dark` keys are the dark-theme partners.

### Primary
- **Control Line Red** (`control-red`, dark `control-red-dark`): The control line (private projects, top to bottom) and its plate; the centre dot of the AI agents interchange.

### Secondary
- **Homelab Line Blue** (`homelab-blue`, dark `homelab-blue-dark`): The homelab line, its dotted learning-next run, and its plate.

### Tertiary
- **Observability Line Green** (`observability-green`, dark `observability-green-dark`): The observability line and its plate; the centre dot of the Docker interchange.
- **Public Line Yellow** (`public-yellow`, dark `public-yellow-dark`): The public repositories line and its plate, and the one filled button on the sheet.

### Neutral
- **Sheet Ink** (`ink`, dark `ink-dark`): All lettering, every station dot, the ring of every interchange, the outlined Code plate.
- **Timetable Grey** (`muted`, dark `muted-dark`): Second line under a station name, the note beside a line plate, place name.
- **Plate White** (`on-line`): Lettering on red, blue and green plates. The yellow plate takes ink instead, since white fails on yellow.
- **Plate Black** (`on-line-dark`): Dark theme: lettering on every coloured plate. Both themes: lettering and arrow of the yellow button.

### Named Rules
**The Fixed Lines Rule.** Four colours, four meanings, never reassigned: red is control, blue is homelab, green is observability, yellow is public repositories. A colour appears only as its line, its plate, or the centre dot of an interchange onto that line. A fifth topic gets the outlined ink plate, not a fifth colour.

**The Borrowed Ground Rule.** No slice paints a background. The sheet sits on GitHub's own canvas in either theme, so every colour is chosen twice, once against white and once against GitHub's dark ground, and both palettes change together.

**The One Fill Rule.** The yellow LinkedIn button is the only filled control on the sheet and appears once. Its lettering is plate black in both themes.

## Typography

**Display Font:** Hanken Grotesk (variable, weight axis; outlined to paths, so there is no fallback)
**Body Font:** Hanken Grotesk

**Character:** One friendly, slightly geometric grotesque doing every job, from a 168-unit name to 18-unit notes. Contrast comes from weight and size alone: heavy names against light grey explanations, the way a network map sets station names against service notes.

Sizes are SVG user units on the 1200-unit sheet; the frontmatter writes them as px. The README column shows that sheet at roughly 70 to 80 percent, so 18 units is the floor.

### Hierarchy
- **Display** (`display`: 800, 168 units, line-height 0.88, -0.045em): The name, two lines, once per sheet (136 on the narrow sheet).
- **Headline** (`headline`: 800, 40 units, -0.02em): The Toolbox heading, the only section heading on the sheet (36 narrow).
- **Station name** (`title`: 800, 28 units, -0.01em): Station names on the control line (26 narrow). Repository names step down to 25 (20 narrow) and homelab station names to 23 (24 narrow), same weight.
- **Role** (`lead`: 600, 27 units, line-height 1.3): The two-line role statement under the name (26 narrow).
- **Stop label** (`label`: 600, 22 units): Observability station names: one-word stops with no description.
- **Body** (`body`: 400, 21 units, line-height 1.48): Toolbox item lists, wrapped at 880 units (20 on a 29 line, 540 units, narrow).
- **Caption** (`caption`: 400, 19 units): Station descriptions and the note beside a line plate, always in muted.
- **Small** (`small`: 400, 18 units, line-height 1.33): Repository descriptions (wrapped at 380 units; 17 on 23 at 226 narrow) and homelab station descriptions, in muted.
- **Plate** (`plate`: 800, 19 units): Lettering inside a line name plate.
- **Button** (`button`: 800, 24 units): Lettering of the LinkedIn button (20 narrow).

### Named Rules
**The Outlined Lettering Rule.** All lettering is Hanken Grotesk shaped with HarfBuzz (kerning and ligatures on) and written as glyph outlines. No text element, no font reference and no fallback face ever reaches the SVG, because GitHub loads none.

**The Three Weights Rule.** 800 for names, plates and the button; 600 for the role and one-word stops; 400 for everything explanatory. Muted is always 400. Nothing is italic, uppercase or letter-spaced wide; only the three largest sizes are tightened.

## Layout

The wide sheet is 1200 units across with a 56-unit left margin. The name sits top left; the control line runs down a column at x 720 with six stations every 112 units, labels 34 units to its right. The homelab line crosses at y 900 with station names alternating above and below the line so neighbours never collide; the observability line drops from Docker and runs back left; the public line leaves its last stop and snakes through three rows of two repository stations, 150 units per row. The Toolbox closes the sheet as the map key: plate on the left, items from x 250 in a column 880 units wide, 54 units between rows.

The narrow sheet is 600 units across with a 26-unit margin and runs the same network top to bottom: control stations every 104 units, the control line jogging 26 units aside so the homelab line can share its column, observability as a second column at x 340, repository rows 190 units tall, and Toolbox plates stacked above their items.

Slices are cut at fixed heights and stacked by `README.md` with `align="top"` and percentage widths (100, 40 + 60, 50 + 50), so no gap opens between them. The same slice names serve both sheets; a `picture` element chooses among four files.

**The Two Sheets Rule.** There are two drawings, not one scaled drawing: 1200 units wide with the control line down the right and the other lines running across, and 600 units wide with the same network run top to bottom. Type on the narrow sheet stays within a few units of the wide sheet because the narrow sheet is shown at roughly half the scale.

**The Wide First Rule.** Each picture lists its two wide sources (min-width 601px, dark then light) before its two narrow ones. GitHub rewrites prefers-color-scheme sources for visitors who force a theme and drops the width condition, so the first source wins; this order makes that fallback the wide sheet.

Known limit: a visitor who forces a GitHub theme while on a phone gets the wide sheet scaled down, because the rewritten sources no longer carry a width condition. It stays legible only by zooming; there is no fix available inside GitHub's sanitizer.

## Elevation & Depth

**The Flat Sheet Rule.** No shadows, gradients, glows, panels, cards or motion. Depth is drawing order only: lines first, stations on top of them, lettering last.

## Shapes

Everything is a circle, a capsule or a round-capped stroke. Lines are 14 units thick. Stations are ink discs (radius 9, radius 10 on the public line). Plates and the button are full capsules (radius half their height). The only outlined shape is the Code plate: a 2-unit ink stroke with no fill. On the narrow sheet the AI agents interchange stretches into an ink capsule (60 by 34) spanning the control and homelab lines where they run side by side.

**The Round Cap Rule.** Every stroke end is round and every bend is a quadratic corner of 44 units (30 to 36 on the narrow sheet), clamped to half the shorter leg. There are no square caps, mitred corners or diagonal runs other than the one jog where the narrow control line steps aside.

**The Dotted Run Rule.** A dotted run (dash 2, gap 22, round caps, the line's own colour and weight) means still learning. It is the only broken line on the sheet and is never used as decoration or as a divider.

## Components

### LinkedIn button
The one call to action, drawn rather than coded.
- **Shape:** full capsule, 62 units high (56 narrow).
- **Colour:** public yellow fill, plate black lettering at 24 extra-bold (20 narrow), followed by a drawn up-right arrow in a 2.6-unit plate black stroke.
- **States:** none of its own. It is an image inside a link; GitHub supplies the focus ring.

### Line name plates
- **Style:** capsule 36 high in the line's colour, 19-unit extra-bold lettering, 17 units of padding each side. White lettering on red, blue and green in the light theme, ink on yellow; plate black on all four in the dark theme.
- **Outline variant:** ink 2-unit stroke, no fill, ink lettering. Used for Toolbox rows that belong to no line (Code).
- **Use:** once where a line starts, with an optional muted note 14 units to its right, and again as row labels in the Toolbox.

### Stations
- **Stop:** ink disc on the line, name beside or centred on it in extra-bold, an optional one-line description in muted.
- **Interchange:** ink disc of radius 17 with a 7.5 dot in the colour of the line being joined. A line that hands over to another ends in an interchange instead of a stop.
- **Repository station:** radius 10 on the yellow line; name and a two-line description hang below it; the whole slice is the link.

### Toolbox key
- A headline, then one row per plate with its item list in body type. The plate column ties each list back to a line colour.

## Do's and Don'ts

### Do:
- **Do** change tokens only in `tools/render.py` (the `PAL` palettes, `WEIGHT`, and the geometry in `wide()` and `narrow()`), then run `uv run tools/render.py`; it rewrites every slice in `assets/` and `README.md` together.
- **Do** draw every line at 14 units with round caps, and put an ink station dot (radius 9; radius 10 on the public line) wherever the line has something to say.
- **Do** mark a meeting of two lines with an interchange: an ink disc of radius 17 with a 7.5 dot in the colour of the line being joined.
- **Do** name each line once with a plate in its own colour (36 high, fully rounded, 19-unit extra-bold lettering, 17 units of side padding), with any note beside it in muted at 19.
- **Do** keep both themes and both widths in step: every slice ships as wide and narrow, dark and light, cut from the same canvas.
- **Do** cut a slice wherever something must be a link, and give every picture alt text that carries the facts drawn in it.
- **Do** say what is true at the size it is true: the homelab line carries the note "areas of practice, not a live topology" and the control line "private, in development".

### Don't:
- **Don't** give a slice a background, a frame or a panel; the ground belongs to GitHub.
- **Don't** add a fifth line colour, tint a colour, or use a line colour for lettering on the ground.
- **Don't** add shadows, gradients, glows or animation to any slice.
- **Don't** use a dotted line for anything other than a still-learning run.
- **Don't** add a second filled button or a second way to reach him; one LinkedIn button, once.
- **Don't** put live text, a font-family or an external reference inside an SVG; GitHub will not load it.
- **Don't** reorder the picture sources so a narrow source comes first; forced-theme visitors on desktop would get the phone sheet.
- **Don't** bring back the rejected decoration (glows, a fake live terminal, number tiles, icons in cards, chips, a ticker) or slogan copy.
