# elw/*.wav -> ../teras2/art/v_<ήρωας>.js (opus σε ogg, base64)
import json,os,subprocess,base64,numpy as np,soundfile as sf,sys
L=json.load(open('lines.json'))+json.load(open('lines2.json'))+json.load(open('lines3.json'));O={}
os.makedirs('ogg',exist_ok=True);D=0
for l in L:
    f=f"elw/{l['id']}.wav";o=f"ogg/{l['id']}.ogg"
    if not os.path.exists(f):continue
    if not os.path.exists(o)or os.path.getmtime(o)<os.path.getmtime(f):
        w,sr=sf.read(f);w=w if w.ndim==1 else w.mean(1);h=int(sr*.01);e=np.sqrt(np.convolve(w**2,np.ones(h)/h,'same'));a=np.where(e>max(.012,e.max()*.045))[0]
        if not len(a):print('κενό',l['id']);continue
        w=w[max(0,a[0]-int(sr*.03)):a[-1]+int(sr*.12)];act=e[e>e.max()*.15];g=.16/np.sqrt((act**2).mean());w=np.tanh(w*g*1.05);n=int(sr*.05);w[-n:]*=np.linspace(1,0,n);sf.write('/tmp/v.wav',w,sr)
        subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/v.wav','-af','highpass=f=80','-ac','1','-ar','48000','-c:a','libopus','-b:a','28k','-application','voip',o],check=True)
    D+=sf.info(f).duration;O.setdefault(l['c'],{})[l['id']]=base64.b64encode(open(o,'rb').read()).decode()
T=0
for c,d in O.items():s=f'VO.{c}='+json.dumps(d,separators=(',',':'))+';';open(f'/home/claude/teras2/art/v_{c}.js','w').write(s);T+=len(s)
print({c:len(d)for c,d in O.items()},T//1024,'KB',round(D),'sec')
