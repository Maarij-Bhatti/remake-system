# Keep rea-video's Part one only. usage (in the breakdown folder): python -I part_one_only.py
# Writes "report - part one only.md" and "report - part one + side by side.html" (side-by-side added later by side_by_side_html.py).
import re
md=open("report.md",encoding="utf-8").read(); i=md.find("# Part two")
open("report - part one only.md","w",encoding="utf-8").write(md[:i] if i>0 else md)
h=open("report.html",encoding="utf-8").read(); j=h.find("<div class='part'><span>Part two</span>")
head=h[:j] if j>0 else h.split("</main>")[0]
head=re.sub(r"<div>Part two</div>.*?(?=</nav>|<div>Appendix|$)","<div>Part two</div><a href='#sbs'>Our remake vs the reference</a>",head,count=1,flags=re.S)
open("report - part one + side by side.html","w",encoding="utf-8").write(head+"<!--SBS--><footer class='credit'><span><b>REA-VIDEO</b> · Part one only + our side-by-side</span></footer></main></div></body></html>")
print("ok")
import subprocess,sys,os
subprocess.run([sys.executable,"-I",os.path.join(os.path.dirname(os.path.abspath(__file__)),"rebrand_report.py"),"report - part one + side by side.html"],check=True)
