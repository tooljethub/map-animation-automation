import json, pathlib, subprocess, sys, tempfile
root=pathlib.Path(__file__).resolve().parents[1]
def run(sb):
    with tempfile.TemporaryDirectory() as d:
        p=pathlib.Path(d)/"sb.json"; p.write_text(json.dumps(sb))
        return subprocess.run([sys.executable,str(root/"engine/generate_demo.py"),str(p),"--out",d+"/out"],capture_output=True,text=True), d
sb=json.loads((root/"examples/storyboard.example.json").read_text())
r,_=run(sb); assert r.returncode==0, r.stdout+r.stderr
bad=json.loads(json.dumps(sb)); del bad["scenes"][0]["mentions"][0]["source_media"]
r,_=run(bad); assert r.returncode==2 and "strict" in r.stdout
print("TESTS PASS 2/2: demo builds with insets+metadata; missing source-media blocked")
