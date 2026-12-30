---
name: yt-title-thumbnail
description: YouTube Title and Thumbnail Pairing for Map Animation Automation. Lint title+thumbnail as one pairing: no duplication, no truncation, readable at small size, unique wording, no false claims.
---

# YouTube Title and Thumbnail Pairing

## When to run
Only when the current step needs this role. The orchestrator routes; do not run all skills at once unless the owner asks for full power.

## Inputs
Topic/channel data, prior artifacts, `AI-RULES.md`, `docs/youtube-agent-skills-2026-12-30.md`.

## Method
Lint title+thumbnail as one pairing: no duplication, no truncation, readable at small size, unique wording, no false claims.

## Strict checks
- Original material only; patterns studied, wording never copied.
- Facts/numbers consistent across script, captions, thumbnail, metadata.
- Nothing published/posted by the skill; owner approves and publishes.
- Output artifact named, dated and handed to the next agent; blockers reported plainly.

## Output
A concrete artifact (file/report/checklist) plus done/owed/blocked note for the orchestrator.
