# Media System

Depth: standard
Style mode: luxury-still-life
Motion language: tactile hover

## Animation

- Level: section reveals, hover physics, media poster states, and reduced-motion fallbacks
- Classes: auntie-kit-reveal, auntie-kit-float, auntie-kit-media-stage
- Reduced motion: All generated motion must have a static equivalent.

## Video

- Enabled: True
- Tooling: HyperFrames or Remotion when available; otherwise storyboard and poster assets.

### Outputs

- `public/brand/auntie-ai/media/video-poster.svg`
- `public/brand/auntie-ai/media/video-storyboard.svg`
- `docs/brand/auntie-ai/prompts/video-concept.prompt.md`

## 3D

- Enabled: False
- Tooling: Three.js/React Three Fiber or GLB pipeline when project supports it.

### Outputs

- `public/brand/auntie-ai/media/3d-scene-spec.json`
- `public/brand/auntie-ai/media/3d-poster.svg`
- `src/components/auntie-kit/BrandMediaStage.tsx`

## 2D

- Enabled: False
- Tooling: SVG spritesheet/style guide locally; sprite pipeline for runtime sheets when needed.

### Outputs

- `public/brand/auntie-ai/media/sprite-style-guide.svg`
- `public/brand/auntie-ai/media/spritesheet-contact.svg`
- `docs/brand/auntie-ai/prompts/two-d-animation.prompt.md`

## Audio

- Enabled: False
- Tooling: Local WAV stinger plus prompt/spec for richer music/SFX provider.

### Outputs

- `public/brand/auntie-ai/media/brand-stinger.wav`
- `public/brand/auntie-ai/media/sfx-manifest.json`
- `docs/brand/auntie-ai/prompts/audio-sfx.prompt.md`

