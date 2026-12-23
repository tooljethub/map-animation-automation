#!/usr/bin/env python3
"""Storyboard JSON -> animated HTML map page with source-media insets + metadata.md.
Stdlib only, no network, no keys. Strict rule: every mention needs source_media or fallback_reason."""
import argparse, html, json, pathlib, sys

def validate(sb):
    errs=[]
    if not sb.get("title"): errs.append("title required")
    scenes=sb.get("scenes") or []
    if not scenes: errs.append("scenes required")
    for s in scenes:
        for m in s.get("mentions",[]):
            sm=m.get("source_media") or {}
            if not sm and not m.get("fallback_reason"):
                errs.append(f"scene {s.get('id')}: mention '{m.get('name')}' has no source_media inset or fallback_reason (strict rule)")
            if sm and not sm.get("credit"):
                errs.append(f"scene {s.get('id')}: mention '{m.get('name')}' inset missing credit")
    return errs

def esc(x): return html.escape(str(x or ""), quote=True)

def build(sb):
    scenes=sb["scenes"]; total=sum(float(s.get("duration",5)) for s in scenes)
    pts=[]; 
    for s in scenes: pts += s.get("route",[])
    path="M "+" L ".join(f"{x*8},{y*5}" for x,y in pts) if pts else ""
    cards=""
    for i,s in enumerate(scenes):
        insets=""
        for m in s.get("mentions",[]):
            sm=m.get("source_media") or {}
            media=""
            if sm.get("src") and sm.get("type")=="clip":
                media=f'<video src="{esc(sm["src"])}" autoplay muted loop playsinline></video>'
            elif sm.get("src"):
                media=f'<img src="{esc(sm["src"])}" alt="{esc(m.get("name"))} source picture">'
            else:
                media=f'<div class="slot">{esc(sm.get("type","illustration").title())} slot: {esc(m.get("name"))}<br><small>{esc(m.get("fallback_reason","Licensed source to be added before final"))}</small></div>'
            insets+=f'<figure class="inset">{media}<figcaption>{esc(m.get("name"))} — {esc(sm.get("credit","Illustration"))}</figcaption></figure>'
        cards+=f'<section class="scene" data-start="{s.get("start",0)}" data-duration="{s.get("duration",5)}"><h2>{esc(s.get("map",{}).get("label",""))}</h2><p class="cap">{esc(s.get("narration",""))}</p>{insets}</section>'
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(sb['title'])} — Map Animation Demo</title><style>
body{{font-family:system-ui;margin:0;background:#0b1d33;color:#fff}}main{{max-width:900px;margin:auto;padding:20px}}
.map{{background:linear-gradient(#123a63,#0d2a4a);border-radius:16px;padding:10px}}svg{{width:100%;height:auto}}
.scene{{display:none;background:#102a47;border-radius:14px;padding:16px;margin:14px 0}}.scene.on{{display:block}}
.inset{{float:right;width:32%;min-width:180px;margin:0 0 10px 14px;background:#fff;color:#111;border-radius:12px;overflow:hidden}}
.inset img,.inset video{{width:100%;display:block}}.slot{{padding:28px 12px;background:#dbeafe;text-align:center}}
figcaption{{font-size:12px;padding:6px 8px}}.cap{{font-size:20px;line-height:1.45}}button{{font-size:17px;padding:10px 18px;border-radius:10px;border:0}}
</style></head><body><main><h1>{esc(sb['title'])}</h1>
<div class="map"><svg viewBox="0 0 800 500" role="img" aria-label="Animated map route">
<rect width="800" height="500" fill="#16406e"/><path d="{path}" fill="none" stroke="#ffd166" stroke-width="6" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"><animate attributeName="stroke-dashoffset" from="1400" to="0" dur="{total}s" fill="freeze"/></path>
{''.join(f'<circle cx="{x*8}" cy="{y*5}" r="9" fill="#fff"/><text x="{x*8+14}" y="{y*5}" fill="#fff" font-size="20">{esc(s.get("map",{}).get("label",""))}</text>' for s in scenes for x,y in [s.get("route",[[50,50]])[-1]])}
</svg></div><p><button onclick="play()">Play demo</button></p>{cards}
<script>function play(){{document.querySelectorAll('.scene').forEach(s=>{{let st=+s.dataset.start*1000,d=+s.dataset.duration*1000;setTimeout(()=>s.classList.add('on'),st);setTimeout(()=>s.classList.remove('on'),st+d)}})}}play();</script>
</main></body></html>"""

def metadata(sb):
    chapters="\n".join(f"{int(s.get('start',0))//60:02d}:{int(s.get('start',0))%60:02d} {s.get('map',{}).get('label','Scene')}" for s in sb["scenes"])
    credits="\n".join(f"- {m.get('name')}: {(m.get('source_media') or {}).get('credit','Illustration fallback')} {(m.get('source_media') or {}).get('source_url','')}" for s in sb["scenes"] for m in s.get("mentions",[]))
    return f"""# {sb['title']}

## Description
{sb.get('description','')}

Chapters:
{chapters}

Sources and credits:
{credits}

{' '.join(sb.get('hashtags',[]))}

## Tags
{', '.join(sb.get('tags',[]))}

## Thumbnail text
{sb.get('thumbnail_text','')}

## Pinned comment
{sb.get('pinned_comment','')}
"""

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("storyboard"); ap.add_argument("--out",default="out/demo"); a=ap.parse_args()
    sb=json.loads(pathlib.Path(a.storyboard).read_text())
    errs=validate(sb)
    if errs:
        print("BLOCKED (strict source-media rule):"); [print("-",e) for e in errs]; return 2
    out=pathlib.Path(a.out); out.mkdir(parents=True,exist_ok=True)
    (out/"index.html").write_text(build(sb)); (out/"metadata.md").write_text(metadata(sb))
    print(f"OK demo={out/'index.html'} metadata={out/'metadata.md'} scenes={len(sb['scenes'])}")
    return 0
if __name__=="__main__": sys.exit(main())
