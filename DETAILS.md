# 🗺️ Map Animation Automation — AI Map Video Skills

**Original animated map videos with any AI assistant: geography, history,
animal migration and journey stories — 23 skills, 13 core agents + 10
YouTube specialist roles.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/tooljethub/map-animation-automation)](https://github.com/tooljethub/map-animation-automation)
[![Stars](https://img.shields.io/github/stars/tooljethub/map-animation-automation)](https://github.com/tooljethub/map-animation-automation)

## 📦 Available on
- **GitHub:** https://github.com/tooljethub/map-animation-automation
- **Website:** https://tooljethub.com
- **Demo:** runnable generator in `engine/` (storyboard JSON → animated HTML map)

## ⚡ One-click / one-line install (honest)
This is a Markdown skill pack, not a native plugin. Fastest start:

```bash
git clone https://github.com/tooljethub/map-animation-automation.git
cd map-animation-automation
python3 engine/generate_demo.py examples/storyboard.example.json --out out/demo
```

Then point your AI (Muse, ChatGPT/Codex, Claude Code, Gemini CLI, Cursor,
Copilot, Windsurf) at `AGENTS.md` / `CLAUDE.md` / `GEMINI.md` and ask for
one skill by name. Only the needed role runs.

## ✨ Features
- Live research + popular-video pattern study (patterns only, never copying)
- Fact-check + licensed source-media with credit log (strict inset rule)
- Script, storyboard, map camera, routes, labels
- Code animation route for AIs that cannot generate video (HTML/SVG/Python + FFmpeg)
- Voice, captions, thumbnail, title/tags/description, chapters, pinned comment
- YouTube setup/upload checklist (owner-only steps marked)
- QA, licence, reused-content and AI-disclosure gates

## 📖 What you get
| Part | Count | Where |
|---|---|---|
| Skills | 23 | `skills/` |
| Core agents | 13 | `docs/agents-and-subagents.md` |
| YouTube roles | 10 | `skills/yt-*` |
| Demo engine | 1 | `engine/generate_demo.py` |
| Tests | pytest | `tests/` |

## 💻 Basic example
```bash
python3 engine/generate_demo.py examples/storyboard.example.json --out out/demo
# open out/demo/index.html and read out/demo/metadata.md
python3 -m pytest tests -q
```

## 🔗 Related repositories
SEO/AEO skills, calculator widgets and 205+ free calculators at
https://tooljethub.com — see profile https://github.com/tooljethub

## ❓ FAQ
**Guaranteed views/monetisation?** No. Original, disclosed content required;
YouTube decides. **Uploads automatically?** No, owner approves publish.

## 🤝 Contributing / 💬 Support
Issues and PRs welcome on GitHub. Licence: MIT for own code/docs;
third-party media keeps its own licence (`docs/licences-and-credits.md`).
