# Media System

Depth: light
Style mode: editorial-vector
Motion language: static-first with purposeful accents

## Animation

- Level: micro-interactions and tasteful reveal classes
- Classes: auntie-kit-reveal, auntie-kit-float, auntie-kit-media-stage
- Reduced motion: All generated motion must have a static equivalent.

## Video

- Enabled: False
- Tooling: HyperFrames or Remotion when available; otherwise storyboard and poster assets.

### Outputs

- `public/brand/civic-memory-archive/media/video-poster.svg`
- `public/brand/civic-memory-archive/media/video-storyboard.svg`
- `docs/brand/auntie-ai/prompts/video-concept.prompt.md`

## 3D

- Enabled: False
- Tooling: Three.js/React Three Fiber or GLB pipeline when project supports it.

### Outputs

- `public/brand/civic-memory-archive/media/3d-scene-spec.json`
- `public/brand/civic-memory-archive/media/3d-poster.svg`
- `src/components/auntie-kit/BrandMediaStage.tsx`

## 2D

- Enabled: False
- Tooling: SVG spritesheet/style guide locally; sprite pipeline for runtime sheets when needed.

### Outputs

- `public/brand/civic-memory-archive/media/sprite-style-guide.svg`
- `public/brand/civic-memory-archive/media/spritesheet-contact.svg`
- `docs/brand/auntie-ai/prompts/two-d-animation.prompt.md`

## Audio

- Enabled: False
- Tooling: Local WAV stinger plus prompt/spec for richer music/SFX provider.

### Outputs

- `public/brand/civic-memory-archive/media/brand-stinger.wav`
- `public/brand/civic-memory-archive/media/sfx-manifest.json`
- `docs/brand/auntie-ai/prompts/audio-sfx.prompt.md`
