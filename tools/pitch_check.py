# Voice-consistency check (QC point 11).
# usage: python -I pitch_check.py <voices.json> <clips dir>
# voices.json: {"voices":{"ANNA":{"voice_ref_id":"...","locked_hz":170,"tolerance_st":3}},
#               "lines":[["P04","ANNA"],["P09","ANNA"]]}   one entry per clip that has one speaker
# locked_hz = median pitch of the approved voice sample (measure it once with pitch.py and write it in).
# A clip FAILS when its median pitch is more than tolerance_st semitones from the locked pitch.
import sys,json,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec=importlib.util.spec_from_file_location("p",os.path.join(os.path.dirname(os.path.abspath(__file__)),"pitch.py"))
src=open(spec.origin).read().split("for p in sys.argv[1:]:")[0]; ns={}; exec(src,ns)
V=json.load(open(sys.argv[1])); CL=sys.argv[2]; fails=0
for clip,who in V["lines"]:
    v=V["voices"][who]; f0,_,_=ns["yin"](ns["load"](os.path.join(CL,clip+".mp4")))
    if len(f0)<5: print(f"{clip:6s} {who:8s} too little voiced speech to measure"); continue
    med=float(np.median(f0)); d=12*np.log2(med/v["locked_hz"]); ok=abs(d)<=v.get("tolerance_st",3)
    fails+=not ok; print(f"{clip:6s} {who:8s} median {med:5.0f} Hz  locked {v['locked_hz']:4.0f} Hz  {d:+5.1f} st  {'PASS' if ok else 'FAIL'}")
print(f"{fails} fail(s)")
