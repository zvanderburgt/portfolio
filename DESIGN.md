---
name: Zachary VanderBurgt Portfolio
description: A paired field guide to software built for the conditions that break the happy path.
colors:
  blue: "#1749b8"
  paper: "#fff"
  chalk: "#f5f7f9"
  ink: "#202832"
  muted: "#506175"
  rule: "#dce2e8"
typography:
  display:
    fontFamily: "Bricolage Grotesque, sans-serif"
    fontSize: "clamp(2.6rem, 4.9vw, 4.3rem)"
    fontWeight: 600
    lineHeight: 1.02
    letterSpacing: "-.04em"
  reference-heading:
    fontFamily: "Bricolage Grotesque, sans-serif"
    fontSize: "clamp(2rem, 3.2vw, 3rem)"
    fontWeight: 600
    lineHeight: 1.02
    letterSpacing: "-.04em"
  identity:
    fontFamily: "Bricolage Grotesque, sans-serif"
    fontSize: "clamp(1.75rem, 2.65vw, 2.5rem)"
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: "-.03em"
  title:
    fontFamily: "Bricolage Grotesque, sans-serif"
    fontSize: "clamp(1.42rem, 2vw, 1.75rem)"
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: "-.03em"
  body:
    fontFamily: "Source Sans 3, sans-serif"
    fontSize: "clamp(1.0625rem, 1rem + .2vw, 1.1875rem)"
    fontWeight: 400
    lineHeight: 1.46
  label:
    fontFamily: "Source Sans 3, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 600
    lineHeight: 1.46
  credit:
    fontFamily: "Source Sans 3, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.35
  caption:
    fontFamily: "Source Sans 3, sans-serif"
    fontSize: ".95rem"
    fontWeight: 400
    lineHeight: 1.35
rounded:
  primary: ".3rem"
spacing:
  gutter: "clamp(1rem, 5vw, 5rem)"
  gap: "clamp(2rem, 5vw, 5rem)"
  space: "clamp(2rem, 3vw, 3rem)"
components:
  primary-link:
    backgroundColor: "{colors.blue}"
    textColor: "{colors.paper}"
    typography: "{typography.label}"
    rounded: "{rounded.primary}"
    padding: ".68rem 1.12rem"
  primary-link-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
  nav-link:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
  inline-link:
    textColor: "{colors.blue}"
  disclosure:
    textColor: "{colors.blue}"
    typography: "{typography.label}"
  figure-caption:
    textColor: "{colors.muted}"
    typography: "{typography.caption}"
  reference-list:
    padding: ".75rem 0"
---

# Design System: Zachary VanderBurgt Portfolio

## Overview

**Creative North Star: "Paired field guide"**

Read the work like a field guide: put related examples on an unequal spread and let a real product capture show what words alone cannot. Cool paper, graphite type and thin rules give the page the character of a reference manual. Section titles carry the visual weight; identity and navigation stay compact.

The surface is quiet on purpose. One white and one cool chalk paper tone, a single saturated field blue and hairline rules do all the separating, and every image is a capture of shipped work with a numbered caption. Density stays low: one story column, one artifact, a short credit line, and an optional disclosure for anyone who wants the implementation detail.

**Key Characteristics:**
- Unequal editorial spreads with a readable single-column order.
- Field-blue links, graphite text and flat paper bands.
- Numbered product figures, explicit project credit and native disclosures.

## Colors

A cool, low-chroma paper palette with one saturated field blue carrying every signal.

### Primary
- **Field blue** (`blue`): links, the filled primary action, figure numbers, keyboard focus, hovered figure frames and the selection background.

### Neutral
- **Paper** (`paper`) is the white page and figure ground; **cool chalk** (`chalk`) alternates with it in full-width bands.
- **Graphite** (`ink`) leads headings and prose, grounds secondary navigation and replaces blue on primary-action hover. **Muted slate** (`muted`) supports credits, stack, captions and dates.
- **Rule grey** (`rule`) draws thin separators and figure frames; don't use it as a text color.

**The Two-Paper Rule.** Bands alternate paper and cool chalk, and every band starts with a `1px` rule. No third surface tint, no gradient, no card fill.

## Typography

Self-hosted Bricolage Grotesque gives headings their compact, balanced shape; Source Sans 3 handles prose and utility text. Both fall back to sans-serif. The chapter headline is intentionally larger than the masthead name; reference bands use a smaller headline. Titles, labels, links and emphasized text use weight 600; prose and credits use 400. Prose tops out at `68ch`. Dates use tabular numerals. At `48rem` and below, chapter headlines use `clamp(2rem, 8.9vw, 3.25rem)`; reference headings keep their own scale.

## Layout

A centered wrapper is capped at `73rem` with fluid side gutters. Full-width, top-ruled bands set the vertical rhythm; articles share an open column and use a rule between entries. The offline spread pairs a flexible story with a `19–22rem` figure column; the records spread uses `1.4fr 1fr`, and reference bands use `1fr 1.9fr`.

At `62rem` the gutters and columns tighten. At `48rem` the spreads collapse to document order, so the offline figure follows both stories; navigation and captions wrap rather than truncate. At `36rem` the records figure uses a dedicated mobile capture with a top-aligned crop and retains its full desktop link. At `24rem` the primary link drops its decorative arrow. Print uses white bands and compact columns, hides navigation and closed disclosures, and prints HTTPS destinations alongside content links.

## Elevation & Depth

**The Flat Paper Rule.** Separate content with paper tones, space and `1px` rules, not shadows. Figures are framed evidence, not floating cards.

## Shapes

Band boundaries, article dividers and figure frames are square. The filled primary link is the exception: a slight `.3rem` corner softens the control without making it a pill.

## Components

- **Masthead navigation.** A wrapping row of in-page links. The primary action is paper on blue, becoming paper on graphite on hover. Secondary links start graphite with muted underlines and turn blue on hover.
- **Inline links and disclosures.** Field-blue text with a `1px` underline offset by `.2em`; hover turns it graphite and thickens the underline to `2px`. Keyboard focus uses a `3px` blue outline offset by `4px`. Native `details` and `summary` keep the marker and reveal optional implementation notes in place.
- **Evidence figure.** Give real captures descriptive alt text, a fine frame and a numbered caption. The caption's full-image link extends over the figure for pointer users; hovering turns the frame blue. Narrow crops don't replace the full-image link.
- **Reference list.** Top-and-bottom rules frame left-aligned labels and right-aligned, muted dates. Keep it a definition list rather than a grid of cards.

## Do's and Don'ts

- **Do** let real, captioned artifacts and ruled spreads carry the story.
- **Do** distinguish public projects from employer work with explicit credits.
- **Do** keep links underlined and keyboard focus visible, with the filled primary action as the underline exception.
- **Don't** turn the masthead into a billboard or the paired spreads into a card grid.
- **Don't** use mock imagery to stand in for work without an approved capture.
