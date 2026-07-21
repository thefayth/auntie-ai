# Studio Loop

Use this when Auntie AI needs to behave like a real website design
office instead of a one-shot generator.

## Operating Rule

Run multiple skill lenses over the same brand system. Each pass must either
approve, revise, or escalate a concrete issue. Avoid vague taste notes.

If the user explicitly asks for parallel agents or subagents, split roles into
agents with disjoint scopes. Otherwise, run the studio loop serially and write
the results into `docs/brand/auntie-ai/CRITIQUE_LOG.md`.

For subagent office mode, also read `subagent-office.md`. Each worker must
produce a contribution packet, and the main agent must integrate those packets
before implementation.

## Roles

1. Executive Creative Director
   - Owns the quality bar, brand premise, visual distinctiveness, and final
     decision record.
   - Skill lenses: `brandkit`, `high-end-visual-design`, `gpt-taste`.

2. Brand Strategist
   - Defines audience, promise, positioning, metaphor, voice, avoid list, and
     why the brand is ownable.
   - Skill lenses: `brandkit`, identity-aware review, provenance review.

3. Illustrator And Asset Director
   - Defines image world, logo direction, icon set, illustration, 2D assets, 3D
     objects, video loops, and prompt packs.
   - Skill lenses: `imagegen`, `imagegen-frontend-web`,
     `ai-game-art-pipeline`, `sprite-pipeline`, `web-3d-asset-pipeline`,
     HyperFrames, Remotion, Canva.

4. UI Systems Designer
   - Converts brand into tokens, components, layout rhythm, responsive behavior,
     interaction states, and theme architecture.
   - Skill lenses: `design-taste-frontend`, `ui-ux-pro-max`,
     `redesign-existing-projects`, `build-web-apps:frontend-app-builder`.

5. UX Editor
   - Checks flow, page purpose, copy hierarchy, cognitive load, forms, empty
     states, privacy, accessibility, and conversion.
   - Skill lenses: `ui-ux-pro-max`, identity-aware review, accessibility
     review.

6. Motion And Media Director
   - Checks motion logic, reduced-motion behavior, video/3D fit, and whether
     animation supports meaning.
   - Skill lenses: HyperFrames, Remotion, GSAP, Three.js, frontend testing.

7. Implementation Engineer
   - Maps the approved brand system into actual files with small reversible
     patches and build verification.
   - Skill lenses: stack-specific frontend skills, shadcn, Vercel/Netlify as
     needed.

8. QA And Taste Reviewer
   - Runs the second taste pass after implementation, catches generic AI tells,
     layout overlap, broken assets, inconsistency, and regression risk.
   - Skill lenses: `design-taste-frontend`, `image-to-code`, Browser,
     Playwright, frontend testing.

## Pass Sequence

### Pass 0: Intake And Evidence

- Inspect files, screenshots, assets, routes, CSS variables, and docs.
- Record source files and assumptions.

### Pass 1: Direction Pitch

- Produce 2 to 3 brand directions.
- Score each for ownability, implementation cost, site fit, asset potential,
  accessibility, and strategic durability.
- Pick one direction and explain why.

### Pass 2: Brand System Draft

- Build the first complete system: spine, tokens, UI language, art direction,
  asset prompt pack, and implementation map.

### Pass 3: Cross-Skill Critique

Each role adds notes in this format:

```text
Role:
Skill lens:
Verdict: approve / revise / escalate
Issue:
Required change:
Files or artifacts affected:
```

When subagents are used, each role writes or returns this note as a worker
contribution packet. The main agent updates `CONTRIBUTION_BOARD.md` and
`INTEGRATION_PLAN.md` before any production edits.

### Pass 4: Taste Pass A

Check:

- Does it avoid generic AI design tells?
- Does the brand have a strong visual argument?
- Is the logo/mark direction meaningful?
- Are images, type, layout, and UI one world?
- Is there enough restraint?

### Pass 5: UI And UX Pass

Check:

- Does the first viewport clearly carry the brand?
- Are routes and components covered?
- Are forms, buttons, empty states, errors, focus, and mobile handled?
- Does it reduce cognitive load without reducing control?

### Pass 6: Revision

- Apply the minimum changes required by critique.
- Keep a changelog and backups.

### Pass 7: Taste Pass B

Run the taste check again after UI revisions. This catches designs that began
strong but became generic during implementation.

### Pass 8: Production QA

- Build/lint/test when available.
- Verify screenshots at desktop and mobile.
- Confirm assets load.
- Confirm no overlap or unreadable text.
- Summarize receipts.

## Loop Exit Criteria

Exit only when:

- Brand spine, UI tokens, art direction, and implementation map agree.
- There are no unresolved high-impact critique items.
- First viewport and repeated components clearly show the brand.
- Image/video/2D/3D prompts share one visual world.
- Verification receipts are recorded or blockers are explicit.
