# Cinematic 3D Scene — Seven Rendering Terms (added 2026-12-29)

Source checked: ai.sikho.daily reel (28 Dec 2026) showing a Three.js 9:16
cinematic car scene built by naming seven rendering techniques instead of
asking for "realistic". Recorded here in our own words for our video work.
Only use models/assets whose licence allows it, with credit where required
(the reel's car model was CC BY 4.0 with attribution).

## The seven terms, and what each one fixes

1. **PBR materials** — physically based surfaces (metal paint, glass, rubber)
   so objects stop looking like plastic.
2. **Soft shadows** — diffused shadow edges so objects sit grounded on the
   floor instead of floating.
3. **HDRI lighting** — environment light/reflections from a real place, so
   highlights and reflections look natural.
4. **Planar reflection** — mirror-like reflection on flat surfaces (wet road,
   water, polished floor).
5. **Volumetric fog** — depth haze so foreground and background separate.
6. **Particle system** — rain, splashes, dust, sparks, snow for motion and
   atmosphere.
7. **Colour grading** — a film look (for example teal-orange) applied as the
   final pass, consistent across the whole video.

## How to use it in our videos

- Write the scene prompt with the terms that fit the shot; do not write
  "make it realistic" and hope.
- Add one term at a time and compare renders — keep only what visibly helps,
  watch render time and file size.
- Fits: cinematic build-transformation Shorts, ChronoPOV map scenes with
  weather/depth, product-style tool intros. Keep captions in the safe zone
  and the bottom strip dark as per the locked video rules.
- Credit every third-party model/texture/HDRI per its licence in the
  description and in `docs/licences-and-credits.md`.

## Ten-word movie-look order (added 2026-12-29, Ultra-skills reel checked)

Same lesson, wider list, applied one upgrade at a time in this order:

1. **Noise displacement** — smooth blocks break into rough natural surfaces.
2. **Procedural modeling** — generated detail (walls, windows, railings, lamp)
   instead of plain boxes.
3. **Instanced foliage** — grass/trees spread in varied sizes, cheap to render.
4. **PBR materials** — real paint/metal/glass response to light.
5. **Shadow mapping** — long directional shadows that ground the scene.
6. **Water shader** — moving water with foam at edges, not flat blue.
7. **Volumetric light** — visible sunbeams through mist.
8. **Emissive** — glowing sources (lamp, windows) that light their surroundings.
9. **Particle systems** — spray, dust, fireflies, rain.
10. **Bloom + colour grading** — final film pass.

Rule stays: name the exact upgrade, add one at a time, compare, keep only
what visibly helps. Do not comment keyword bait or install third-party
skills blindly; implement in our own engine.

## Twelve game-dev terms (added 2026-12-30, Techzminister reel checked)

Same principle in game/sports scenes — name the technique, not "realistic":
grass instancing, anisotropic shading, contact shadows, motion matching,
foot locking, inverse kinematics, motion warping, impulse physics,
Magnus effect (ball curve), predictive goalkeeping, cloth simulation,
broadcast camera. Use where a scene has characters, physics or sport;
add one at a time and compare.
