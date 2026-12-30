---
name: yt-comment-analysis
description: YouTube Comment Analysis and Reply Drafts for Map Animation Automation. Triage comments into questions, praise, criticism, spam; draft replies in channel voice for owner approval. NEVER auto-post; owner sends.
---

# YouTube Comment Analysis and Reply Drafts

## When to run
Only when the current step needs this role. The orchestrator routes; do not run all skills at once unless the owner asks for full power.

## Inputs
Topic/channel data, prior artifacts, `AI-RULES.md`, `docs/youtube-agent-skills-2026-12-30.md`.

## Method
Triage comments into questions, praise, criticism, spam; draft replies in channel voice for owner approval. NEVER auto-post; owner sends.

## Strict checks
- Original material only; patterns studied, wording never copied.
- Facts/numbers consistent across script, captions, thumbnail, metadata.
- Nothing published/posted by the skill; owner approves and publishes.
- Output artifact named, dated and handed to the next agent; blockers reported plainly.

## Output
A concrete artifact (file/report/checklist) plus done/owed/blocked note for the orchestrator.
