# Implementation Map

## Detected Stack

- Frameworks: unknown
- Styling: CSS
- Motion/media libraries: none detected
- Package manager: unknown

## Target Files

- `styles.css`
- `index.html`
- `assets/auntie-mark.svg`
- `assets/studio-preview.svg`

## Suggested Order

1. Add or update centralized CSS variables/theme tokens.
2. Update shared layout, navigation, footer, buttons, cards, and forms.
3. Apply page-level section treatments.
4. Add generated assets under a clearly named public/assets folder.
5. Verify desktop, mobile, contrast, focus, asset loading, and build health.

## Verification

- run format/lint/build/test commands available in package.json
- open the app in browser and capture desktop/mobile screenshots
- check contrast, focus states, responsive layout, and asset loading
- confirm generated media has alt text or accessible fallback

## Rollback Notes

- Generated brand docs live under `docs/brand/auntie-ai/`.
- Existing generated docs are backed up before replacement.
- Keep old production assets until the user approves cleanup.
