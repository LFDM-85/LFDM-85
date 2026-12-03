---
name: "Luís Melo: GitHub profile sheet"
description: "One engineering drawing sheet in ink linework on GitHub's own ground, light and dark."
colors:
  ink: "#1f2328"
  muted: "#59636e"
  rule: "#8c959f"
  signal-red: "#c9341f"
  ink-dark: "#e6edf3"
  muted-dark: "#9198a1"
  rule-dark: "#656c76"
  signal-red-dark: "#ff7b6b"
typography:
  display:
    fontFamily: "Sofia Sans"
    fontSize: "96px"
    fontWeight: 800
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "Sofia Sans"
    fontSize: "40px"
    fontWeight: 800
    letterSpacing: "-0.012em"
  title:
    fontFamily: "Sofia Sans"
    fontSize: "27px"
    fontWeight: 800
  lead:
    fontFamily: "Sofia Sans"
    fontSize: "27px"
    fontWeight: 400
    lineHeight: 1.48
  body:
    fontFamily: "Sofia Sans"
    fontSize: "23px"
    fontWeight: 400
    lineHeight: 1.48
  body-small:
    fontFamily: "Sofia Sans"
    fontSize: "20px"
    fontWeight: 400
    lineHeight: 1.45
  label:
    fontFamily: "Sofia Sans"
    fontSize: "22px"
    fontWeight: 600
    lineHeight: 1.45
  caption:
    fontFamily: "Sofia Sans"
    fontSize: "18px"
    fontWeight: 400
  key:
    fontFamily: "Sofia Sans Condensed"
    fontSize: "15px"
    fontWeight: 600
    letterSpacing: "0.07em"
spacing:
  sheet: "1200px"
  module: "150px"
  gutter: "30px"
  content-edge: "70px"
  text-inset: "24px"
  cell-inset: "28px"
  section-foot: "64px"
components:
  title-block:
    textColor: "{colors.ink}"
    typography: "{typography.display}"
    width: "570px"
  field-cell:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
  link-cell:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    width: "300px"
    height: "92px"
  link-cell-contact:
    textColor: "{colors.signal-red}"
    typography: "{typography.label}"
    width: "300px"
    height: "92px"
  repo-cell:
    textColor: "{colors.ink}"
    typography: "{typography.title}"
    padding: "28px"
    height: "222px"
  stack-layer:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    width: "600px"
    height: "84px"
  stack-layer-person:
    textColor: "{colors.signal-red}"
    typography: "{typography.label}"
    width: "600px"
    height: "84px"
  schedule-row:
    textColor: "{colors.ink}"
    typography: "{typography.body-small}"
  drawing-box:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    padding: "18px"
    height: "84px"
  private-swatch:
    textColor: "{colors.ink}"
    size: "18px"
---

# Design System: Luís Melo: GitHub profile sheet

## Overview

**Creative North Star: "The Drawing Sheet"**

The whole profile is one engineering drawing sheet: a heavy border with numbered columns and lettered zones in its margin, a ruled title block, a layered section drawing with leader notes, schedules, a block diagram and numbered general notes. It is drawn in ink linework directly on GitHub's own page ground, so it carries no background of its own and holds in both the light and the dark theme. Nothing on the sheet is a surface; everything is a line, a letter or a mark.

The sheet is dense where a drawing is dense (schedules, the stack, the homelab diagram) and open between sections, where only the border and one zone tick continue. Hierarchy comes from three line weights and four type weights, never from tint, fill or depth. One red exists and it means one thing: a person decides here.

The system was built to remove two things the owner named: decoration (glows, a fake live terminal, number tiles, icons in cards, chips, a ticker) and slogan copy. It does not replace them with quieter decoration. A mark is on the sheet only when it encodes a fact: hatching means private, a dashed line means still learning, an arrow means direction of flow or a link that leaves the sheet.

