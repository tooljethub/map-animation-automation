# Video Tools Stack — 13 Tools for Map Animation and ToolJet Videos

Verified 2026-12-24. Only the tool needed for the current pipeline step runs.
Heavy GPU/model tools are documented with wrappers; models are downloaded
only when a real job needs them, never blindly. No curl|sh, no unpinned
`npx @latest` config writers, no secrets in this repository.

| # | Tool | Verified source | Licence | Pipeline role | Install status in Muse workspace |
|---|------|-----------------|---------|---------------|-----------------------------------|
| 1 | Blender MCP (MCP for Blender) | github.com/ahujasid/mcp-for-blender | GPL-3.0-or-later (≤2.3.4 MIT) | 3D globe, terrain, camera flights driven by an AI | Server package `mcp-for-blender` 2.7.0 installed in isolated venv, `--help` tested. Blender app itself NOT installed — owed before real 3D work. Socket has no auth: local only. |
| 2 | RemBG | github.com/danielgatis/rembg | MIT | Background removal for source-media inset cutouts, thumbnails | `rembg[cpu,cli]` 2.0.97 installed in venv, CLI `--help` tested; u2net model (~170 MB) downloads on first real use only. |
| 3 | EffectCraft | github.com/storytold/effectcraft | MIT OR Apache-2.0 | Motion graphics / compositing, titles, effects | Documented only: alpha, Rust 1.95+ build or release binary; not production-recommended by its own README yet. |
| 4 | TasteSkill (Taste Skill) | github.com/Leonxlnx/taste-skill | MIT | Design taste for title cards, thumbnails, HTML map pages | Documented/routed via skill; web-design skill, not a video renderer. Install per-job, pinned. |
| 5 | Hallmark | github.com/Nutlope/hallmark | MIT | Anti-AI-look design audit for pages/cards | Documented/routed via skill; design skill, does not erase video artefacts by itself. |
| 6 | Real-ESRGAN | github.com/xinntao/Real-ESRGAN | BSD-3-Clause | Upscale low-res source clips/frames | Documented + wrapper plan only: PyTorch + model weights are heavy/GPU; download per job. |
| 7 | FFmpeg | ffmpeg.org | LGPL-2.1+ / GPL depending on build | Encode, concat, captions burn-in, audio, final MP4 | Installed (system FFmpeg 9.1), tested rendering a sample MP4. |
| 8 | PyCaps | github.com/francozanardi/pycaps | MIT (engine; separate app AGPL-3.0) | Animated CSS-styled word captions for Shorts/Reels | Documented only: alpha, not on PyPI, needs Whisper + Playwright; install pinned from GitHub per job. Captions stay above bottom 15% control zone. |
| 9 | GL Transitions | github.com/gl-transitions/gl-transitions | MIT | GLSL scene transitions between map scenes | Documented/routed; shader collection, use via FFmpeg gl-transition filter or WebGL renderer per job. |
| 10 | Depth-Anything (V2) | github.com/DepthAnything/Depth-Anything-V2 | Apache-2.0 (code; some weights CC-BY-NC — check per model) | Depth maps for 2.5D parallax map/inset moves | Documented + wrapper plan only: torch + weights heavy; verify weight licence before commercial use. |
| 11 | PySceneDetect | github.com/Breakthrough/PySceneDetect | BSD-3-Clause | Scene-cut detection in source/reference footage | Installed `scenedetect` 0.7.4 in venv, tested: detected cut at 00:00:01.000 in sample. |
| 12 | MoneyPrinterTurbo | github.com/harry0703/MoneyPrinterTurbo | MIT | Topic-to-short-video automation reference | Documented only: needs LLM/stock API keys (owner's, secure entry) and heavy deps; patterns only, output must pass originality/QA gates — never mass template uploads. |
| 13 | Animated Map | Capability, not one repo: candidates github.com/bouclem/OpenAnimateMyMaps (MIT), mapcast (MIT) | MIT (candidates) | Route draw, region highlight, globe dive, camera flight | This repo's own engine (`engine/generate_demo.py`) is the installed route; candidates documented, not vendored. Map imagery licence rules in docs/licences-and-credits.md still apply. |

## Routing rules

- Captions → PyCaps (or FFmpeg subtitles); cutouts → RemBG; upscale →
  Real-ESRGAN; transitions → GL Transitions; depth/parallax →
  Depth-Anything; scene cuts → PySceneDetect; 3D → Blender MCP;
  compositing → EffectCraft; design taste/audit → TasteSkill/Hallmark;
  encode/final → FFmpeg; animated map → this repo's engine first.
- Source-media-in-map rule, licence logging and QA BLOCK gate apply to
  every tool's output. AI disclosure and made-for-kids answers stay the
  channel owner's.
- Keywords: map animation automation, animated map video generator,
  AI video tools, Blender MCP, rembg background removal, Real-ESRGAN
  upscale, PyCaps animated captions, GL transitions, Depth Anything,
  PySceneDetect, FFmpeg video pipeline.
