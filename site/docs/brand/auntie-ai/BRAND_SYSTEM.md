# Brand System: Auntie AI

Generated: 2026-05-20T04:28:16

## Brand Spine

- Category: brand-kit tool
- Audience: builders, designers, and Codex users
- Promise: Auntie AI turns each website into its own complete brand system and asset kit without making every project look the same.
- Core metaphor: orbiting nodes shaped by var, rem, rgba, color, background
- Visual tension: editorial authority plus operational clarity
- Vibe: premium conversion showroom, symbolic generated assets

## Site Context Signals

- Inferred intent: commerce, editorial/docs, portfolio/studio
- Audience signals: reader/learner, client/commissioner
- Media needs: none detected
- Top terms: var, rem, rgba, color, background, clamp, display, brand, font-size, auntie, max-width, padding, article, command, gap, min-height, solid, transform
- Asset inventory: {'image': 2, 'video': 0, 'model_3d': 0, 'audio': 0}

### Extracted Headings

- Auntie AI
- One request becomes a full design office.
- Strategy Director
- Brand Eye
- Asset Director
- UI Systems
- UX Editor
- QA And Taste
- A brand kit, a target asset tree, and implementation receipts.
- Snap your fingers. Auntie reads the brand.

## Design DNA

- Archetype: premium conversion showroom
- Layout grammar: poster-like stacked sections
- Media language: symbolic generated assets
- Motion language: tactile hover
- Texture: fine-line cartography
- Mark logic: orbiting nodes
- UI density: medium

## Illustration System

- Premise: An original premium conversion showroom illustration system for a commerce site.
- Style mode: Luxury still life (`luxury-still-life`)
- Style selection: auto
- Style rationale: Auto-selected `luxury-still-life` from site intent (commerce, editorial/docs, portfolio/studio), audience signals (reader/learner, client/commissioner), media needs (none), and content terms (var, rem, rgba, color, background, clamp, display, brand, font-size, auntie).
- Style prompt: luxury still-life composition, restrained material detail, premium object photography feel, elegant negative space
- Subject matter: var, rem, rgba, color, background, clamp, display, brand
- Composition grammar: poster-like stacked sections
- Shape language: orbiting nodes translated into layered geometric scenes
- Texture treatment: fine-line cartography
- Quality rules: one strong visual idea per image, foreground/midground/background depth, intentional crop, not centered default composition, brand palette plus one controlled tonal tint, no unreadable text baked into the image, subject matter must come from site context terms, each image must feel related but not cloned

## Media System

- Depth: standard
- Animation: section reveals, hover physics, media poster states, and reduced-motion fallbacks
- Video enabled: True (HyperFrames or Remotion when available; otherwise storyboard and poster assets.)
- 3D enabled: False (Three.js/React Three Fiber or GLB pipeline when project supports it.)
- 2D enabled: False (SVG spritesheet/style guide locally; sprite pipeline for runtime sheets when needed.)
- Audio enabled: False (Local WAV stinger plus prompt/spec for richer music/SFX provider.)

## Avoid

- generic AI purple glow
- stock-template hero layouts
- fake luxury without product meaning
- default-white or default-male representation assumptions
- trademark imitation
- unreadable microtext in generated images

## Palette

- Name: Civic Vermilion
- Base: `#151210`
- Surface: `#F7F2EA`
- Surface alt: `#E3D3C0`
- Ink: `#201915`
- Muted: `#75695E`
- Accent: `#B43B2A`
- Accent alt: `#245C73`

```css
:root {
  --brand-base: #151210;
  --brand-surface: #F7F2EA;
  --brand-surface-alt: #E3D3C0;
  --brand-ink: #201915;
  --brand-muted: #75695E;
  --brand-accent: #B43B2A;
  --brand-accent-alt: #245C73;
  --radius-brand-sm: 8px;
  --radius-brand-md: 14px;
  --radius-brand-lg: 24px;
  --motion-brand-ease: cubic-bezier(0.32, 0.72, 0, 1);
}
```

## Typography

- Display: Archivo
- Body: Source Sans 3
- Mono: Roboto Mono
- Logic: public-institution strength with highly legible UI rhythm

## UI Treatment

- Section spacing: clamp(4rem, 8vw, 9rem)
- Page gutters: clamp(1rem, 4vw, 4rem)
- Grid gap: clamp(1rem, 2.5vw, 2rem)
- Surfaces: layered, tactile, restrained, with no generic card spam.
- Buttons: clear primary action, tactile press state, strong focus ring.
- Forms: visible labels, helper/error text, privacy-aware defaults.
- Navigation: brand-forward, compact, readable, and responsive.

## Asset Direction

- Image: warm documentary/editorial crops, clear subjects, subtle material texture, controlled contrast
- Illustration: reduced line systems, annotated diagrams, modular marks, no decorative filler
- Iconography: thin-line geometric icons with consistent stroke and optical balance
- Motion: measured reveal, tactile press states, restrained parallax, reduced-motion fallback
- 2D: transparent-background props, clean silhouettes, contact sheets for curation when runtime use is needed
- 3D: low-complexity GLB hero objects or product metaphors with readable silhouettes and mobile texture budgets
- Video: short brand loops, title cards, captions, and website-to-video capture for launch or pitch use

## Target Files

- `styles.css`
- `index.html`
- `assets/auntie-mark.svg`
- `assets/studio-preview.svg`

## Existing Asset Dirs

- `assets`

## Asset Plan

- `public/favicon.ico` (favicon): browser tab and legacy favicon support
- `public/favicon.svg` (favicon): modern scalable browser icon
- `public/apple-touch-icon.png` (app-icon): iOS home screen icon
- `public/brand/auntie-ai/icon-192.png` (app-icon): PWA/web manifest icon
- `public/brand/auntie-ai/icon-512.png` (app-icon): PWA/web manifest icon
- `public/brand/auntie-ai/logo-mark.svg` (logo): site mark and reusable UI identity
- `public/brand/auntie-ai/wordmark.svg` (logo): header/footer brand lockup
- `public/brand/auntie-ai/og-image.png` (social): Open Graph/social preview
- `public/brand/auntie-ai/social-card.svg` (social): editable social-card source
- `public/brand/auntie-ai/hero-visual.svg` (hero): first viewport brand signal
- `public/brand/auntie-ai/pattern.svg` (texture): section and panel texture
- `public/brand/auntie-ai/empty-state.svg` (ui-illustration): consistent UI empty/error state illustration
- `public/brand/auntie-ai/product-placeholder.svg` (commerce): product-card fallback imagery
- `public/brand/auntie-ai/checkout-trust-badge.svg` (commerce): checkout/trust visual language
- `public/brand/auntie-ai/article-cover.svg` (editorial): blog/docs cover placeholder