**Key Characteristics:**
- Transparent ground: every slice sits on GitHub's page colour, with a light and a dark ink set chosen by the reader's theme.
- Three line weights only: border (3), drawn objects (1.75), leaders and rules (1), on a 1200-unit sheet.
- One family, Sofia Sans, in three weights plus a condensed cut for capital field keys; all lettering is outlined to paths.
- Every vertical sits on the 150-unit module (the sheet width divided by 8) or on a shared text origin 24 units inside it.
- One red, reserved for the point where a person decides: the approval layer of the stack and the way to contact him.
- Square corners, no fills behind content, no shadow, no gradient, no motion.

All measurements in this file are drawing units on a 1200-unit-wide sheet (SVG user units; the frontmatter writes them as px). GitHub scales the sheet to its content column, so on a desktop one unit shows at roughly 0.7 to 0.85 px. The generator, `tools/render.py`, is the source of truth for every value here.

## Colors

One ink, one grey for keys, one grey for hairlines and one red, each in a light-theme and a dark-theme value. The ground is not ours: it is whatever GitHub paints behind the README.

### Primary
- **Approval Red** (`signal-red`, and `signal-red-dark` on the dark theme): the 3-unit outline, label and leader dot of the "A person" layer; the LinkedIn cell's label and out-arrow; the underlined contact link at the foot of the sheet. Nowhere else.

### Neutral
- **Drafting Ink** (`ink` / `ink-dark`): all lettering at reading sizes, the sheet border, every drawn object, arrowheads, leader lines, hatching and the closing line of each schedule. Tuned to GitHub's own text colour in each theme, so the sheet reads as part of the page.
- **Key Grey** (`muted` / `muted-dark`): condensed capital field keys, zone letters and column numbers, list numerals, repository slugs, captions and drawing-box sublabels.
- **Hairline Grey** (`rule` / `rule-dark`): linework only: the hairlines between schedule rows, zone ticks, column ticks and the divider inside the host box. It is too light for lettering and is never used for it.

### Named Rules
**The One Red Rule.** Red marks only the place where a person decides or is reached: the "A person" layer of the stack, the LinkedIn cell and the closing contact link. It never marks emphasis, status, a heading or a hover. If a red element is not a person's decision or the way to that person, it is wrong.

**The Borrowed Ground Rule.** The sheet has no background colour. Slices are transparent and take GitHub's page ground in either theme, so every colour ships as a light and a dark pair and nothing may depend on a fill behind it.

## Typography

**Display Font:** Sofia Sans (variable, weights 400, 600 and 800 in use)
**Body Font:** Sofia Sans
**Label/Mono Font:** Sofia Sans Condensed 600, capitals, for field keys only

**Character:** A DIN-lineage sans, the lettering of a technical drawing: plain, even, slightly narrow. One family carries the whole sheet; contrast comes from weight (400, 600, 800) and from the condensed capitals of the keys.

### Hierarchy
- **Display** (800, 96 units, tracking -0.02em): the name in the title block. Once on the sheet.
- **Headline** (800, 40 units, tracking -0.012em): one per section, baseline 106 units below the top of its slice. The closing question is set at 36 in the same style.
- **Title** (800, 27 units): repository names in their cells.
- **Lead** (400, 27 units, 40-unit leading): the opening paragraph beside the title block.
- **Body** (400, 23 units, 34-unit leading): section introductions, measure capped at 800 units and re-broken so the last line is never a stub.
- **Body small** (400, 20 units, 29-unit leading; 26 in leader notes): schedule descriptions, leader notes, repository descriptions, lists inside drawing boxes.
- **Label** (600, 21 to 23 units; 28 in the stack layers): the value of a field: role, place, revision, project name, row term, link-cell label, lead phrase of a numbered note, drawing-box name. Regular-weight text on the same row is set at the same size.
- **Caption** (400, 17 to 18 units, Key Grey): drawing captions, legend lines, repository slugs, box sublabels.
- **Key** (Condensed 600, 15 units, 16 for zone letters and column numbers, tracking 0.07em, capitals, Key Grey): field keys and axis labels; ink when it titles a drawing box.

