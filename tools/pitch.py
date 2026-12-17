# usage: tools/py tools/pitch.py <clip.mp4> ...   -> median voice pitch (f0) per clip. Use pitch_check.py to compare against locked voices.
import sys, subprocess, numpy as np
def load(p):
    b=subprocess.run(["ffmpeg","-loglevel","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(b,np.float32)
def yin(x,sr=16000,W=1024,H=160,lo=60,hi=350):
    fr=[x[i:i+W] for i in range(0,len(x)-W,H)]
    db=np.array([10*np.log10(np.mean(f**2)+1e-12) for f in fr]); thr=np.percentile(db,95)-18
    tmin,tmax=sr//hi,sr//lo; out=[]
    for f,d in zip(fr,db):
        if d<thr: continue
        df=np.array([np.sum((f[:W-tmax]-f[t:t+W-tmax])**2) for t in range(tmax+1)])
        c=np.cumsum(df[1:]); cm=np.ones_like(df); cm[1:]=df[1:]*np.arange(1,tmax+1)/np.maximum(c,1e-12)
        idx=np.where(cm[tmin:]<0.15)[0]
        if len(idx):
            t=idx[0]+tmin
            while t+1<=tmax and cm[t+1]<cm[t]: t+=1
            out.append(sr/t)
    return np.array(out), db, thr
for p in sys.argv[1:]:
    x=load(p); f0,db,thr=yin(x)
    act=db>thr; sp=act.mean()*len(x)/16000
    rms=10*np.log10(np.mean(x[np.repeat(act,1)[:0].size:]**2)+1e-12) if False else None
    adb=db[act]
    st=12*np.log2(f0/np.median(f0))
    print(f"{p.split('/')[-1]:34s} dur {len(x)/16000:5.1f}s speech {sp:4.1f}s  f0 med {np.median(f0):5.0f} p25 {np.percentile(f0,25):4.0f} p75 {np.percentile(f0,75):4.0f}  spread(st,p10-p90) {np.percentile(st,90)-np.percentile(st,10):4.1f}  active dB p50 {np.percentile(adb,50):6.1f} p95-p50 {np.percentile(adb,95)-np.percentile(adb,50):4.1f}  peak {20*np.log10(np.max(np.abs(x))+1e-9):5.1f}")
