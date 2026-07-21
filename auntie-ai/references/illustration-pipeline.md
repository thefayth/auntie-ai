# Original Illustration Pipeline

Use this when a project needs original, gorgeous illustrations rather than only
logos, tokens, and generic placeholder art.

## Principle

Illustrations must be a brand system, not isolated pretty pictures. They should
come from the site's content, category, audience, metaphor, palette, and design
DNA.

## Two-Layer Production Model

1. Local deterministic layer
   - Generate original SVG illustration assets that can ship immediately.
   - Use project-specific geometry, palette, metaphor, content terms, and
     layout grammar.
   - Store under `public/brand/<target-brand-slug>/illustrations/`.

2. Model-directed art layer
   - Use `imagegen` or a connected image provider to create richer bitmap
     illustrations.
   - Use the generated art bible and shot-list prompts.
   - Store sources, generated images, and exports separately.
   - Record each output in the asset manifest with prompt, tool, date, and
     approval status.

## Required Illustration Artifacts

- `ILLUSTRATION_SYSTEM.md`
- `prompts/illustration-suite.prompt.md`
- `public/brand/<target-brand-slug>/illustrations/hero-illustration.svg`
- `public/brand/<target-brand-slug>/illustrations/spot-illustration-01.svg`
- `public/brand/<target-brand-slug>/illustrations/process-illustration.svg`
- `public/brand/<target-brand-slug>/illustrations/empty-state-illustration.svg`
- `public/brand/<target-brand-slug>/illustrations/social-illustration.svg`

## Style Bible Fields

- Illustration premise
- Style mode
- Subject matter
- Composition grammar
- Shape language
- Line language
- Texture treatment
- Palette rules
- Character/people rules when relevant
- Cultural representation rules
- Accessibility constraints
- Do-not-use list

## Style Modes

Pick one primary mode and, if needed, one secondary influence. Do not mix many
styles at once.

- `editorial-vector`: crisp vector scenes, strong shapes, publication quality.
- `anime`: cinematic anime-inspired character/scene language, original
  characters only, no imitation of named studios or living artists.
- `painterly`: brush texture, expressive light, gallery/editorial feel.
- `photoreal`: realistic photography/art-directed stills, believable lighting,
  no fake stock energy.
- `3d-render`: dimensional rendered objects/scenes, product-quality materials,
  mobile-friendly if used in WebGL.
- `clay-3d`: soft tactile 3D forms, friendly product storytelling.
- `collage`: editorial cut-paper/photo collage, layered provenance-aware assets.
- `diagrammatic`: systems diagrams, maps, flows, technical illustrations.
- `brutalist-print`: raw type, hard crops, scans, stamps, mechanical texture.
- `luxury-still-life`: premium object/texture compositions, restraint, material
  detail.
- `comic-graphic`: panels, bold action, graphic storytelling.
- `storybook`: warm narrative illustration, gentle scenes, family/community fit.

### Style Selection Rules

- Let the user's explicit style request win.
- If no style is requested, infer style from site intent, existing assets,
  audience, and design DNA.
- Keep style consistent across hero, section, empty state, social card, and
  asset prompts.
- Avoid living artist names and exact studio imitation. Describe visual
  qualities instead.
- Do not force people/characters where product, diagram, object, or environment
  art would fit better.

## Quality Bar

The set should feel:

- ownable
- coherent
- editorial
- emotionally specific
- high-craft
- usable in a real website
- different from other projects using the same tool

Avoid:

- generic SaaS blobs
- random floating people
- copied famous artists
- fake luxury
- unreadable text baked into images
- diversity as decoration
- style drift between sections
