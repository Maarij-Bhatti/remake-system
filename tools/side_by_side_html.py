# Add or refresh one side-by-side section in "report - part one + side by side.html".
# usage (in the breakdown folder): python -I side_by_side_html.py <section.json>
# section.json: {"id":"sbs-hook1","title":"Hook 1 · first 25 s","intro":"...","cut":"<our cut.mp4 or empty>",
#   "rows":[{"n":1,"ref_tc":"0:00.0–1.6","ours_tc":"0:00.0–1.6","ref_img":"ref.mp4@0.8 or path.jpg","ours_img":"cut.mp4@0.8 or path.jpg or empty",
#            "status":"done|frame|todo","ref":"what the reference shows","ours":"what ours shows","line":"SPEAKER: line","note":"QC note"}]}
# Images are written to side-by-side/<id>-ref<n>.jpg and <id>-ours<n>.jpg. Running it again replaces the section with the same id.
import sys,json,html,subprocess,os,shutil,re
S=json.load(open(sys.argv[1])); os.makedirs("side-by-side",exist_ok=True); R="report - part one + side by side.html"
def grab(src,dst):
    if not src: return False
    if "@" in src and not os.path.exists(src):
        f,t=src.rsplit("@",1); subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",t,"-i",f,"-frames:v","1","-vf","scale=360:-2","-q:v","4",dst],check=True)
    else: subprocess.run(["ffmpeg","-loglevel","error","-y","-i",src,"-vf","scale=360:-2","-q:v","4",dst],check=True)
    return True
LAB={"done":("In the cut","#2ea05a"),"frame":("Start frame ready · clip to make","#dc961e"),"todo":("To make","#c83c3c")}
CSS="""<style>.sbsgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:18px;margin:16px 0}.sbscell{background:#1b1b1b;border-radius:10px;padding:10px;color:#ddd;font-size:13px}.sbspair{display:grid;grid-template-columns:1fr 1fr;gap:6px}.sbspair img,.sbsblank{width:100%;aspect-ratio:9/16;object-fit:cover;border-radius:6px}.sbsblank{display:flex;align-items:center;justify-content:center;background:#333;font-weight:600}.sbstag{display:inline-block;padding:2px 8px;border-radius:10px;color:#fff;font-size:12px;margin:6px 0}.sbscell b{color:#fff}.sbscap{font-size:11px;color:#999;margin-top:2px}.sbsnote{color:#f0b54a;margin-top:4px}</style>"""
cells=[]; sid=S["id"]
for r in S["rows"]:
    n=r["n"]; lab,col=LAB[r.get("status","todo")]; rp=f"side-by-side/{sid}-ref{n}.jpg"; op=f"side-by-side/{sid}-ours{n}.jpg"
    grab(r["ref_img"],rp); has=grab(r.get("ours_img"),op)
    right=f"<img src='{op}'>" if has else f"<div class='sbsblank' style='border:3px solid {col};color:{col}'>TO MAKE</div>"
    nt=f"<div class='sbsnote'>⚠ {html.escape(r['note'])}</div>" if r.get("note") else ""
    cells.append(f"<div class='sbscell'><b>#{n} · ref {r['ref_tc']} · ours {r.get('ours_tc','—')}</b><div class='sbspair'><div><img src='{rp}'><div class='sbscap'>Reference</div></div><div>{right}<div class='sbscap'>Ours</div></div></div>"
                 f"<span class='sbstag' style='background:{col}'>{lab}</span><div><b>Ref:</b> {html.escape(r.get('ref',''))}</div><div><b>Ours:</b> {html.escape(r.get('ours',''))}</div><div><b>Line:</b> {html.escape(r.get('line',''))}</div>{nt}</div>")
sec=(f"<section id='{sid}'><h2>{html.escape(S['title'])}</h2><p>{html.escape(S.get('intro',''))}"+(f" File: <code>{html.escape(S['cut'])}</code>" if S.get("cut") else "")+f"</p><div class='sbsgrid'>{''.join(cells)}</div></section>")
t=open(R,encoding="utf-8").read()
t=re.sub(rf"<section id='{re.escape(sid)}'>.*?</section>","",t,flags=re.S)
if ".sbsgrid{" not in t: sec=CSS+"<div class='part'><span>Part two</span><h1>Our remake vs the reference</h1></div><a id='sbs'></a>"+sec
k="<footer class='credit'>"; t=t.replace(k,sec+k,1)
open(R,"w",encoding="utf-8").write(t); print("ok",len(cells),"cells")
subprocess.run([sys.executable,"-I",os.path.join(os.path.dirname(os.path.abspath(__file__)),"rebrand_report.py"),R],check=True)
