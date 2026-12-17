# Puts the team's name on our copy of a breakdown report, in place of the breakdown tool's branding.
# usage: tools/py tools/rebrand_report.py <report.html> [...]
# Changes tab title, header logo (no outside link), background wordmark, footers and the print footer.
# Never touches the breakdown tool itself; its LICENSE/NOTICE stay intact (credit is in this repo's NOTICE).
import re,sys,os,html
here=os.path.dirname(os.path.abspath(__file__))
m=re.search(r'^report_brand:\s*"?([^"#\n]+?)"?\s*(#.*)?$',open(os.path.join(here,"..","settings.yaml"),encoding="utf-8").read(),re.M)
B=(m.group(1).strip() if m else "Report")
U=B.upper().replace(" ","%20")
GH=r"https?://github\.com/JuneYaooo/rea-video[^'\"]*"
for f in sys.argv[1:]:
    t=open(f,encoding="utf-8").read(); n0=len(re.findall(r"(?i)rea.?video",t))
    t=re.sub(r"<a class='logo' href='[^']*'>(<i></i>)?REA-VIDEO</a>",lambda x:f"<span class='logo'>{x.group(1) or ''}{html.escape(B)}</span>",t)
    t=re.sub(rf"<a[^>]*href=['\"]{GH}['\"][^>]*>.*?</a>","",t,flags=re.S)
    t=t.replace("%3EREA-VIDEO%3C/text%3E",f"%3E{U}%3C/text%3E").replace("%3Egithub.com/JuneYaooo/rea-video%3C/text%3E","%3E%3C/text%3E")
    t=re.sub(r'content:"REA-VIDEO[^"]*"',f'content:"{B}"',t)
    t=t.replace("<b>REA-VIDEO</b> · Part one only + our side-by-side",f"<b>{html.escape(B)}</b> · Reference breakdown + side by side")
    t=t.replace("REA-VIDEO",B)
    t=re.sub(r"github\.com/JuneYaooo/rea-video","",t)
    t=re.sub(r"(?i)\brea-video\b","the breakdown tool",t)
    open(f,"w",encoding="utf-8").write(t)
    print(f"{os.path.basename(f)}: {n0} tool mentions -> {len(re.findall(r'(?i)rea.?video',t))}; brand '{B}'")
