---
name: Zachary VanderBurgt Portfolio
description: A retro computer launch poster with a working channel selector and exhibits of shipped software.
colors:
  ink: "#181715"
  paper: "#f5f1e8"
  ember: "#ff703c"
  mist: "#c1bdb5"
  ash: "#58554e"
  edge: "#413e39"
  keyline: "#c8c3b9"
  plate: "#e2ddd2"
  well: "#10100e"
  key: "#292825"
  lamp-rim: "#7c796e"
  selection: "#ffac89"
typography:
  display:
    fontFamily: "Manrope, sans-serif"
    fontSize: "min(7.28vw,6rem)"
    fontWeight: 800
    lineHeight: 1.085
    letterSpacing: "-.04em"
  role:
    fontFamily: "Manrope, sans-serif"
    fontSize: "clamp(1.25rem,2vw,1.875rem)"
    fontWeight: 800
    lineHeight: 1.2
    letterSpacing: "-.035em"
  headline:
    fontFamily: "Manrope, sans-serif"
    fontSize: "clamp(2.375rem,4.8vw,4.5rem)"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-.04em"
  title:
    fontFamily: "Manrope, sans-serif"
    fontSize: "clamp(2rem,3.4vw,3.125rem)"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-.04em"
  system:
    fontFamily: "Manrope, sans-serif"
    fontSize: "clamp(1.4rem,2.2vw,2rem)"
    fontWeight: 800
    lineHeight: 1.2
    letterSpacing: "-.04em"
  contact:
    fontFamily: "Manrope, sans-serif"
    fontSize: "clamp(3rem,7vw,6rem)"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-.04em"
  body:
    fontFamily: "Manrope, sans-serif"
    fontSize: "clamp(1rem,1.22vw,1.125rem)"
    fontWeight: 500
    lineHeight: 1.6
  credit:
    fontFamily: "Manrope, sans-serif"
    fontSize: ".9375rem"
    fontWeight: 500
    lineHeight: 1.5
  label:
    fontFamily: "Manrope, sans-serif"
    fontSize: "1rem"
    fontWeight: 800
    lineHeight: 1.6
  channel:
    fontFamily: "Manrope, sans-serif"
    fontSize: ".875rem"
    fontWeight: 800
    lineHeight: 1.6
rounded:
  key: "6px"
  control: "8px"
  rail: "10px"
  plate: "16px"
  phone: "24px"
spacing:
  gutter: "clamp(20px,6vw,7rem)"
  section: "clamp(3rem,6vw,6rem)"
  rail: "4px"
  icon: "8px"
  compact: "12px"
  copy: "16px"
  group: "24px"
  block: "32px"
  career: "48px"
components:
  masthead:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    typography: "{typography.label}"
  primary-link:
    backgroundColor: "{colors.ember}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.control}"
    padding: "16px 24px"
  primary-link-hover:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
  channel-rail:
    backgroundColor: "{colors.well}"
    textColor: "{colors.mist}"
    typography: "{typography.channel}"
    rounded: "{rounded.rail}"
    padding: "{spacing.rail}"
  channel-key:
    backgroundColor: "{colors.key}"
    textColor: "{colors.mist}"
    typography: "{typography.channel}"
    rounded: "{rounded.key}"
    padding: "0 16px"
  channel-key-checked:
    backgroundColor: "{colors.edge}"
    textColor: "{colors.paper}"
  project-link:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
  disclosure:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
  disclosure-dark:
    textColor: "{colors.paper}"
    typography: "{typography.label}"
  exhibit:
    backgroundColor: "{colors.plate}"
    rounded: "{rounded.plate}"
  contact-link:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
---

# Design System: Zachary VanderBurgt Portfolio

## Overview

**Creative North Star: "The ZV computer launch poster"**

Set Zachary VanderBurgt’s name as large as the machine beside it. The orange period picks up the light from the wireframe planet on the CRT. The slanted ZV mark, vents and row of channel keys make the computer feel like a product with its own manufacturer.

Give the illustration and the evidence different jobs. The computer invites visitors to tune in. The warm, light exhibits show the actual software at a readable size. Back on charcoal, the type alone carries the engineering stories.

**Key Characteristics:**
- Two lines of tightly set Manrope opposite a sculpted desktop computer and keyboard.
- A persimmon signal that runs from the screen and switches to the contact panel.
- Real product captures on patterned plates, with plain language about who built what.

## Colors

### Primary

Persimmon phosphor (`ember`) lights the ZV mark, name punctuation, contact arrow, selected lamp and work action. It fills the closing panel, where the lettering switches to charcoal. Text selection uses a lighter peach (`selection`) with dark ink.

### Neutral

- On charcoal stock (`ink`), use warm shell (`paper`) for headings and controls, `mist` for descriptions and dates, and `edge` for seams.
- Reverse the pair for the work section. Use `ash` for credits, `keyline` for dividers and `plate` behind the patterned exhibits.
- Recess the selector in `well`. Idle keys use `key` with an ink lamp and `lamp-rim` border. Selection lightens the key to `edge` and the label to `paper`.

**The Pilot Light Rule.** On the switch bank, light only the selected lamp. Hover brightens the label without changing the selection.

## Typography

Use the self-hosted variable Manrope throughout, with a sans-serif fallback. Weight 800 gives the name, headings and controls their solid silhouettes. Weight 500 keeps explanations and credits open. Dates use tabular figures.

