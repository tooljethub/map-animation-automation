# YouTube Agent Skills — Our Own Equivalent (added 2026-12-30)

Source checked: `Jakeschincariol/youtube-agent-skill` — 12,445 stars,
3,217 forks, MIT licence (Copyright 2026 Jake Schincariol), eleven Claude
skills (yt-script, yt-package, yt-edit, yt-comment, yt-plan, yt-viral,
yt-retention, yt-shorts, yt-seo, yt-chapters, yt-audit) plus six dependency-
free Python tools. Install is git clone + copy `skills/yt-*` into
`~/.claude/skills/`, or plugin marketplace. Not installed here: it targets
Claude Code, and we build our own equivalent in this repo instead. MIT would
allow reuse with the copyright/permission notice kept; no code was copied.

## Our seven skills (skills/ folder, same format as existing skills)

1. `yt-script-hooks` — original script, five hooks from 21 original hook
   formulas, scored (clarity, stakes, curiosity, specificity, payoff).
2. `yt-title-thumbnail` — title+thumbnail linted as one pairing.
3. `yt-edit-decision-list` — transcript to timecoded edit list.
4. `yt-comment-analysis` — comment triage + reply DRAFTS; never auto-post.
5. `yt-weekly-calendar` — sustainable 7-day plan (anchor, cheap, 3 Shorts).
6. `yt-own-clips` — Shorts from OUR OWN longs only; third-party footage
   only with written permission/licence proof logged.
7. `yt-virality-pattern` — niche patterns ranked vs channel median;
   patterns only, original scripts, no copied wording, no viral guarantee.

## Agent / subagent roles added to the roster

See `docs/agents-and-subagents.md` additions: Script & Hooks Agent,
Title/Thumbnail Pairing Agent, Edit Decision Agent, Comment Analysis Agent
(drafts only), Weekly Calendar Agent, Own-Clips Agent, Virality Pattern
Agent. Orchestrator routes one role at a time; QA/policy gate still blocks.

## Gaps vs source, honestly

- No Python scoring tools yet (hook score, title lint, dead-air, retention
  reader) — skills are method docs; tools are owed work.
- Retention-export reader, chapters validator, SEO and full-channel audit
  skills not yet added; existing thumbnail-metadata and research skills
  partly cover them.
- Nothing publishes automatically; owner approves and uploads.

## Seven AI employees update (2026-12-31)

A public reel described seven YouTube "AI employee" roles (ideas, titles,
scripts, thumbnail plan, description/tags SEO, Shorts clips, Flop Doctor)
behind a comment-TEAM DM funnel; no repository was named and nothing was
cloned or copied. Our own equivalent, mapped to skills in this repo:

1. Idea Researcher — `yt-idea-research` (new) + `niche-topic-planning`
2. Title Writer — `yt-title-thumbnail`
3. Script Writer — `yt-script-hooks` + `script-story`
4. Thumbnail Planner — `yt-title-thumbnail` + `thumbnail-metadata`
5. Description & Tags SEO — `yt-description-tags-seo` (new)
6. Shorts Clipper — `yt-own-clips`
7. Flop Doctor — `yt-flop-doctor` (new): impressions/CTR/retention
   diagnosis vs channel median, one fix, dated retest

Routing stays need-only; "full power" runs 1→7 with owner gates. Skills
are plain Markdown and work in Muse, Claude Code, Gemini CLI,
Antigravity and similar AI tools. Total skills in this repo: 23.
