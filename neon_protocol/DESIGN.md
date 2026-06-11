---
name: Neon Protocol
colors:
  surface: '#131313'
  surface-dim: '#131313'
  surface-bright: '#3a3939'
  surface-container-lowest: '#0e0e0e'
  surface-container-low: '#1c1b1b'
  surface-container: '#201f1f'
  surface-container-high: '#2a2a2a'
  surface-container-highest: '#353534'
  on-surface: '#e5e2e1'
  on-surface-variant: '#b9cacb'
  inverse-surface: '#e5e2e1'
  inverse-on-surface: '#313030'
  outline: '#849495'
  outline-variant: '#3a494b'
  surface-tint: '#00dbe7'
  primary: '#e1fdff'
  on-primary: '#00363a'
  primary-container: '#00f2ff'
  on-primary-container: '#006a71'
  inverse-primary: '#00696f'
  secondary: '#ffabf3'
  on-secondary: '#5b005b'
  secondary-container: '#fe00fe'
  on-secondary-container: '#500050'
  tertiary: '#e4ffd6'
  on-tertiary: '#053900'
  tertiary-container: '#34fc0d'
  on-tertiary-container: '#106f00'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#74f5ff'
  primary-fixed-dim: '#00dbe7'
  on-primary-fixed: '#002022'
  on-primary-fixed-variant: '#004f54'
  secondary-fixed: '#ffd7f5'
  secondary-fixed-dim: '#ffabf3'
  on-secondary-fixed: '#380038'
  on-secondary-fixed-variant: '#810081'
  tertiary-fixed: '#79ff5b'
  tertiary-fixed-dim: '#2ae500'
  on-tertiary-fixed: '#022100'
  on-tertiary-fixed-variant: '#095300'
  background: '#131313'
  on-background: '#e5e2e1'
  surface-variant: '#353534'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '900'
    lineHeight: '1.1'
    letterSpacing: -0.04em
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '700'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '700'
    lineHeight: '1.2'
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.5'
    letterSpacing: 0.01em
  label-sm:
    fontFamily: JetBrains Mono
    fontSize: 12px
    fontWeight: '500'
    lineHeight: '1'
    letterSpacing: 0.1em
  code-md:
    fontFamily: JetBrains Mono
    fontSize: 14px
    fontWeight: '400'
    lineHeight: '1.4'
spacing:
  unit: 4px
  gutter: 16px
  margin-edge: 24px
  grid-size: 32px
---

## Brand & Style

This design system is built for a high-performance media environment, channeling a "Cyberpunk Noir" aesthetic. It targets power users who require high-density information layouts paired with high-impact visual feedback.

The style is a fusion of **Brutalism** and **Glassmorphism**, set against a **High-Contrast Dark** backdrop. The interface should feel like a specialized terminal: precise, technical, and slightly rebellious. Key characteristics include:
- **Luminance as Depth:** Use neon glows and "light-leak" borders to define interactive areas rather than traditional shadows.
- **Data-Heavy Density:** Information is prioritized with tight spacing and technical accents like scan-lines or microscopic grid patterns.
- **Glitch & Motion:** Subtle CSS transitions should mimic digital interference or rapid terminal rendering.

## Colors

The palette is anchored in absolute blacks to ensure neon accents achieve maximum optical vibration.
- **Primary (Electric Blue):** Used for primary actions, active states, and critical navigation paths.
- **Secondary (Hot Pink):** Reserved for alerts, highlights, and "Glitch" state accents.
- **Tertiary (Acid Green):** Used for "System Ready" states, progress bars, and data visualization.
- **Backgrounds:** Use `#050505` for the base canvas. Use `#0a0a0a` for elevated panels with a 60% opacity backdrop-blur to create a "dirty glass" effect.

## Typography

Typography functions as a structural element. **Inter** provides the utilitarian, high-legibility foundation for headlines and body copy, while **JetBrains Mono** is utilized for labels and metadata to reinforce the tech-heavy narrative.

Headlines should be set with tight tracking. For specific "Display" moments, apply a text-shadow using the primary color at low spread (2px) to simulate a CRT glow. Always use uppercase for `label-sm` to maintain the "system readout" feel.

## Layout & Spacing

The layout is governed by a **Fluid Grid** that utilizes a 4px baseline unit. 
- **The Cyber-Grid:** A persistent, low-opacity (2-4%) background grid of 32px squares must be visible on the base layer.
- **Density:** Spacing between related items should be minimal (4px-8px). Margins between functional blocks should be larger (24px-32px) to prevent visual noise.
- **Breakpoints:**
  - **Mobile (<768px):** Single column, margins reduced to 16px.
  - **Desktop (1024px+):** 12-column grid, fluid containers, fixed sidebars for technical controls.

## Elevation & Depth

In this design system, depth is not achieved through light and shadow, but through **transparency and borders**.
- **Tiers:** Elements don't "float"; they occupy "frequency layers."
- **Level 0 (Background):** Pure `#050505` with the cyber-grid overlay.
- **Level 1 (Panels):** `#0a0a0a` at 80% opacity with a `1px` solid border (`#ffffff` at 10% opacity).
- **Level 2 (Active/Hover):** Add a `1px` inner-border using the Primary or Secondary neon color. Apply a `box-shadow: 0 0 8px [color]` to create a glowing edge effect.
- **Backdrop Blur:** Any elevated panel must use a `backdrop-filter: blur(12px)` to maintain legibility over the complex background grid.

## Shapes

The shape language is strictly **Sharp (0px roundedness)**. 
- All buttons, input fields, and containers must have 90-degree corners.
- To add visual interest, use "Angled Cuts" (clip-path) on large container corners (e.g., top-right or bottom-left) at a 45-degree angle to mimic hardware plating.
- Dividers should be 1px thin lines, occasionally broken by small 4px squares at the ends or mid-points.

## Components

- **Buttons:** Solid black background with a 1px Primary color border. On hover, the background fills with the Primary color, and text flips to black. Add a 2px "ghost" offset border for a glitch effect on active click.
- **Input Fields:** Dark gray background (`#111`). When focused, the bottom border glows Electric Blue. Place a small JetBrains Mono label in the top-left corner.
- **Chips/Tags:** Minimalist containers with a Primary color left-border (3px) and translucent background.
- **Cards/Modules:** Use the Level 1 Elevation settings. Include a "Header" section with a 1px divider and a technical serial number (e.g., `MOD-001`) in the top-right corner.
- **Progress Bars:** Use a segmented "step" style rather than a continuous bar. Active segments use Acid Green; inactive segments use low-opacity gray.
- **Scrollbars:** Ultra-thin (4px) Primary color tracks with no thumb-rounding.