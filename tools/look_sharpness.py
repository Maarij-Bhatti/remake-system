# Sharpness reading for the look card and QC point 13. usage: tools/py tools/look_sharpness.py <W> <H> <img_or_video@t> ...
# Resizes each still to W x H and prints the variance of the Laplacian (higher = more fine detail). Compare ours vs the reference at the SAME size.
import sys,subprocess,numpy as np
W,H=int(sys.argv[1]),int(sys.argv[2])
for a in sys.argv[3:]:
    f,t=(a.rsplit("@",1)+["0"])[:2] if "@" in a else (a,None)
    cmd=["ffmpeg","-loglevel","error"]+(["-ss",t] if t else [])+["-i",f,"-frames:v","1","-vf",f"scale={W}:{H},format=gray","-f","rawvideo","-"]
    x=np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,np.uint8).reshape(H,W).astype(np.float32)
    lap=x[1:-1,:-2]+x[1:-1,2:]+x[:-2,1:-1]+x[2:,1:-1]-4*x[1:-1,1:-1]
    print(f"{a}: {lap.var():.0f}")
