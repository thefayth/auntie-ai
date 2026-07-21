# Implementation Tickets

## ticket-001-theme-tokens: Install brand tokens and global theme

- Owner: implementation-engineer
- Status: todo
- QA required: True

### Target Files

- `styles.css`
- `index.html`
- `assets/auntie-mark.svg`
- `assets/studio-preview.svg`

### Acceptance Criteria

- centralized tokens exist
- old theme is recoverable
- contrast is checked

### Rollback

Restore backed-up theme files or revert the scoped patch.

## ticket-002-shared-components: Apply brand language to shared navigation, buttons, cards, forms, and footer

- Owner: implementation-engineer
- Status: todo
- QA required: True

### Target Files

- To be assigned.

### Acceptance Criteria

- shared components use tokens
- focus states exist
- mobile states are stable

### Rollback

Revert component-only patch.

## ticket-003-assets: Generate or place approved brand assets

- Owner: asset-director
- Status: todo
- QA required: True

### Target Files

- `assets`

### Acceptance Criteria

- assets have usage notes
- alt text or fallback exists
- source and export paths are tracked

### Rollback

Keep old assets until cleanup is approved.
