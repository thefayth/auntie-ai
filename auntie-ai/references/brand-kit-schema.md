# Brand Kit Schema

Use this schema for every Auntie AI brand-kit artifact. Keep it concise in
chat, but complete in files.

## Required Sections

1. Brand Spine
   - name
   - category
   - audience
   - promise
   - core metaphor
   - visual tension
   - avoid list

2. Identity System
   - logo/mark direction
   - wordmark direction
   - icon rules
   - pattern/texture rules
   - do-not-copy references

3. UI Tokens
   - color CSS variables
   - typography stack
   - spacing scale
   - radii
   - shadow/elevation
   - border/surface rules
   - motion tokens

4. Website Application
   - hero treatment
   - navigation
   - sections
   - cards/panels
   - forms
   - buttons
   - media
   - footer
   - responsive behavior

5. Asset Direction
   - photography/image treatment
   - illustration direction
   - icon direction
   - universal web asset checklist
   - context-specific asset checklist
   - 2D asset direction
   - 3D asset direction
   - video/motion direction
   - audio/SFX direction if relevant

6. Prompt Pack
   - brand-board prompt
   - one prompt template per website section
   - hero image prompt
   - icon set prompt
   - texture/pattern prompt
   - 2D sprite or game asset prompt when relevant
   - 3D asset prompt when relevant
   - video/motion prompt when relevant

7. Implementation Map
   - detected stack
   - target files
   - token insertion point
   - component updates
   - asset output paths
   - homepage/UI wiring notes
   - verification commands
   - rollback notes

8. Studio Loop
   - roles
   - pass sequence
   - critique log
   - worker contribution files
   - contribution board
   - integration plan
   - taste pass A
   - UI/UX pass
   - taste pass B
   - unresolved issues

9. Receipts
   - date
   - source files inspected
   - assumptions
   - generated files
   - backups
   - commands run
   - unresolved risks

## Prompt Template

```text
Create a premium brand-system asset for [BRAND_NAME].
Category: [CATEGORY].
Audience: [AUDIENCE].
Core metaphor: [METAPHOR].
Visual tension: [TENSION].
Palette: [PALETTE].
Typography: [TYPE].
Image treatment: [IMAGE_TREATMENT].
UI treatment: [UI_TREATMENT].

The result must feel ownable, polished, culturally aware, and production-ready.
Avoid generic AI purple/blue glow, fake luxury, stock-template layouts,
trademark imitation, unreadable text, and decorative assets that do not support
the brand premise.
```

## Implementation Check

Before finishing, confirm:

- The first viewport announces the brand clearly.
- Tokens are centralized.
- Components inherit the system instead of hardcoding random one-offs.
- Assets share one visual world.
- Motion is purposeful and respects reduced motion.
- Contrast, focus states, labels, and alt text are present.
- Old files are preserved or backed up.
- The final answer includes file paths and verification receipts.
