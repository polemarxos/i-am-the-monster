# φωνή για κάθε τέρας: λαρύγγι με τρέμουλο + φίλτρα στόματος + αέρας. -> art/r.js
import numpy as np,subprocess,base64,json,os
from scipy.signal import lfilter,butter,sosfilt
sr=32000;OUT={}
def reson(x,f,bw):
    r=np.exp(-np.pi*bw/sr);th=2*np.pi*f/sr;return lfilter([1-r],[1,-2*r*np.cos(th),r*r],x)
def smooth(n,k,rs):return np.interp(np.linspace(0,k,n),np.arange(k+1),rs.uniform(-1,1,k+1))
def voc(dur,f0,F,rs,growl=30,gd=.6,breath=.35,jit=.05,env=(.08,.45),glide=None,sub=.5,drive=3,trill=0):
    n=int(dur*sr);t=np.arange(n)/sr;g=np.interp(t/dur,np.linspace(0,1,len(glide)),glide)if glide else np.ones(n)
    f=f0*g*(1+jit*smooth(n,int(dur*22)+2,rs)+jit*.6*smooth(n,int(dur*70)+2,rs));
    if trill:f*=1+trill[1]*np.sin(2*np.pi*trill[0]*t)
    ph=np.cumsum(f)/sr;p=(ph%1);src=(1-p)**2.2-.3;src+=sub*(((ph/2)%1)<.4)*.8*(1-p)
    am=1-gd*(.5+.5*np.sin(2*np.pi*np.cumsum(growl*(1+.25*smooth(n,int(dur*15)+2,rs)))/sr));src*=am
    nz=rs.normal(0,1,n)*breath*(.4+.6*am);x=np.diff(src,prepend=0)*6+src*.5+nz;y=np.zeros(n);k=len(F)
    # το στόμα ανοίγει και κλείνει: δύο θέσεις που σβήνουν η μία στην άλλη
    op=np.interp(t/dur,[0,.25,.7,1],[0,1,.85,.2])
    for i,(fr,bw,a)in enumerate(F):y+=a*(reson(x,fr*.72,bw)*(1-op)+reson(x,fr,bw)*op)*(fr/300)**.5
    y+=.12*x;y/=np.abs(y).max();y=np.tanh(y*drive);a,rl=env;e=np.minimum(1,t/a)*np.minimum(1,(dur-t)/(dur*rl))**1.3;return y*e
def room(y,d=.33,rs=None,wet=.3):
    n=int(sr*d*2.2);ir=rs.normal(0,1,n)*np.exp(-np.arange(n)/sr/d*3.2);ir=sosfilt(butter(2,3200,'low',fs=sr,output='sos'),ir);ir/=np.sqrt((ir**2).sum());z=np.convolve(np.r_[y,np.zeros(n)],ir)[:len(y)+n//2];o=np.r_[y,np.zeros(n//2)]+wet*z;return o
def mix(*L):
    n=max(len(a)+int(o*sr)for a,o,g in L);o_=np.zeros(n)
    for a,o,g in L:i=int(o*sr);o_[i:i+len(a)]+=a*g
    return o_
def metal(dur,f,rs):t=np.arange(int(dur*sr))/sr;return sum(a*np.sin(2*np.pi*f*k*t+rs.uniform(0,6))*np.exp(-t*(2.2+k*.9))for k,a in((1,1),(2.01,.7),(2.76,.6),(4.07,.45),(5.4,.35),(6.8,.2)))
def rock(dur,rs,den=60,lo=90,hi=900):
    n=int(dur*sr);y=np.zeros(n)
    for _ in range(int(den*dur)):i=rs.randint(0,n-900);y[i:i+800]+=rs.uniform(.2,1)*rs.normal(0,1,800)*np.exp(-np.arange(800)/110)
    return sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),y)*3
def clicks(dur,rate,f,rs):
    n=int(dur*sr);y=np.zeros(n);t=0
    while t<dur-.03:i=int(t*sr);m=int(.02*sr);y[i:i+m]+=np.sin(2*np.pi*f*rs.uniform(.85,1.2)*np.arange(m)/sr)*np.exp(-np.arange(m)/sr*220)*rs.uniform(.5,1);t+=rs.uniform(.6,1.4)/rate
    return y
