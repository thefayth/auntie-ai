---
name: auntie-ai
description: "Universal Codex brand-kit and website asset production office. Use when the user says \"auntie ai\", \"brand it auntie\", \"create a brand kit\", \"build website assets\", or asks for brand direction, visual identity, UI design, image/video/2D/3D asset generation, art direction, design-system tokens, and whole-site implementation for an existing or new website. Auntie AI is the tool/operator name; generated assets must belong to the target brand, not apply Auntie AI branding to the target site."
---

# Auntie AI

Auntie AI is a universal brand-kit tool for Codex. It inspects a website
project, identifies the target brand, designs that brand's own visual system,
generates the website asset set, and helps implement the UI with office-style
review passes.

Treat `auntie ai`, `brand it auntie`, and similar phrases as permission to
inspect the current project and produce the smallest complete brand-and-asset
takeover that is reversible, auditable, and target-brand specific.

## Non-Negotiable Rule

Auntie AI is the maker, not the brand being made.

- Do not stamp Auntie AI identity, copy, logo, colors, or visible labels onto a
  client/project site unless the target brand is literally Auntie AI.
- Auntie AI should infer the target brand name from the project by default:
  site title, manifest, metadata, package fields, headings, README, routes, and
  folder name as a last fallback.
- `--brand-name` is only an override for unusual cases, such as `COAI`,
  `ThankFish`, a client brand, or a hidden launch name the repo cannot know.
- Generated visuals, OG images, marks, wordmarks, section art, 2D/3D/video
  prompts, and UI tokens must serve the target brand's own story.
- Auntie AI may appear in docs/receipts as production provenance only.

## Default Behavior

When triggered without more detail:

1. Inspect stack, routes, copy, public assets, screenshots, CSS/theme files,
   component files, and existing brand docs.
2. Infer the target brand name, category, audience, conversion job, trust
   level, proof structure, and content intent.
3. Extract context signals from headings, route names, product language,
   project cards, assets, dependencies, and media surfaces.
4. Choose a visual style automatically unless the user explicitly overrides it.
5. Build a project-specific brand spine: promise, audience, metaphor, voice,
   visual tension, design DNA, style rationale, and avoid list.
6. Generate a full office tree under `docs/brand/auntie-ai/`.
7. Generate public website assets under `public/brand/<target-brand-slug>/`.
8. Implement tokens/assets/UI only when the user asks for implementation or the
   request clearly implies action.
9. Run available verification and record receipts.

If there is no local repo, produce a portable brand kit and asset-generation
plan instead of editing files.

## Helper Script

Use dry-run first when the repo is large or uncertain:

```powershell
python "$env:USERPROFILE\.codex\skills\auntie-ai\scripts\auntie_brand.py" --root .
```

Write the design-office files without touching UI:

```powershell
python "$env:USERPROFILE\.codex\skills\auntie-ai\scripts\auntie_brand.py" --root . --write
```

Generate baseline assets, CSS tokens, and safe UI wiring:

```powershell
python "$env:USERPROFILE\.codex\skills\auntie-ai\scripts\auntie_brand.py" --root . --implement
```

Force an art style or heavier media system only when appropriate:

```powershell
python "$env:USERPROFILE\.codex\skills\auntie-ai\scripts\auntie_brand.py" --root . --implement --style-mode photoreal --media-depth cinematic
```

Use `--brand-name "Target Brand"` only when you need to override the inferred
name.

Supported style modes include `editorial-vector`, `anime`, `painterly`,
`photoreal`, `3d-render`, `clay-3d`, `collage`, `diagrammatic`,
`brutalist-print`, `luxury-still-life`, `comic-graphic`, and `storybook`.

Media depth can be `auto`, `light`, `standard`, `heavy`, or `cinematic`.

## COAI-Style Asset Work

For portfolio, public-persona, campaign, studio, or proof-heavy sites, work the
way a strong COAI-style asset system works on a public website:

- Make project cards, proof modules, launch visuals, CTA graphics, social
  preview images, section illustrations, and trust markers feel connected.
- Build assets from the site's real record: names, offers, projects, proof,
  routes, audiences, and operational story.
- Use editorial-ready imagery and source prompts that can be refined with
  image generation, not generic placeholder art.
- Keep assets modular so they can be reused across homepage, project pages,
  decks, social cards, and launch materials.

## Studio Loop

Read `references/studio-loop.md` when the job needs a real design-office loop.
Read `references/subagent-office.md` when the user asks for subagents, workers,
parallel review, or a full design-office team.
Read `references/capability-map.md` for image generation, video, 2D, 3D,
external design tools, presentations, or review plugins.
Read `references/illustration-pipeline.md` when the project needs original
illustrations or editorial images.
Read `references/brand-kit-schema.md` for the artifact schema.

Default office roles:

1. Creative Director sets the quality bar and final visual argument.
2. Brand Strategist defines positioning, audience, proof, voice, and avoid list.
3. Illustrator/Asset Director defines image, icon, 2D, 3D, video, and prompt
   systems.
4. UI Systems Designer turns direction into tokens, components, layout, and
   responsive behavior.
5. UX Editor checks clarity, cognition, forms, conversion, privacy, and
   accessibility.
6. Motion/Media Director checks animation, video, 3D, audio, and reduced
   motion.
7. Implementation Engineer maps the approved system into files with reversible
   patches.
8. QA/Taste Reviewer catches generic AI tells, layout defects, asset loading
   issues, and regression risk.

Use subagents only when the user explicitly asks for subagents/workers/parallel
office mode. Otherwise run the loop serially as skill-lens critique passes.

## Implementation Standard

Prefer the project's existing architecture over adding a new one.

Common implementation moves:

- Add or update CSS variables and theme tokens.
- Extend Tailwind or global CSS when present.
- Generate universal web assets: `favicon.ico`, `favicon.svg`,
  `apple-touch-icon.png`, app icons, Open Graph image, logo mark, wordmark,
  hero visual, pattern, empty-state art, and an asset manifest.
- Generate context-specific assets only when evidence calls for them, such as
  project-card visuals, article covers, product placeholders, chart textures,
  map/location graphics, 2D sprite guides, 3D posters, video posters, or audio
  cue manifests.
- Keep old assets until the user approves cleanup.
- Record generated artifacts, backups, commands, screenshots, and risks.

Do not imitate real logos, celebrities, living artists, trademarked brands, or
named studio styles. Do not bury the target brand in tiny nav text; the first
viewport should carry the target brand world clearly.

## Verification

Before claiming completion:

- Run available format/lint/build/test commands.
- Open the app in a browser when a dev server exists.
- Check desktop and mobile screenshots.
- Confirm text does not overlap or overflow.
- Confirm images/video/3D/canvas assets render and load.
- Check contrast, focus states, reduced-motion behavior, and alt text.
- Summarize changed files, generated assets, commands run, and unresolved risks.
