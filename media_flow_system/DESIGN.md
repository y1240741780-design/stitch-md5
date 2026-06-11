---
name: Media Flow System
colors:
  surface: '#f7f9fb'
  surface-dim: '#d8dadc'
  surface-bright: '#f7f9fb'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f4f6'
  surface-container: '#eceef0'
  surface-container-high: '#e6e8ea'
  surface-container-highest: '#e0e3e5'
  on-surface: '#191c1e'
  on-surface-variant: '#434655'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
  outline: '#737686'
  outline-variant: '#c3c6d7'
  surface-tint: '#0053db'
  primary: '#004ac6'
  on-primary: '#ffffff'
  primary-container: '#2563eb'
  on-primary-container: '#eeefff'
  inverse-primary: '#b4c5ff'
  secondary: '#505f76'
  on-secondary: '#ffffff'
  secondary-container: '#d0e1fb'
  on-secondary-container: '#54647a'
  tertiary: '#005a82'
  on-tertiary: '#ffffff'
  tertiary-container: '#0074a6'
  on-tertiary-container: '#e4f2ff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dbe1ff'
  primary-fixed-dim: '#b4c5ff'
  on-primary-fixed: '#00174b'
  on-primary-fixed-variant: '#003ea8'
  secondary-fixed: '#d3e4fe'
  secondary-fixed-dim: '#b7c8e1'
  on-secondary-fixed: '#0b1c30'
  on-secondary-fixed-variant: '#38485d'
  tertiary-fixed: '#c9e6ff'
  tertiary-fixed-dim: '#89ceff'
  on-tertiary-fixed: '#001e2f'
  on-tertiary-fixed-variant: '#004c6e'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '700'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '600'
    lineHeight: '1.2'
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.2'
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.3'
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.5'
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: '1.5'
  label-md:
    fontFamily: JetBrains Mono
    fontSize: 14px
    fontWeight: '500'
    lineHeight: '1'
  label-sm:
    fontFamily: JetBrains Mono
    fontSize: 12px
    fontWeight: '500'
    lineHeight: '1'
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  unit: 4px
  container-max: 1440px
  gutter: 24px
  margin-desktop: 40px
  margin-tablet: 24px
  margin-mobile: 16px
---

## Brand & Style
The design system is engineered for high-utility media processing environments. It prioritizes clarity, speed, and reliability—evoking the feeling of a powerful, industrial-grade engine housed in a refined, modern shell. 

The aesthetic follows **Corporate / Modern** principles with a lean towards **Minimalism**. It uses a "Utility-First" approach where every visual element serves a functional purpose. The UI should feel invisible until needed, allowing the user's media content to remain the focal point. Surfaces are clean, whitespace is generous but structured, and interactions are crisp to reinforce a sense of technical precision.

## Colors
The palette is rooted in professional stability. 
- **Primary Blue (#2563eb):** Used for primary actions, active states, and progress indicators. It signals trust and "system-go" status.
- **Slate Grays:** A nuanced range of Slate (from #0f172a to #f8fafc) is used for text hierarchy, secondary buttons, and border definitions.
- **Backgrounds:** The primary workspace uses a pure white (#ffffff) or ultra-light gray (#f8fafc) to maximize contrast for media thumbnails.
- **Semantic Colors:** Success (Emerald), Warning (Amber), and Error (Rose) are used sparingly for status chips and validation.

## Typography
The system utilizes **Inter** for all UI and body copy due to its exceptional legibility and neutral tone. To emphasize the technical nature of media processing (file sizes, dimensions, timestamps), **JetBrains Mono** is used for labels and data-heavy metadata.

Headlines should be bold and tight to create a strong visual anchor. Body text maintains a comfortable line height (1.5x) for documentation and tooltips. Use "tabular-nums" for any progress percentages or file counts to prevent horizontal jitter during updates.

## Layout & Spacing
The layout follows a **Fixed-Fluid Hybrid** model. The sidebar navigation is fixed (240px or 280px), while the main workspace expands to a maximum width of 1440px to ensure line lengths remain readable on ultra-wide monitors.

A 4px baseline grid governs all internal component spacing (e.g., 8px padding in buttons, 16px between list items). 
- **Desktop:** 12-column grid with 24px gutters.
- **Tablet:** 8-column grid with 20px gutters.
- **Mobile:** 4-column grid with 16px gutters.
Large media processing zones (Drag & Drop) should utilize a "Full-Bleed" width within their respective containers to maximize the drop target area.

## Elevation & Depth
Depth is conveyed through **Tonal Layers** and **Low-Contrast Outlines** rather than heavy shadows. This maintains a flat, professional "SaaS" aesthetic.

- **Level 0 (Base):** Background color (#f8fafc).
- **Level 1 (Cards/Sidebar):** White (#ffffff) with a 1px border (#e2e8f0). No shadow.
- **Level 2 (Active/Hover Cards):** White with a subtle, tight shadow (0 4px 6px -1px rgb(0 0 0 / 0.1)) to indicate interactivity.
- **Level 3 (Modals/Dropdowns):** White with a soft, diffused shadow to separate the element from the processing canvas.
Floating elements use a soft backdrop blur (8px) when appearing over media previews to maintain context.

## Shapes
The shape language is **Soft (0.25rem)**. This provides a balance between the precision of sharp corners and the approachability of rounded ones.

- Small components (Checkboxes, Tags, Inputs) use 4px (0.25rem).
- Medium components (Buttons, Progress Bars) use 8px (0.5rem).
- Large containers (Cards, Drag-and-Drop zones) use 12px (0.75rem).
Progress bars should have fully rounded ends (pill-shaped) to represent "flow" and completion.

## Components
- **Drag-and-Drop Zone:** Large, dashed-border containers (#cbd5e1 border color) that transition to a solid Primary Blue border and light blue background tint (#eff6ff) when a file is hovered over.
- **Buttons:** Primary buttons are solid Blue with white text. Secondary buttons use a ghost style (Slate border, transparent background).
- **Progress Bars:** Two-tier system: a background track (Slate-200) and a high-contrast Primary Blue fill. Include a label-sm (Mono font) for percentage text.
- **Toggle Switches:** Small, pill-shaped switches. "Off" is Slate-300; "On" is Primary Blue.
- **File List Cards:** Horizontal layouts for desktop, including a thumbnail preview (1:1 ratio), filename (Body-md Bold), and a status chip.
- **Status Chips:** Small, uppercase labels using the Mono font, indicating "Processing", "Optimized", or "Error" with subtle background tints.
- **Input Fields:** Clean 1px borders. Focus state uses a 2px Primary Blue ring with a subtle offset to ensure accessibility.