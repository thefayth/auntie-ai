# Subagent Design Office

Use this when the user explicitly asks for subagents, workers, parallel design
review, or a real website design office.

## Principle

The main Codex agent is the Executive Producer and Integrator. Subagents are
contributors with bounded scopes. They should all influence the final brand
system, but they should not all freely edit the same files.

## Office Modes

### Critique Office

Use for brand direction, visual QA, art direction, and UI review.

- Spawn multiple read-only contributors in parallel.
- Each contributor returns a structured contribution packet.
- Main agent writes their packets into `workers/*.md`.
- Main agent integrates notes into `CONTRIBUTION_BOARD.md`,
  `INTEGRATION_PLAN.md`, `CRITIQUE_LOG.md`, and `DECISIONS.md`.

### Production Office

Use after direction is approved and scopes are clear.

- Spawn implementation workers only when file ownership is disjoint.
- Each worker must know they are not alone in the codebase.
- Each worker edits only its assigned files or module.
- Main agent reviews, integrates, verifies, and updates receipts.

## Recommended Contributor Roster

1. Strategy Director
   - Reads: project docs, homepage, audience signals.
   - Owns: positioning, promise, audience, voice, avoid list.
   - Writes: `workers/01-strategy-director.md`.

2. Brand Eye / Creative Director
   - Reads: current visuals, routes, screenshots, brand kit.
   - Owns: ownability, taste, logo direction, visual argument.
   - Writes: `workers/02-brand-eye.md`.

3. Illustrator And Asset Director
   - Reads: public assets, image/video/3D needs, prompt pack.
   - Owns: image world, icon style, 2D, 3D, video, prompt QA.
   - Writes: `workers/03-illustrator-asset-director.md`.

4. UI Systems Designer
   - Reads: CSS/theme/component files.
   - Owns: tokens, components, responsive layout, interaction states.
   - Writes: `workers/04-ui-systems-designer.md`.

5. UX Editor
   - Reads: routes, forms, copy, CTAs, user flows.
   - Owns: clarity, cognition, conversion, privacy, accessibility.
   - Writes: `workers/05-ux-editor.md`.

6. Motion And Media Director
   - Reads: animation libraries, video/3D/canvas surfaces.
   - Owns: motion intent, reduced motion, media feasibility.
   - Writes: `workers/06-motion-media-director.md`.

7. QA And Taste Reviewer
   - Reads: final design artifacts and rendered site.
   - Owns: second taste pass, generic-AI tells, responsive defects, asset load.
   - Writes: `workers/07-qa-taste-reviewer.md`.

## Contribution Packet

Every contributor returns this shape:

```text
Role:
Skill lenses:
Verdict: approve / revise / escalate
Top 3 contributions:
Implementation implications:
Risks:
Questions:
Files or artifacts affected:
Pass/fail checks:
```

## Conflict Resolution

If contributors disagree:

1. Name the conflict in `INTEGRATION_PLAN.md`.
2. Decide by brand spine first, user goal second, implementation risk third.
3. Record the final call in `DECISIONS.md`.
4. If unresolved and high-impact, ask the user for the smallest useful choice.

## Implementation Ownership

Use disjoint write scopes:

- Token/theme worker: global CSS, Tailwind config, font setup.
- Layout/component worker: shared nav, footer, buttons, cards, sections.
- Page worker: page-specific composition and copy.
- Asset worker: public assets, generated placeholders, alt text, prompt files.
- QA worker: tests, screenshots, audits, issue list.

Never assign two workers to the same file unless one is read-only QA.

## Main Agent Integration Prompt

After workers report back, the main agent should:

1. Summarize all contribution packets.
2. Identify agreements and conflicts.
3. Choose the final direction.
4. Update brand artifacts.
5. Convert approved changes into implementation tickets.
6. Spawn production workers only for disjoint scopes.
7. Verify and close the loop with receipts.
