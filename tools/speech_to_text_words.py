# usage: .venv/bin/python -I speech_to_text_words.py <clip.mp4> ...   -> words with start times (SenseVoice, local)
import sys,os,subprocess,numpy as np,sherpa_onnx
M=os.path.join(os.environ.get("REA_VIDEO_MODELS",os.path.expanduser("~/.cache/rea-video/models")),"sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17")
if not os.path.isdir(M): sys.exit("SenseVoice model missing: run install.sh (it fetches the models), or set REA_VIDEO_MODELS")
r=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=M+"/model.int8.onnx",tokens=M+"/tokens.txt",num_threads=2,use_itn=True,language="en")
for p in sys.argv[1:]:
    b=subprocess.run(["ffmpeg","-loglevel","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
    x=np.frombuffer(b,np.float32); s=r.create_stream(); s.accept_waveform(16000,x); r.decode_stream(s)
    print(p.split('/')[-1], " ".join(f"{t}@{ts:.2f}" for t,ts in zip(s.result.tokens,s.result.timestamps)))