### Named Rules
**The Outlined Lettering Rule.** GitHub loads no web fonts inside README images, so every glyph is shaped with kerning and ligatures and written as an outline path. Never ship live SVG text, and never let a system face stand in for Sofia Sans.

**The Field Key Rule.** Condensed capitals are field keys: they name the value in a ruled cell (Role, Based in, Revised, a schedule column, a zone, a drawing-box title, an axis). They never sit above a section heading, and no heading has one.

## Layout

The sheet is 1200 units wide. The border sits 30 units in from each side; that outer gutter holds the zone letters (A to J, skipping I) and, at the head and foot of the sheet, the column numbers 1 to 8. Content runs from 70 to 1130. The module is 150 units, an eighth of the sheet: the title block ends at 600, the link cells are 300 wide, repository cells 600, the stack spans 150 to 750, and the title block's inner divider sits at 300. Schedules share three text origins: 70, 324 and 924.

The README is a stack of SVG slices with no space between them. Full-width slices are 1200 units and placed at 100% width; the four link cells are 300 units at 25%; the six repository cells are 600 units at 50%, two to a row. Every image is top-aligned and the markup has no whitespace between images, which is what keeps the border continuous. Each full-width section opens with a hairline zone tick and its letter in the gutter, sets its heading at a 106-unit baseline, and leaves 64 units below its last line. Schedule rows are 40 units from rule to first baseline and 24 to 26 from last baseline to the next rule. Numbered notes step 38 units.

Every slice is drawn twice: on the 1200-unit sheet, and on a 600-unit sheet for viewports of 600px and under, where tables become stacked entries, the stack carries its notes inside each layer, and the homelab drawing reads top to bottom. The `<picture>` sources list the wide slices first, with `(min-width: 601px)`, and the narrow ones after. That order is deliberate: for a visitor who forces a theme, GitHub's themed-picture script rewrites every `prefers-color-scheme` source to always-on or never, which drops the width condition, so those visitors get the wide sheet on a phone. That remaining case is an open limit of the platform.

### Named Rules
**The Module Rule.** Every vertical line sits on a multiple of 150 units (the 1200-unit sheet divided by 8). Text never sits on a line: it starts 24 units inside one, at 324 and 924, or at the 70-unit content edge.

**The Continuous Border Rule.** Slices stack with no gap, so the 3-unit border runs unbroken down both sides from the title block to the closing line. Any new slice draws its own length of border and its own zone tick, or the sheet breaks.

## Elevation & Depth

The system is flat. There are no shadows, no tonal layers and no overlapping surfaces; the only thing ever drawn over another is the red outline of the person layer, drawn last so it sits on the shared edge of the layer below.

### Named Rules
**The Ink Only Rule.** There is no depth on the sheet: no shadow, no tint, no overlap, no blur. Importance is a heavier line or a heavier letter, and nothing else.

## Shapes

Everything is a straight line or a square-cornered rectangle with no fill and no radius. Cells are made by ruling, not by boxing: neighbours share one edge, and the outer edge is the sheet border. Line ends are square. Arrowheads are small filled triangles (8 to 9 units long, 0.84 as wide); leader lines start with a 3.2-unit filled dot on the object and run as a hairline to the note. Dashes are short and even (6 on, 5 off for an outline; 4 on, 3 off for an underline). The private swatch is an 18-unit square crossed by 45-degree hairlines every 6 units.

### Named Rules
**The Three Weights Rule.** A line is a border (3), a drawn object (1.75) or a leader or rule (1). Table and schedule rows are separated by hairlines in the rule grey and closed, top and bottom, by an object-weight line in ink.

**The Marks Mean Something Rule.** Hatching means a private repository. A dashed line means still learning. A diagonal arrow with a corner means the link leaves the sheet; a down arrow means it jumps down the sheet. No mark is used for anything else, and no other marks exist.

## Components

