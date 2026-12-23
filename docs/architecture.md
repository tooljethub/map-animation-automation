# Architecture

Storyboard JSON is the single source of truth: scenes[] with narration, map centre/zoom, route points, labels, mentions[] each with source_media {type: picture|clip|illustration, src, credit, licence, source_url} or fallback_reason.
Pipeline: research -> script -> storyboard JSON -> demo generator (HTML animated map + inset slots + metadata.md) -> voice/captions -> render (browser capture or FFmpeg frames) -> QA -> owner demo approval -> final + upload pack.
Engine: `engine/generate_demo.py` (Python stdlib only, no keys, no network).