def hiss(dur,rs,lo=2500,hi=8500,trem=0):
    n=int(dur*sr);t=np.arange(n)/sr;y=sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),rs.normal(0,1,n));y*=np.sin(np.pi*np.minimum(1,t/dur))**.5;return y*(1-.6*(.5+.5*np.sin(2*np.pi*trem*t)))if trem else y
BIG=[(420,90,1),(900,140,.7),(2100,250,.35),(3200,400,.2)];MID=[(620,110,1),(1250,160,.7),(2600,260,.4),(3700,400,.2)];HI=[(950,140,1),(1900,200,.8),(3300,300,.5),(4700,500,.25)];MAN=[(650,90,1),(1080,110,.75),(2500,170,.35),(3500,300,.2)];NAS=[(480,70,1),(1750,130,.8),(2700,200,.5),(3900,400,.25)]
S=lambda F,k:[(f*k,b*k**.5,a)for f,b,a in F]
def M(k,rs,v):
    D=[1.5,1.25,.55][v];q=[1,1.08,1.18][v];V=lambda f0,F,**o:voc(D*o.pop('l',1),f0*q,F,rs,**o)
    if k=='drak':return mix((V(58,S(BIG,.9),growl=27,gd=.75,breath=.5,sub=.9,glide=[.8,1.15,1,.7]),0,1),(V(116,MID,growl=41,gd=.5,breath=.6,glide=[.7,1.3,1.1,.6]),.03,.45))
    if k=='mino':return V(92,S(BIG,.85),growl=18,gd=.35,breath=.25,glide=[.6,1,1.12,.75],drive=2.4)*1
    if k=='medu':return mix((hiss(D,rs,2600,9000,19),0,.8),(V(330,HI,growl=60,gd=.3,breath=.8,glide=[1,1.35,1.1,.8]),.05,.4),(clicks(D,24,3100,rs),0,.35))
    if k=='cycl':return V(70,S(MAN,.72),growl=22,gd=.45,breath=.3,glide=[.8,1.1,.95,.7],sub=.7)
    if k=='kali':return mix(*[(voc(.16,410*q*rs.uniform(.85,1.3),S(NAS,1.25),rs,growl=50,gd=.3,breath=.25,env=(.01,.5),glide=[1.2,.8]),i*.15,.9)for i in range([8,6,3][v])])
    if k=='harp':return mix((V(760,HI,growl=75,gd=.4,breath=.7,jit=.08,glide=[.7,1.25,1.1,.55],l=.8),0,1),(V(1130,HI,growl=90,gd=.4,breath=.9,glide=[.8,1.2,.9],l=.6),.1,.4))
    if k=='chup':return mix((V(300,S(HI,.85),growl=38,gd=.8,breath=.7,glide=[.8,1.3,.7]),0,1),(clicks(D,34,1700,rs),0,.5))
    if k=='cerb':return mix(*[(voc([.42,.38,.3][v],p*q,F,rs,growl=30,gd=.6,breath=.5,env=(.012,.6),glide=[1.25,1,.6],drive=4),o,.85)for o,p,F in((0,105,BIG),(.16,150,MID),(.3,82,S(BIG,.9)),(.62,125,MID))[:[4,3,2][v]]])
    if k=='nemea':return V(98,S(BIG,1.05),growl=24,gd=.8,breath=.65,jit=.09,glide=[.75,1.25,1.1,.6],sub=.6,drive=3.6)
    if k=='yeti':return mix((V(128,S(MAN,.85),growl=33,gd=.5,breath=.5,glide=[.55,1,1.45,.8]),0,1),(V(64,BIG,growl=20,gd=.5),0,.5))
    if k=='golem':return mix((rock(D,rs,70),0,1),(V(38,S(BIG,.55),growl=11,gd=.6,breath=.5,jit=.1),0,.8))
    if k=='kram':return mix((V(110,S(MAN,.8),growl=29,gd=.65,breath=.45,glide=[1,1.2,.8]),0,.9),*[(metal(.7,900*rs.uniform(.9,1.3),rs),i*.11,.1)for i in range([7,5,2][v])])
    if k=='talos':return mix((metal(D*1.4,95*q,rs),0,.6),(V(60,S(BIG,.6),growl=60,gd=.25,breath=.12,jit=.012),0,.8),(metal(D,238*q,rs),.02,.2))
    if k=='joro':return mix((V(520,S(MAN,1.35),growl=45,gd=.15,breath=.4,jit=.02,glide=[1.3,1,1.15,.7],trill=(7,.06)),0,.7),(clicks(D,42,2300,rs),0,.7))
    if k=='oni':return mix(*[(voc(.27,88*q*p,S(MAN,.78),rs,growl=26,gd=.6,breath=.35,env=(.015,.5),glide=[1.2,.8],sub=.8,drive=4),i*.23,1)for i,p in enumerate((1,1.1,1,.88,.8)[:[5,4,2][v]])])
    if k=='fenr':return V(210,S(MID,.85),growl=16,gd=.15,breath=.22,jit=.015,glide=[.55,1,1.32,1.3,1.05,.7],l=1.35,drive=1.8)if v<2 else V(95,BIG,growl=34,gd=.8,breath=.6)
    if k=='hydra':return mix(*[(voc(D*.8,p*q,S(MID,rs.uniform(.8,1.2)),rs,growl=28+i*6,gd=.55,breath=.7,glide=[.8,1.2,.7]),i*.07,.5)for i,p in enumerate((86,121,163,204,137))],(hiss(D,rs,2200,8000,13),0,.45))
    if k=='nian':return mix((V(140,S(BIG,1.1),growl=25,gd=.6,breath=.45,glide=[.7,1.3,.9,1.2,.7]),0,1),(metal(1,310,rs),0,.35),(metal(.8,466,rs),.28,.2))
    if k=='mant':return mix((V(270,S(NAS,.9),growl=30,gd=.4,breath=.3,jit=.02,glide=[.8,1.2,1,1.3,.8]),0,.8),(V(90,BIG,growl=30,gd=.7,breath=.5),0,.6))
    if k=='skyl':return mix(*[(voc(.24,p*q,MID,rs,growl=30,gd=.5,breath=.5,env=(.01,.6),glide=[1.3,.7]),i*.13,.6)for i,p in enumerate((190,240,165,280,205,150)[:[6,5,3][v]])],(V(420,S(MAN,1.3),growl=50,gd=.2,breath=.4,glide=[.8,1.3,.8]),.05,.5))
    if k=='ammit':return V(46,S(BIG,.8),growl=14,gd=.9,breath=.55,sub=1,glide=[1,1.1,.9,.8],drive=3.4)
    if k=='baba':return mix(*[(voc(.17,330*q*(1.35-.07*i),S(NAS,1.05),rs,growl=36,gd=.35,breath=.35,env=(.012,.5),glide=[1.15,.85]),i*.17,.9)for i in range([8,6,3][v])],(rock(D,rs,16,200,1800),0,.35))
    if k=='groot':return mix((V(340,S(NAS,.8),growl=48,gd=.45,breath=.35,jit=.05,glide=[.55,1.25,1.4,1.1,.6],drive=4),0,.9),(V(44,BIG,growl=15,gd=.5),0,.6))
    if k=='krak':return mix((V(34,S(BIG,.5),growl=8,gd=.5,breath=.6,jit=.08,glide=[1.3,.8,1.1,.6],l=1.2),0,1),(sosfilt(butter(2,[120,700],'band',fs=sr,output='sos'),rs.normal(0,1,int(D*sr)))*np.abs(np.sin(np.arange(int(D*sr))/sr*17))*1.3,0,.35))
os.makedirs('/tmp/r',exist_ok=True);R={}
for i,k in enumerate('drak mino medu cycl kali harp chup cerb nemea yeti golem kram talos joro oni fenr hydra nian mant skyl ammit baba groot krak'.split()):
    R[k]=[]
    for v in range(3):
        rs=np.random.RandomState(100*i+v);y=M(k,rs,v);y=room(y/np.abs(y).max(),rs=rs);e=np.sqrt(np.convolve(y**2,np.ones(1600)/1600,'same')).max();y=np.tanh(y*.3/e);y[-400:]*=np.linspace(1,0,400)
        import soundfile as sf;f=f'/tmp/r/{k}{v}';sf.write(f+'.wav',y*.95,sr);subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.wav','-ac','1','-ar','48000','-c:a','libopus','-b:a','40k',f+'.ogg'],check=True);R[k].append(base64.b64encode(open(f+'.ogg','rb').read()).decode())
open('art/r.js','w').write('RO='+json.dumps(R,separators=(',',':'))+';');print(os.path.getsize('art/r.js')//1024,'KB')
