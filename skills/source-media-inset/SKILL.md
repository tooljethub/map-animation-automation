---
name: source-media-inset
description: Source Media Inset on Map for Map Animation Automation. STRICT: whatever is mentioned (animal, bird, history, human, general knowledge, anything) shows its licensed source picture or short clip inside/on the map at that moment, with credit. Fallback labelled illustration only when no licensed source exists; never fake a source.
---

# Source Media Inset on Map

## When to run
Only when the current step needs this role. The orchestrator routes; do not run all skills at once unless the owner asks for full power.

## Inputs
Topic/niche, prior artifacts (research, script, storyboard, media log), `AI-RULES.md`.

## Method
STRICT: whatever is mentioned (animal, bird, history, human, general knowledge, anything) shows its licensed source picture or short clip inside/on the map at that moment, with credit. Fallback labelled illustration only when no licensed source exists; never fake a source.

## Strict checks
- Source-media-in-map rule obeyed for every mention, with credit.
- Facts/numbers consistent; licences logged; no copied competitor material.
- Output artifact named, dated and handed to the next agent; blockers reported plainly.

## Output
A concrete artifact (file/report/checklist) plus done/owed/blocked note for the orchestrator.
