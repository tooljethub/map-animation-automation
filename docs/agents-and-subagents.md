# Agents and Subagents — Exact Roster

**13 agents total: 1 orchestrator + 12 specialist subagents. 13 skills.**
Only the needed role runs at a time. One writer on shared files. Handoff = named artifact + done/owed/blocked.

| # | Agent | Role |
|---|---|---|
| 1 | Orchestrator | Routes work, one writer at a time, approval gates, final report |
| 2 | Live Research and Popular Video Study Agent | Search current YouTube/web sources, study popular map/geography/history/animal formats, record patterns only (hook, pacing, map moves, payoff), never copy script, footage, thumbnail or title wording. |
| 3 | Fact Check and Source Media Agent | Verify every claim with primary/reliable sources; find licensed picture/short clip for every mentioned animal, bird, person, place, object or event; log licence, credit, URL and date checked. |
| 4 | Script and Story Agent | Write original narration: one question, hook in first 5 seconds, rising route, payoff, closing question. Numbers must match storyboard, captions, thumbnail and metadata. |
| 5 | Storyboard and Map Camera Agent | Scene list with timing, coordinates, zoom, route draw, labels, safe zones, caption zone and source-media inset slot for every mention. |
| 6 | Source Media Inset on Map Agent | STRICT: whatever is mentioned (animal, bird, history, human, general knowledge, anything) shows its licensed source picture or short clip inside/on the map at that moment, with credit. Fallback labelled illustration only when no licensed source exists; never fake a source. |
| 7 | Coding Animation and Render Agent | For AIs without video generation: build animation in HTML/CSS/JS/SVG/Canvas or Python, render frames/video with FFmpeg where available, deliver HTML preview + render commands + metadata file. |
| 8 | Voice, Captions and Sound Agent | Natural voice, English captions word-timed, licensed music/SFX only, loudness check, captions above bottom control zone, no silent video. |
| 9 | Thumbnail, Title, Tags and Description Agent | Unique thumbnail text, keyword title, description with chapters/credits/sources, tags, hashtags, pinned comment. No copied competitor wording, no false claims. |
| 10 | YouTube Channel Setup and Upload Agent | Niche channel name/handle/about/keywords/banner/logo, upload defaults, category, language, captions, playlists, end screens, cards, community, pinned comment, AI disclosure, made-for-kids answer. Owner-only login steps marked. |
| 11 | QA, Policy and Licence Gate Agent | Check facts, licences, credits, duplicates, numbers, captions, sound, safe zones, reused/inauthentic content risk, AI disclosure. BLOCK on wrong figure, unlicensed media or fake source. |
| 12 | Repository SEO AEO GEO Agent | README keyword title, FAQ, llms.txt, topics, About description, honest capabilities, natural links. No fake stars/stats, no viral or income guarantee. |
| 13 | Niche and Topic Planning Agent | Pick one sustainable niche/format, topic bank, duplicate check, series/playlists, one question per video, weekly plan the owner can sustain. |

## Skills catalogue (12)
| # | Skill | Title |
|---|---|---|
| 1 | `research-popular-videos` | Live Research and Popular Video Study |
| 2 | `fact-check-source-media` | Fact Check and Source Media |
| 3 | `script-story` | Script and Story |
| 4 | `storyboard-map-camera` | Storyboard and Map Camera |
| 5 | `source-media-inset` | Source Media Inset on Map |
| 6 | `coding-animation-render` | Coding Animation and Render |
| 7 | `voice-captions-sound` | Voice, Captions and Sound |
| 8 | `thumbnail-metadata` | Thumbnail, Title, Tags and Description |
| 9 | `youtube-channel-setup-upload` | YouTube Channel Setup and Upload |
| 10 | `qa-policy-licence` | QA, Policy and Licence Gate |
| 11 | `repo-seo-aeo-geo` | Repository SEO AEO GEO |
| 12 | `niche-topic-planning` | Niche and Topic Planning |

## Flow and approval gates
Research -> niche/topic (owner approves topic) -> fact-check/source media -> script -> storyboard/camera -> source-media inset -> coding animation/render -> voice/captions/sound -> thumbnail/metadata -> QA/policy/licence (BLOCK gate) -> demo (owner approval) -> final -> YouTube setup/upload checklist (owner signs in/publishes) -> report.
Full-power option: owner asks "full power" -> orchestrator shows all 13 agents/13 skills menu -> owner picks one role or full pipeline.

## YouTube agent additions (2026-12-30)

| Agent | Role | Skill |
|---|---|---|
| Script and Hooks Agent | Original script, five scored hooks from 21 formulas | `yt-script-hooks` |
| Title/Thumbnail Pairing Agent | Title+thumbnail linted as one pairing | `yt-title-thumbnail` |
| Edit Decision Agent | Transcript to timecoded edit decision list | `yt-edit-decision-list` |
| Comment Analysis Agent | Comment triage, reply drafts only, never auto-post | `yt-comment-analysis` |
| Weekly Calendar Agent | Sustainable 7-day plan | `yt-weekly-calendar` |
| Own-Clips Agent | Shorts from our own longs; permission proof for any third-party footage | `yt-own-clips` |
| Virality Pattern Agent | Niche patterns vs channel median, original scripts only | `yt-virality-pattern` |
| Idea Research Agent | Scored topic bank, duplicate-checked | `yt-idea-research` |
| Description/Tags SEO Agent | Description, chapters, tags, pinned comment | `yt-description-tags-seo` |
| Flop Doctor Agent | Diagnose underperforming video, one fix, dated retest | `yt-flop-doctor` |
