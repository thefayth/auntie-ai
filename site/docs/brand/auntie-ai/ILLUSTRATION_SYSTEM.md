# Illustration System

## Art Bible

- Premise: An original premium conversion showroom illustration system for a commerce site.
- Style mode: Luxury still life (`luxury-still-life`)
- Style selection: auto
- Rationale: Auto-selected `luxury-still-life` from site intent (commerce, editorial/docs, portfolio/studio), audience signals (reader/learner, client/commissioner), media needs (none), and content terms (var, rem, rgba, color, background, clamp, display, brand, font-size, auntie).
- Style prompt: luxury still-life composition, restrained material detail, premium object photography feel, elegant negative space
- Subject matter: var, rem, rgba, color, background, clamp, display, brand
- Composition grammar: poster-like stacked sections
- Shape language: orbiting nodes translated into layered geometric scenes
- Line language: confident thin-to-medium lines with selective filled masses
- Texture treatment: fine-line cartography
- Palette rules: Use brand base, surface, accent, accent-alt, muted, and one tonal tint only.
- People rules: Include people only when the site context supports it; represent them with dignity and specificity, never as decorative diversity filler.
- Accessibility constraints: No important text baked into raster images; maintain contrast and provide alt text.

## Shot List

- `hero-illustration` -> `public/brand/auntie-ai/illustrations/hero-illustration.svg`: First-viewport brand world and visual hook. Composition: large editorial image with one unmistakable subject, asymmetric negative space, and brand mark logic embedded in the scene
- `spot-illustration-01` -> `public/brand/auntie-ai/illustrations/spot-illustration-01.svg`: Feature or proof-point illustration. Composition: compact spot image with strong silhouette and one product/context detail
- `process-illustration` -> `public/brand/auntie-ai/illustrations/process-illustration.svg`: Explains process, system, or transformation. Composition: beautiful system/process image with layered path, nodes, and before/after tension
- `empty-state-illustration` -> `public/brand/auntie-ai/illustrations/empty-state-illustration.svg`: Empty, loading, or error state with brand warmth. Composition: small quiet scene that reassures without becoming cute filler
- `social-illustration` -> `public/brand/auntie-ai/illustrations/social-illustration.svg`: Editorial/social visual for previews and launch content. Composition: poster-like editorial crop with high contrast and social preview readability

## Editorial Quality Rules

- one strong visual idea per image
- foreground/midground/background depth
- intentional crop, not centered default composition
- brand palette plus one controlled tonal tint
- no unreadable text baked into the image
- subject matter must come from site context terms
- each image must feel related but not cloned

## Do Not Use

- generic SaaS blob people
- random floating shapes without metaphor
- copied famous artist styles
- trademarked characters or brand marks
- unreadable AI-generated text
- one-off illustration styles that drift between sections
