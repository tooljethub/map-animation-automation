# Non-Video AI Coding Route

For AIs that cannot generate video: build the animation in code.
1. Storyboard JSON (scenes, route, mentions + source-media insets).
2. `python3 engine/generate_demo.py storyboard.json --out out/demo` -> animated HTML map page (SVG route draw, markers, labels, inset picture/clip slots with credits, caption line, play timeline) + `metadata.md` (title, description, chapters, tags, hashtags, thumbnail text, pinned comment, credits).
3. Voice/captions added by owner/tool of choice; render by screen capture, headless-browser frames, or Python frames + FFmpeg (`ffmpeg -framerate 30 -i frame_%05d.png -i voice.wav -c:v libx264 -pix_fmt yuv420p -c:a aac out.mp4`) where FFmpeg exists.
4. Never claim MP4 exists until the file is produced and checked (duration, sound, captions, inset credits).