- Break after Zachary. A slight left overhang (`-.045em`) aligns the first letter with the job title. Keep the name’s line height slightly looser than the section headings so the two lines clear each other.
- Use the role size for the job title and the body size for the introduction. Limit the introduction to `min(44ch,92%)` on wide screens and the contact paragraph to `56ch`.
- Step down from section headline to project title to system title. Keep role credits close to their titles. The contact invitation returns to display scale.

## Layout

Center the header, section contents and footer in the same `82rem` maximum width. Subtract two fluid gutters before applying that cap. Section padding grows with viewport width. Use `16px` between project copy blocks and `32px` between systems.

- **Wide:** Split identity and computer `53% / 47%`. Let the machine extend to `113%` of its column. Project and career rows use `36% / 56%` with an `8%` gap. The career introduction sticks `48px` from the top only at widths of at least `64rem` and heights of at least `41rem`.
- **At or below 64rem:** Tighten those rows to `41% / 54%` with a `5%` gap. Reduce key padding and allow the introduction to use `96%` of its column.
- **At or below 48rem:** Stack the identity before the computer and each project description before its figure. The name scales to `min(13.8vw,5.5rem)` and the machine to `min(109%,29rem)`. Use `24px` between copy and figure and `32px` between the career introduction and systems.
- **At or below 36rem:** Make exhibit plates square and show both captures at `66%` width. Top-align the mobile LAXDB capture at `8%` while preserving the full desktop destination.
- **At or below 24rem:** Shrink the mark to `38px`, vents to `40px` wide and section headlines beside them to `2rem`. Tighten key and navigation gaps without removing labels.
- **Print:** Use a single black-on-white column. Omit the computer, figures, navigation, action row and disclosure summaries. Print HTTPS destinations after their links.

## Elevation & Depth

The machine artwork supplies its own depth. On the light exhibits, lift the linked screenshot off its plate with a broad cast shadow and a short contact shadow (`0 20px 48px #18171526, 0 2px 6px #18171512`). The switch bank looks recessed through changes in tone alone.

**The Object Rule.** Give the shadow to the captured product. Leave the surrounding plate, project copy and section boundaries flat.

## Shapes

Separate sections and rows with straight `1px` seams. Echo the machine’s vents beside section titles, inverting them on charcoal. Fit `6px` keys into a `10px` housing with a `4px` inset and gap. Only the small indicator lamps are circular. The work action and desktop capture share an `8px` corner; exhibit plates use `16px`.

## Components

### Masthead and actions

Set a `64px` ZV mark opposite Work, Experience and Get in touch in a header at least `92px` high. At `48rem` and below these dimensions become `48px` and `72px`. Keep targets at least `44px` high. Explore the work is the filled link with a down arrow; GitHub stays unboxed. On small screens reduce primary padding to `12px 16px`.

Project and contact links carry a `1px` underline offset by `.28em`. On fine-pointer hover, non-primary text links and summaries gain a `2px` underline, while the filled action turns warm shell. Use a `3px` focus outline with `5px` offset, persimmon on dark and charcoal on light or orange. Keep the skip link visible on focus.

### Computer and channel selector

Keep the native radio group before the linked screen in keyboard order and below the machine visually. Home keeps the wireframe planet and opens selected work; LAXDB, Breadcrumb, Ghost Hand and Monitor Match open their own project. Changing the channel swaps the lit image and link together. Leave the cabinet still. Without selector support, show Home and hide the switches. Present the two desktop tools as compact source-linked rows below the featured projects. Give the portrait a quieter spot beside contact, not a second focal point in the hero.

Give the focused key a `2px` persimmon outline offset by `1px`; restore native radios in forced colors. Keep screen focus flush with the glass. Reveal the image from `scaleY(.88)` and `.3` opacity over `220ms`. Skip this reveal for keyboard selection. Fine-pointer hover moves outgoing arrows up and right `2px`, the down arrow down `3px`, and scales screens or captures to `1.025` over `180ms`. Both timings use `cubic-bezier(.23,1,.32,1)`. Omit these effects under reduced motion.

### Product exhibits

Use a `1.38` aspect ratio on wide screens. Center the LAXDB capture at `86%` width over field markings. Set Breadcrumb at `45%` over the list pattern, rotated `-5deg` and shifted down `7%`, with a `6px` ink rim and `24px` corners. At `48rem` and below use `48%` width, a `4px` rim and `16px` corners; the square layout overrides width and shifts the phone down `10%`. Give each zoom link a descriptive name and the full capture as its destination.

### Engineering notes

Use native details and summary for optional explanations on both surfaces. A small right-facing chevron points down when open. Keep the ownership line and the main engineering decision visible when closed.

## Do's and Don'ts

### Do:
- Do keep the direct work link available without operating the computer.
- Do distinguish personal projects, solo work and team contributions in visible credits.
- Do preserve keyboard access, visible focus and the original full-size capture behind a crop.

### Don't:
- Don't present illustrated channel artwork as a screenshot of shipped software.
- Don't turn the channel keys into badges or the project rows into equal tiles.
- Don't invent employer imagery, fill missing statistics with zero or claim team work as solo work.

Keep the channel selector and navigation wrappable for enlarged text. Verify at 200% text size and a 320px viewport; every switch must remain in reach.
