import json,os,time,sys,soundfile as sf,en
os.makedirs('elw',exist_ok=True)
import q8;q8.go(en.m.tts_model)
import ref2,ref3
L=json.load(open('lines.json'))+json.load(open('lines2.json'))+json.load(open('lines3.json'))
if 1:
    L.sort(key=lambda l:(l['c']=='kni',int(l['id'][-2:])))
    for l in L:
        f=f"elw/{l['id']}.wav"
        if os.path.exists(f):continue
        t=time.time()
        try:
            w=en.m.generate(text=l['el'],reference_wav_path=f"ref_{l['c']}.wav",cfg_value=2.0,inference_timesteps=8);sf.write(f+'.tmp.wav',w,en.m.tts_model.sample_rate);os.rename(f+'.tmp.wav',f);print(l['id'],round(len(w)/en.m.tts_model.sample_rate,1),round(time.time()-t),flush=True)
        except Exception as e:print('ERR',l['id'],repr(e)[:200],flush=True)