### Title block
The ruled block at the head of the sheet, from the border to the 600 line. The name in Display, then ruled fields below it: each field is a Key over a Label value (Role; Based in and Revised side by side, divided at 300). Object-weight ink rules between fields. The lead paragraph sits to its right, 44 units inside the 600 line.

### Link cells
A ruled row of four cells, 300 by 92, that closes the title block. Each holds a Key (the zone it jumps to, or "Contact") and a Label. Cells that jump down the sheet carry a hairline down arrow at the right; the contact cell is red and carries the out-arrow after its label. The whole cell is the link. There are no hover or focus states: GitHub strips CSS and the cells are images.

### Stack layers
The section drawing: five layers, 600 by 84, sharing edges, with the label 26 units in at 28 units semibold. Each layer has a leader dot on its right edge, a hairline leader and a two-line note in Body small. The top layer is the person: red label, 3-unit red outline. Private projects carry the hatched swatch at the right of their layer. Two hairline arrows to the left, lettered vertically in Key, give the direction of work and of evidence.

### Schedules
The tables (projects, background, toolbox). An object-weight ink line opens the schedule; column Keys sit under it where columns need naming, followed by a hairline; rows are separated by hairlines in Hairline Grey; an object-weight ink line closes it. First column is a Label at 70, second column starts at 324, third at 924. Lists inside a row are comma-separated words, wrapping within the column.

### Repository cells
A two-column ruled grid of 600 by 222 cells, each a link to its repository. Name in Title 54 units down, slug in Caption below it, description in Body small from 124, all 28 units inside the cell edge. The out-arrow sits in the top right corner.

### Drawing boxes
The homelab diagram's vocabulary. A box is an object-weight rectangle with a Label name and a Caption sublabel, 18 units in. A containing box titles itself with an ink Key in its top left. A dashed outline (1.5, 6 on 5 off) means not yet in place. Connections are object-weight lines with arrowheads; a secondary feed is a hairline.

### Numbered notes
The general-notes block: a Key Grey semibold numeral at the content edge, text 36 units in, an optional semibold lead phrase, 38-unit steps.

### Marks
The hatched swatch (private), the dashed line (still learning), the out-arrow (leaves the sheet), the down arrow (jumps down the sheet), the leader dot. Each is explained once on the sheet in a Caption where it first appears.

## Do's and Don'ts

### Do:
- **Do** draw on a 1200-unit sheet with the border 30 units in and content between 70 and 1130; place every vertical on a multiple of 150.
- **Do** start text columns at 70, 324 and 924 so every schedule on the sheet shares the same origins.
- **Do** ship every slice twice, in the light and the dark ink set, with no background, and select them with a picture element and prefers-color-scheme.
- **Do** keep to three line weights (3, 1.75, 1) and close every schedule with an object-weight ink line.
- **Do** outline all lettering from the Sofia Sans files in tools/fonts and put the full wording of every slice in its alt text, since the drawing itself is not readable text.
- **Do** give each new full-width section its next zone letter (the sequence skips I) and 64 units of space below its last line.
- **Do** make a link by making the whole ruled cell or slice the link, and mark where it goes with a down arrow (on this sheet) or the diagonal out-arrow (off it).

### Don't:
- **Don't** add glows, gradients, shadows, a fake "live" terminal, number tiles, a ticker or any motion; the owner removed these by name.
- **Don't** set tools, tags or skills as chips or badges; they are comma-separated words on a schedule row.
- **Don't** put icons in cells or beside headings. The only marks are the arrows, the leader dot, the hatched swatch and the dashed line, each with its one meaning.
- **Don't** fill a shape to make a panel or a card. Fill belongs to lettering, arrowheads and leader dots only.
- **Don't** use red for emphasis, state or decoration, and don't introduce a second accent.
- **Don't** round a corner or separate cells with gaps; neighbouring cells share one ruled edge.
- **Don't** give the sheet its own background or rely on one; it must read on both of GitHub's grounds.
