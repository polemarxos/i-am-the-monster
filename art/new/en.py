import sys,json,time,os,numpy as np,soundfile as sf
os.environ.setdefault('TOKENIZERS_PARALLELISM','false')
import slim
from voxcpm import VoxCPM
import torch;torch.set_grad_enabled(False)
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False)
V={'war':'A burly young man, loud, boastful, thick and cheerful British country accent, shouting in battle','arc':'A vain, elegant man, light tenor voice, haughty aristocratic British accent, bored and sarcastic','mag':'An old pompous professor, thin cracking elderly male voice, theatrical and fussy British accent, excited','heal':'A tired middle-aged woman, dry sarcastic nurse, slightly hoarse, fast and annoyed','scr':'A nervous small man, nasal high-pitched voice, talking very fast like a news reporter','kni':'A posh middle-aged knight, booming deep plummy British voice, absurdly proud and grand','doc':'A mad cheerful older woman scientist, gleeful, manic, sing-song voice with a slight German accent','boss':'A handsome young hero, smooth deep dramatic movie-trailer voice, extremely smug American accent'}
if __name__=='__main__':
    T={'war':"Who said monster? I see a workout! Everyone behind me! Unless I'm scared, then in front.",'arc':"It curved a bit. Blame the wind. I would like a different outfit, please.",'mag':"I have three degrees. One of them is real! Latin, latin, lightning!",'heal':"Nobody get hurt before my coffee. Get up, you're fine! Done! Next!",'scr':"Slower, I can't keep up! Exclusive! Exclusive! Lovely, could you do that again?",'kni':"Out of the way, beast! The horse has no brakes! Run, Dapple, run!",'doc':"Who's in pain? Everyone? Lovely! I brought the big saw!",'boss':"I was chosen. Out of one candidate. Do you know who I am?"}
    for k in sys.argv[1:] or T:
        t=time.time();w=m.generate(text=f'({V[k]}){T[k]}',cfg_value=2.0,inference_timesteps=10);sr=m.tts_model.sample_rate;sf.write(f'ref_{k}.wav',w,sr);print(k,round(len(w)/sr,1),'s in',round(time.time()-t),flush=True)
