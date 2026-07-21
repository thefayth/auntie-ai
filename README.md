# Auntie AI

**A context-built brand office for Codex.**

Auntie AI reads the website project in front of it, infers that project's identity, convenes a bounded design office, and produces an implementation-ready brand system. It does not apply the Auntie AI look to client work. The target project keeps its own name, audience, visual world, and source files.

[Live browser studio](https://auntie-ai-brand-office.indigo-iris-5804.chatgpt.site/) | [GitHub Pages fallback](https://thefayth.github.io/auntie-ai/) | [Demo film](https://youtu.be/H8qelGEUJ5Y) | [Release assets](https://github.com/thefayth/auntie-ai/releases/tag/build-week-2026) | [Build Week notes](./BUILD_WEEK.md) | [Submission packet](./submission/DEVPOST.md)

![Auntie AI commerce direction](./submission/screenshots/01-food-studio.png)

## What it produces

- Evidence-backed brand inference with confidence and source candidates
- Audience, promise, voice, design DNA, palette, type, art direction, and motion language
- A multi-worker contribution board with strategy, creative, image, UX, UI, media, taste, and implementation passes
- A context-specific website asset tree including `.ico`, favicon, app icons, open graph, hero, section, social, illustration, video, audio, 2D, 3D, responsive crops, alt text, and fallbacks when the project needs them
- Prompt packs, implementation tickets, QA receipts, decision logs, backup records, and a portable JSON kit
- Safe baseline assets and CSS/UI wiring with marked blocks and backups

## Browser studio

The static studio is a zero-account judgeable sandbox. It runs entirely in the browser and does not upload or store pasted content.

```powershell
python -m http.server 4179 --directory site
```

Open `http://127.0.0.1:4179/`. Try all three fixtures to see the brand system and asset plan change across commerce, a civic archive, and a developer platform.

## Install

Clone the repository, then copy the skill into your Codex skills directory:

```powershell
git clone https://github.com/thefayth/auntie-ai.git
New-Item -ItemType Directory -Force "$env:USERPROFILE\.codex\skills\auntie-ai" | Out-Null
Copy-Item ".\auntie-ai\*" "$env:USERPROFILE\.codex\skills\auntie-ai" -Recurse -Force
```

No Codex restart is normally required. Start a task in the website project you want to brand and say:

```text
Auntie AI: read this project, infer the brand from its content and audience,
run the full design office, generate the assets this site actually needs,
implement the accepted system, and verify it at mobile and desktop sizes.
```

You do not need to supply a brand name. The skill checks project title, manifest, package metadata, headings, README, folder name, routes, assets, and existing design patterns before choosing.

## Command line

Audit without writing:

```powershell
python "$env:USERPROFILE\.codex\skills\auntie-ai\scripts\auntie_brand.py" --root .
```

Write the office packet:

```powershell
python "$env:USERPROFILE\.codex\skills\auntie-ai\scripts\auntie_brand.py" --root . --write
```

Generate safe baseline assets and implementation wiring:

```powershell
python "$env:USERPROFILE\.codex\skills\auntie-ai\scripts\auntie_brand.py" --root . --implement
```

Overrides remain available for unusual briefs, but auto-selection is the default:

```powershell
python "$env:USERPROFILE\.codex\skills\auntie-ai\scripts\auntie_brand.py" --root . --implement --style-mode painterly --media-depth cinematic
```

## Office loop

1. **Context researcher** inspects content, code, assets, routes, product, audience, and constraints.
2. **Brand strategist** establishes the promise, personality, trust level, and category position.
3. **Creative director** chooses one ownable visual thesis.
4. **Image and illustration director** defines photography, illustration, generation, casting, crops, and source quality.
5. **UX editor** sharpens voice, hierarchy, comprehension, and accessibility.
6. **UI systems designer** translates direction into tokens and responsive component behavior.
7. **Motion and spatial director** decides whether 2D, 3D, video, audio, or restrained motion advances the story.
8. **Taste reviewer** critiques the integrated work and requests a bounded second pass.
9. **Implementation engineer** applies the accepted system, creates backups, and records verification.

Workers contribute through shared artifacts and explicit handoffs. Read-only critique can run in parallel; edits to the same file remain integration-gated.

## Architecture

```mermaid
flowchart LR
  A["Project content + code"] --> B["Context inference"]
  B --> C["Specialist office passes"]
  C --> D["Taste revision"]
  D --> E["Brand kit + asset tree"]
  E --> F["Reversible implementation"]
  F --> G["Responsive QA + receipts"]
  C --> H["Browser studio"]
  E --> H
```

The browser studio is deterministic and transparent. The Codex skill is the full project-aware implementation path. Generative image, video, 3D, and audio tools remain pluggable production lanes; Auntie AI supplies their shared art direction, prompts, review gates, and final implementation map.

## Verification

```powershell
node --check site\main.js
python -m py_compile auntie-ai\scripts\auntie_brand.py
python auntie-ai\scripts\auntie_brand.py --root tests\fixtures\civic-memory --implement
```

The checked-in civic fixture proves that the skill infers the target name without `--brand-name`, generates a target-scoped asset namespace, writes the complete design-office packet, creates baseline website media, modifies CSS, and saves a backup.

## Repository map

- `auntie-ai/` - installable Codex skill and Python scaffold engine
- `site/` - dependency-free public browser studio
- `web/` - Sites-compatible React/Vinext source for the richer hosted surface
- `tests/fixtures/` - real write-mode inference fixture and generated evidence
- `submission/` - Devpost copy, video script, screenshots, and release materials
- `BUILD_WEEK.md` - baseline/new-work ledger for contest eligibility

## Privacy and ownership

- Local inspection is the default.
- Auntie AI does not require project content to be uploaded to use the scaffold.
- Existing source assets are preserved; generated and approved media stay distinguishable.
- Implementation uses marked blocks, backups, decision logs, and receipts.
- Auntie AI is production provenance, not visible client branding.

## License

Apache-2.0. See [LICENSE](./LICENSE).
