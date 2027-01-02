# Map Animation Automation — AI Map Video Generator, Animated Geography, History and Animal Migration Videos

![Demo](assets/demo.svg)

**Try it in 60 seconds:** python3 engine/generate_demo.py examples/storyboard.example.json --out out/demo

**Who is this for:** anyone who wants a free, practical tool. **What you get:** ready files, worked examples and clear steps. **What it does NOT do:** it does not guarantee ranking, views or income.

**FAQ:** Free? Yes. Sign-up? No. Licence? See LICENSE in this repo.

**Map Animation Automation** is an open-source AI-agent system for making original animated map videos: geography explainers, history on a map, animal and bird migration, human journeys and general-knowledge map stories. It works with AI coding assistants through plain Markdown rules and skills, and includes a runnable demo generator that turns a storyboard JSON into an animated HTML map page with source-media insets plus a ready title, tags and description file.

> Honest scope: this repository gives any AI the rules, skills, agent roster, storyboard format, coding-animation route and YouTube setup checklists. It does not itself host a video-generation model, guarantee views, ranking, monetisation or income, or replace the channel owner's YouTube login and final approval.

## The strict source-media rule

Whatever the narration mentions — an animal, a bird, a historical event, a human, a place, an object, any general-knowledge fact — its **licensed source picture or short clip keeps showing inside/on the map** at that moment, in a safe-zone inset with a visible credit. If no licensed source exists, a clearly labelled original illustration is used and the gap is logged. A fake or mislabelled source is a blocking defect. Full rule: [docs/source-media-in-map-rule.md](docs/source-media-in-map-rule.md).

## What it can do

- Live research and popular-video study (patterns only, never copying).
- Fact-checking, licensed source-media hunting and credit logging.
- Original script, storyboard, map camera moves, routes and labels.
- Coding animation for AIs that cannot generate video: HTML/CSS/JS/SVG/Canvas or Python, with FFmpeg render route.
- Voice, captions, sound, thumbnail text, title, tags, description, chapters, pinned comment.
- YouTube niche channel setup and upload settings checklist (owner-only steps marked).
- QA, licence, reused/inauthentic-content and AI-disclosure gates.
- Repository SEO/AEO/GEO so the project is findable in search and AI answers.

## Quick start (demo generator)

```bash
python3 engine/generate_demo.py examples/storyboard.example.json --out out/demo
# open out/demo/index.html  +  read out/demo/metadata.md
python3 -m pytest tests -q   # or: python3 tests/test_generate_demo.py
```

## Agents and skills

**13 core agents (1 orchestrator + 12 specialists) plus 10 YouTube specialist roles. 23 skills** in [`skills/`](skills/). Only the role needed for the current step runs; ask for the full-power menu to see every capability. Roster: [docs/agents-and-subagents.md](docs/agents-and-subagents.md).

## Works with which AIs?

Muse, ChatGPT / Codex, Claude / Claude Code, Gemini / Gemini CLI, Antigravity, Cursor, GitHub Copilot, Windsurf, Manus and any assistant that can read Markdown and run code. Entry files: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules/`, `.github/muse-instructions.md`. This is honest Markdown/code compatibility — not a native plugin inside each product. Matrix: [docs/all-ai-compatibility.md](docs/all-ai-compatibility.md).

## FAQ

**Can an AI that cannot make video still use this?** Yes. It builds the animation in code (HTML/SVG/Canvas/Python), renders with FFmpeg where available, and delivers a title/tags/description file. See [docs/non-video-ai-coding-route.md](docs/non-video-ai-coding-route.md).

**Where do animal/bird/history pictures come from?** Licensed sources only (public domain, Creative Commons, NASA, Wikimedia Commons, Openverse, Pexels/Pixabay licence-checked), logged with credit. Never Google Maps/Earth screenshots, never another channel's footage.

**Does it upload to YouTube automatically?** No. It prepares everything and lists exact Studio settings; the owner signs in, answers made-for-kids and AI-disclosure questions, and approves publish.

**Is monetisation guaranteed?** No. Original, non-template, properly disclosed content is required; YouTube decides.

## Licence

MIT for this repository's own code and docs ([LICENSE](LICENSE)). Third-party media, map data and music keep their own licences — see [docs/licences-and-credits.md](docs/licences-and-credits.md).

## Video tools stack (13 tools)

Blender MCP, RemBG, EffectCraft, TasteSkill, Hallmark, Real-ESRGAN, FFmpeg, PyCaps, GL Transitions, Depth-Anything, PySceneDetect, MoneyPrinterTurbo and Animated Map — verified sources, licences, pipeline roles and honest install status: [docs/video-tools-stack.md](docs/video-tools-stack.md). Only the tool needed for the current step runs.

**Which AI video tools does it use?** FFmpeg and PySceneDetect run locally today; Blender MCP server is installed (Blender app still required); heavy GPU tools (Real-ESRGAN, Depth-Anything) and alpha tools (PyCaps, EffectCraft) are documented with pinned per-job install routes, not blindly downloaded.

## All guides

- [Install guide](INSTALL.md) — clone/copy route for every AI, honest one-click note.
- [Details page](DETAILS.md) — features, counts, example and FAQ.
- [Agents and subagents](docs/agents-and-subagents.md)
- [All-AI compatibility](docs/all-ai-compatibility.md)
- [Architecture](docs/architecture.md)
- [Cinematic 3D scene — seven terms](docs/cinematic-3d-scene-seven-terms-2026-12-29.md)
- [Licences and credits](docs/licences-and-credits.md)
- [Live research and popular videos](docs/live-research-and-popular-videos.md)
- [Non-video AI coding route](docs/non-video-ai-coding-route.md)
- [Research notes (2026-12-23)](docs/research-live-2026-12-23.md)
- [SEO/AEO/GEO for this repository](docs/seo-aeo-geo.md)
- [Source media in map rule](docs/source-media-in-map-rule.md)
- [Video tools stack (13 tools)](docs/video-tools-stack.md)
- [What-if 3D Shorts skill](docs/what-if-3d-shorts-skill-2026-12-30.md)
- [YouTube agent skills](docs/youtube-agent-skills-2026-12-30.md)
- [YouTube channel setup and settings](docs/youtube-channel-setup-settings.md)

Free by [ToolJet Hub](https://tooljethub.com) — 205+ free calculators and practical tools.
