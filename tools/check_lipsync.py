# usage: tools/py tools/check_lipsync.py <cut.mp4> <clips dir> <work>/sync_edl.json   -> sound vs picture per shot (pass: within +-42 ms)
# For each shot: where does the final's VIDEO come from in the source clip (frame match), and where does its AUDIO come from (cross-correlation)?
# av = audio_src_time - video_src_time at the same final time. >0 means sound is AHEAD of picture... we report "audio late by" = video_src - audio_src.
import sys,json,subprocess,numpy as np
FINAL,CL,EDL=sys.argv[1:4]
e=json.load(open(EDL))
def frames(p,ss,dur,fps=24):
    b=subprocess.run(["ffmpeg","-loglevel","error","-ss",f"{max(0,ss):.3f}","-i",p,"-t",f"{dur:.3f}","-vf",f"fps={fps},scale=48:86,format=gray","-f","rawvideo","-"],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,86,48).astype(np.float32)
def audio(p,ss,dur):
    b=subprocess.run(["ffmpeg","-loglevel","error","-ss",f"{max(0,ss):.3f}","-i",p,"-t",f"{dur:.3f}","-ac","1","-ar","8000","-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(b,np.float32)
for row in e["shots"]:
    ref,clip,cin,cout,fin_a,fin_b,aclip,ain=row
    mid=fin_a+(fin_b-fin_a)/2; exp_v=cin+(mid-fin_a)
    # video: 3 final frames around mid vs source frames over whole clip
    F=frames(FINAL,mid-0.0625,0.125); Sv=frames(f"{CL}/{clip}.mp4",0,10)
    errs=[((Sv[j:j+len(F)]-F)**2).mean() for j in range(len(Sv)-len(F))]
    vsrc=np.argmin(errs)/24+0.0625/1  # approx source time of 'mid'
    vsrc=np.argmin(errs)/24+ (0.0625- 0)  # first final frame at mid-0.0625 -> src j/24; mid = j/24+0.0625
    # audio: final segment vs source audio
    L=min(fin_b-fin_a-0.1,1.5); fa=audio(FINAL,fin_a+0.05,L)
    if aclip is None: aclip=clip; ain=cin
    sa=audio(f"{CL}/{aclip}.mp4",0,10)
    if np.abs(fa).max()<1e-3: print(ref,"silent"); continue
    c=np.correlate(sa-sa.mean(),fa-fa.mean(),"valid"); k=int(np.argmax(c))
    asrc_start=k/8000; asrc_mid=asrc_start+(mid-(fin_a+0.05))
    exp_a=ain+(mid-fin_a)
    v_off=vsrc-exp_v; a_off=asrc_mid-exp_a
    print(f"#{ref:2d} {clip:6s} video src@mid {vsrc:5.2f} (exp {exp_v:5.2f}, {v_off:+.3f})  audio src@mid {asrc_mid:5.2f} (exp {exp_a:5.2f}, {a_off:+.3f})  ->  sound vs picture: {(a_off-v_off)*1000 if aclip==clip else float('nan'):+.0f} ms")
