# Auntie AI submission film receipt

- Public video: https://youtu.be/H8qelGEUJ5Y
- Release mirror: https://github.com/thefayth/auntie-ai/releases/tag/build-week-2026
- Title: Auntie AI: A Context-Built Brand Office for Codex | OpenAI Build Week 2026
- Published: July 21, 2026
- Runtime: 2:42.87
- Frame: 1920x1080, 30 fps
- Video: H.264 High, yuv420p
- Audio: AAC-LC, 48 kHz mono
- Integrated loudness: -17.4 LUFS
- True peak: -1.4 dBFS
- Master SHA-256: `6939863B4FAD04B5BCF8DC9B3B57AF618C42379ECC3F2BF7514A57D91170A9E8`
- YouTube copyright check: complete, no issues found
- Audience: not made for kids
- Visibility: public

The film uses the actual Auntie AI browser studio, the real Civic Memory implementation fixture, original generated editorial artwork, and a rendered mobile proof. Captions are burned into the master and preserved separately in `auntie-ai-demo.en.srt`.

The narration was synthesized with HeyGen's Derya broadcaster voice. The source audio remains local and is excluded from Git history; the final public master is preserved on YouTube and as a GitHub release asset.

The generated custom thumbnail is preserved in `auntie-ai-thumbnail.png` and as an editable Canva design. YouTube requires one-time phone verification before this new channel can attach custom thumbnails, so the public video currently uses a selected frame while the submission packet uses the intended artwork.

## Reproduce

```powershell
powershell -ExecutionPolicy Bypass -File submission/render-video.ps1
```

The renderer expects the local narration at `submission/auntie-ai-narration.mp3` and the tracked screenshots in `submission/screenshots/`.
