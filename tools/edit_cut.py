# Edit builder. usage: tools/py tools/edit_cut.py <clips dir> <work dir holding plan.json> <out.mp4>
# plan.json: {"size":[480,854],"shots":[{"ref":1,"v":"P01","in":0.6,"out":3.4,"a":optional other clip for sound,"ain":its in,
#   "caps":[["text",start,end,optional bottom 0-1]]}], "bed":[["clip.mp4",start,len],["clip.mp4",start,len]]}
# times are in source-clip seconds. Each piece is snapped to whole frames and its sound cut to the real frame count (no lip-sync drift).
# Writes <work>/edl.json (cuts, captions) and <work>/sync_edl.json for check_lipsync.py. Sound: clip audio + ambience bed -7 dB, no music, -16 LUFS.
import json,subprocess,sys,os
sys.path.insert(0,"")
CL,F,OUT=sys.argv[1:4]
from PIL import Image,ImageDraw,ImageFont,ImageFilter
E=json.load(open(F+"/plan.json"))
W,H=E.get("size",[480,854])
font=ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc",round(30*W/480),index=10)
def wrap(t,maxw):
    words=t.split(); lines=[""]
    for w in words:
        c=(lines[-1]+" "+w).strip()
        if font.getlength(c)<=maxw: lines[-1]=c
        else: lines.append(w)
    if len(lines)==2:
        best=None
        for k in range(1,len(words)):
            a=" ".join(words[:k]); b=" ".join(words[k:]); m=max(font.getlength(a),font.getlength(b))
            if m<=maxw and (best is None or m<best[0]): best=(m,[a,b])
        lines=best[1]
    assert len(lines)<=2,t
    return lines
def png(t,path,bf=0.635):
    lines=wrap(t,W*0.82); lh=round(38*W/480); bottom=int(H*bf)
    im=Image.new("RGBA",(W,H),(0,0,0,0)); sh=Image.new("RGBA",(W,H),(0,0,0,0))
    d=ImageDraw.Draw(im); ds=ImageDraw.Draw(sh); y0=bottom-lh*len(lines)
    for i,l in enumerate(lines):
        x=(W-font.getlength(l))/2; y=y0+i*lh
        ds.text((x,y+2),l,font=font,fill=(0,0,0,255),stroke_width=3,stroke_fill=(0,0,0,255)); d.text((x,y),l,font=font,fill=(255,255,255,255))
    sh=sh.filter(ImageFilter.GaussianBlur(5)); sh=Image.alpha_composite(sh,sh); Image.alpha_composite(sh,im).save(path)
os.makedirs(F+"/caps",exist_ok=True)
parts=[]; pas=[]; t=0.0; caps=[]; cuts=[]
for i,s in enumerate(E["shots"]):
    v,a,b=s["v"],s["in"],s["out"]; N=round((b-a)*24); d=N/24; ac=s.get("a") or v; ain=s.get("ain",a)  # snap to whole frames
    p=f"{F}/t{i:02d}.mov"; pa=f"{F}/t{i:02d}.wav"
    subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(a),"-t",f"{d+0.2:.3f}","-i",f"{CL}/{v}.mp4","-an",
      "-vf","fps=24,setpts=PTS-STARTPTS,format=yuv420p","-frames:v",str(N),"-c:v","libx264","-crf","16",p],check=True)
    N=int(subprocess.run(["ffprobe","-v","error","-count_frames","-select_streams","v","-show_entries","stream=nb_read_frames","-of","csv=p=0",p],capture_output=True,text=True).stdout); d=N/24  # real frame count sets the sound length
    subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(ain),"-t",f"{d+0.2:.3f}","-i",f"{CL}/{ac}.mp4","-vn",
      "-af",f"aresample=48000,asetpts=PTS-STARTPTS,apad,atrim=end_sample={round(d*48000)},afade=t=in:d=0.015,afade=t=out:st={d-0.025:.3f}:d=0.025",
      "-ac","2","-c:a","pcm_s16le",pa],check=True)
    pas.append(pa)
    dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout)
    for c in s.get("caps",[]):
        txt,cs,ce=c[:3]; caps.append([txt,t+(cs-ain),t+min(d,(ce-ain)+0.35),(c[3] if len(c)>3 else 0.635),t+d])
    cuts.append([s["ref"],v,round(t,2),round(t+dur,2)]); parts.append(p); t+=dur
for i in range(len(caps)-1):
    if caps[i+1][1]-caps[i][2]<0.25: caps[i][2]=caps[i+1][1]-0.02
    caps[i][2]=min(caps[i][2],caps[i+1][1]-0.02)
for c in caps: c[2]=min(c[2],c[4]-0.02)
caps=[c[:4] for c in caps]
for i,(txt,s,e,bf) in enumerate(caps): png(txt,f"{F}/caps/c{i:02d}.png",bf)
open(F+"/list.txt","w").write("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg","-loglevel","error","-y","-f","concat","-safe","0","-i",F+"/list.txt","-c","copy",F+"/body.mov"],check=True)
open(F+"/alist.txt","w").write("".join(f"file '{p}'\n" for p in pas))
subprocess.run(["ffmpeg","-loglevel","error","-y","-f","concat","-safe","0","-i",F+"/alist.txt","-c","copy",F+"/body.wav"],check=True)
T=t
subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(E["bed"][0][1]),"-t",str(E["bed"][0][2]),"-i",os.path.join(CL,E["bed"][0][0]),"-ss",str(E["bed"][1][1]),"-t",str(E["bed"][1][2]),"-i",os.path.join(CL,E["bed"][1][0]),
  "-filter_complex","[0:a]aresample=48000[a];[1:a]aresample=48000[b];[a][b]acrossfade=d=0.6[ab];[ab]asplit=2[x][y];[x][y]acrossfade=d=0.6[q];[q]asplit=2[q1][q2];[q1][q2]acrossfade=d=0.6[r];[r]asplit=2[r1][r2];[r1][r2]acrossfade=d=0.6[s];[s]asplit=2[s1][s2];[s1][s2]acrossfade=d=0.6",
  "-ac","2",F+"/bed.wav"],check=True)
cmd=["ffmpeg","-loglevel","error","-y","-i",F+"/body.mov","-i",F+"/bed.wav","-i",F+"/body.wav"]
for i in range(len(caps)): cmd+=["-i",f"{F}/caps/c{i:02d}.png"]
fc=[]; last="0:v"
for i,(txt,s,en,bf) in enumerate(caps):
    o=f"v{i}"; fc.append(f"[{last}][{i+3}:v]overlay=0:0:enable='between(t,{s:.3f},{en:.3f})'[{o}]"); last=o
fc.append(f"[1:a]volume=-7dB,afade=t=in:d=0.3,afade=t=out:st={T-0.4:.2f}:d=0.4,apad,atrim=0:{T:.3f}[bed];[2:a][bed]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[aout]")
cmd+=["-filter_complex",";".join(fc),"-map",f"[{last}]","-map","[aout]","-c:v","libx264","-crf","18","-preset","slow","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",OUT]
subprocess.run(cmd,check=True)
json.dump({"cuts":cuts,"caps":caps,"total":T},open(F+"/edl.json","w"),indent=1)
json.dump({"shots":[[x["ref"],x["v"],x["in"],x["out"],c[2],c[3],x.get("a"),x.get("ain")] for x,c in zip(E["shots"],cuts)]},open(F+"/sync_edl.json","w"))
print("total %.2f"%T); [print(c) for c in cuts]; [print("%6.2f-%6.2f %s"%(s,e,x)) for x,s,e,_ in caps]
