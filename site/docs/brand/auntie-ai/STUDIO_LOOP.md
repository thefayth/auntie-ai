# Studio Loop

Mode: subagent office mode when the user explicitly asks for subagents/workers; otherwise serial skill-lens critique

## Roles

### Executive Creative Director

- Worker id: `creative-director`
- Skill lenses: brandkit, high-end-visual-design, gpt-taste
- Owns: quality bar, visual distinctiveness, taste pass A, and final direction
- Contribution file: `docs/brand/auntie-ai/workers/creative-director/notes.md`
- Write scope: docs/brand/auntie-ai/workers/creative-director/

### Brand Strategist

- Worker id: `brand-strategist`
- Skill lenses: brandkit, identity-aware review skills, provenance/memory-safety review
- Owns: positioning, audience, promise, metaphor, voice, avoid list, and provenance
- Contribution file: `docs/brand/auntie-ai/workers/brand-strategist/notes.md`
- Write scope: docs/brand/auntie-ai/workers/brand-strategist/

### Illustrator And Asset Director

- Worker id: `asset-director`
- Skill lenses: imagegen, imagegen-frontend-web, ai-game-art-pipeline, sprite-pipeline, web-3d-asset-pipeline
- Owns: image world, logo direction, icon set, 2D, 3D, video, and prompt quality
- Contribution file: `docs/brand/auntie-ai/workers/asset-director/notes.md`
- Write scope: docs/brand/auntie-ai/workers/asset-director/

### UI Systems Designer

- Worker id: `ui-systems-designer`
- Skill lenses: design-taste-frontend, ui-ux-pro-max, redesign-existing-projects
- Owns: tokens, components, responsive layout, theme architecture, and interaction states
- Contribution file: `docs/brand/auntie-ai/workers/ui-systems-designer/notes.md`
- Write scope: docs/brand/auntie-ai/workers/ui-systems-designer/

### UX Editor

- Worker id: `ux-editor`
- Skill lenses: ui-ux-pro-max, identity-aware review skills, accessibility review
- Owns: flow, copy hierarchy, forms, privacy, accessibility, conversion, and cognitive load
- Contribution file: `docs/brand/auntie-ai/workers/ux-editor/notes.md`
- Write scope: docs/brand/auntie-ai/workers/ux-editor/

### Motion And Media Director

- Worker id: `motion-media-director`
- Skill lenses: HyperFrames, Remotion, GSAP, Three.js
- Owns: motion intent, reduced-motion behavior, video, 3D, and media feasibility
- Contribution file: `docs/brand/auntie-ai/workers/motion-media-director/notes.md`
- Write scope: docs/brand/auntie-ai/workers/motion-media-director/

### Implementation Engineer

- Worker id: `implementation-engineer`
- Skill lenses: frontend stack skills, shadcn, deployment plugins when needed
- Owns: safe patches, disjoint implementation scopes, theme integration, and build verification
- Contribution file: `docs/brand/auntie-ai/workers/implementation-engineer/notes.md`
- Write scope: assigned project files only after integration approval

### QA And Taste Reviewer

- Worker id: `qa-taste-reviewer`
- Skill lenses: design-taste-frontend, image-to-code, Browser, Playwright
- Owns: taste pass B, screenshots, asset checks, responsive defects, and regression risk
- Contribution file: `docs/brand/auntie-ai/workers/qa-taste-reviewer/notes.md`
- Write scope: docs/brand/auntie-ai/workers/qa-taste-reviewer/ and QA receipts

## Pass Sequence

1. Pass 0: Intake and evidence
2. Pass 1: Direction pitch with 2 to 3 options and scoring
3. Pass 2: Brand system draft
4. Pass 3: Cross-skill critique
5. Pass 4: Taste pass A
6. Pass 5: UI and UX pass
7. Pass 6: Revision
8. Pass 7: Taste pass B
9. Pass 8: Production QA

## Critique Format

```text
Role:
Scope:
Inputs read:
Artifacts produced:
Verdict: approve / revise / escalate
Required change:
Files or artifacts affected:
Conflicts or dependencies:
Confidence:
```

## Integration Rule

Subagents contribute packets. The main agent integrates. Implementation workers
only edit files after the contribution board and integration plan agree on
ownership boundaries.

## Exit Criteria

- Brand spine, UI tokens, art direction, and implementation map agree.
- Taste pass A and taste pass B have no unresolved high-impact issues.
- UI/UX pass covers first viewport, repeated components, forms, mobile, focus,
  contrast, and readable text.
- Image/video/2D/3D prompts share one visual world.
- Verification receipts are recorded or blockers are explicit.
