# δική μας μουσική, από κώδικα: τύμπανα, χαμηλά έγχορδα, 120 bpm
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=44100;rng=np.random.default_rng(4)
def lp(x,f,o=2):return sosfilt(butter(o,f,fs=SR,output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def env(n,a,d):t=np.arange(n)/SR;return np.minimum(1,t/a)*np.exp(-t/d)
def taiko(p=62,l=1.1,v=1):
    n=int(l*SR);t=np.arange(n)/SR;f=p*(1+1.3*np.exp(-t*34));x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*4.6);x+=.45*lp(rng.normal(size=n),900)*np.exp(-t*38)*2.2;return np.tanh(x*1.9)*v
def tick(v=1):
    n=int(.09*SR);return hp(rng.normal(size=n),5200)*env(n,.001,.018)*v*.35
def clap(v=1):
    n=int(.3*SR);x=lp(hp(rng.normal(size=n),500),4200);return x*env(n,.001,.07)*v*.8
def strings(ms,l,v=1,br=900,att=.05,rel=.25):
    n=int(l*SR);t=np.arange(n)/SR;x=np.zeros(n)
    for m in ms:
        f=440*2**((m-69)/12)
        for d in(-.13,-.05,.04,.12):
            ph=rng.random();s=((f*2**(d/12)*t+ph)%1)*2-1;x+=s
    x=lp(x,br,3);e=np.minimum(1,t/att)*np.minimum(1,np.maximum(0,(l-t)/rel));return x/len(ms)/2.2*e*v
def choir(ms,l,v=1):
    x=strings(ms,l,1,2600,.5,.6);return (sosfilt(butter(2,[500,900],'band',fs=SR,output='sos'),x)*1.6+sosfilt(butter(2,[1000,1500],'band',fs=SR,output='sos'),x))*v
def riser(l,v=1):
    n=int(l*SR);t=np.arange(n)/n;x=rng.normal(size=n);o=np.zeros(n);B=24
    for i in range(B):
        a,b=i*n//B,(i+1)*n//B;o[a:b]=sosfilt(butter(2,[200+i*150,500+i*330],'band',fs=SR,output='sos'),x[max(0,a-2000):b])[-(b-a):]
    return o*t**2.4*v
def boom(v=1):
    n=int(2.6*SR);t=np.arange(n)/SR;x=np.sin(2*np.pi*np.cumsum(34+46*np.exp(-t*9))/SR)*np.exp(-t*1.7);x+=.5*lp(rng.normal(size=n),260)*np.exp(-t*3)*3;return np.tanh(x*1.7)*v
ri=int(1.9*SR);IR=np.stack([rng.normal(size=ri)*np.exp(-np.arange(ri)/SR*3.1) for _ in range(2)]);IR=np.stack([lp(i,3800) for i in IR]);IR/=np.sqrt((IR**2).sum(1,keepdims=True))
def make(cuts,out):
    """cuts: [(όνομα,διάρκεια)]"""
    T=sum(d for _,d in cuts);N=int((T+.02)*SR);dry=np.zeros(N+SR*4);wet=np.zeros(N+SR*4)
    def put(x,t,w=.25,g=1):
        i=int(t*SR);n=min(len(x),len(dry)-i);dry[i:i+n]+=x[:n]*g;wet[i:i+n]+=x[:n]*g*w
    st={};t=0
    for k,d in cuts:st[k]=(t,d);t+=d
    # ρε ελάσσονα: ρε, σιβ, σολ, λα
    CH=[(38,45,50),(34,41,46),(31,38,43),(33,40,45)]
    fight=st['fight'][0];end=st['card'][0]
    put(strings((26,38),fight+.5,.75,240,1.5,1),0,.5)
    # ήσυχο άνοιγμα: καρδιά
    b=0
    while b<fight-2:put(taiko(46,.8,.5),b,.4);put(taiko(44,.8,.34),b+.25,.4);b+=1
    # ο ήρωας μπαίνει: ένα κωμικό πιτσικάτο για την ατάκα
    d0=st['door'][0]
    for i,m in enumerate([50,53,57,53,50,53,56,53]):
        n=int(.35*SR);tt=np.arange(n)/SR;f=440*2**((m-69)/12);put((np.sin(2*np.pi*f*tt)+.5*np.sin(4*np.pi*f*tt)+.25*np.sin(6*np.pi*f*tt))*np.exp(-tt*13)*.42,d0+i*.5,.3)
    l0=st['loom'][0];put(boom(1),l0,.4);put(riser(2,.8),l0,.3);put(choir((50,57,62,65),2.1,.75),l0,.6)
    def quiet(k):return k in('flee','shield','xar')
    for k,(a,d) in st.items():
        if a<fight or k=='card':continue
        put(boom(.95),a,.4)
        n=int(round(d/.5))
        for i in range(n):
            tb=a+i*.5;bar=int(round(tb/.5));c=CH[(bar//4)%4]
            if quiet(k):
                if i%2==0:put(taiko(50,.9,.55),tb,.35)
                put(strings((c[0],),.5,.42,420,.02,.1),tb,.2);put(tick(.5),tb+.25,.1)
            else:
                put(taiko(60 if bar%2==0 else 74,1,.95),tb,.3)
                if bar%2==1:put(clap(.75),tb,.35)
                if bar%4==3:put(taiko(88,.5,.5),tb+.25,.3);put(taiko(96,.5,.5),tb+.375,.3)
                for q in range(4):put(strings((c[0]+12 if q!=3 else c[0]+15,c[0]),.115,.85 if q else 1.05,1500,.004,.03),tb+q*.125,.12);put(tick(.9 if q%2 else .5),tb+q*.125,.08)
        if not quiet(k):
            for i in range(0,n,4):
                c=CH[(int(round((a+i*.5)/.5))//4)%4];put(choir((c[1]+12,c[2]+12,c[2]+(15 if c[0]!=34 else 16)),min(2,(n-i)*.5)+.1,.62),a+i*.5,.6)
    # σιωπή πριν από την κάρτα, και τελευταίο χτύπημα
    put(riser(1.5,.7),end-1.5,.3);put(boom(1.25),end,.6);put(taiko(40,2,1),end,.5);put(choir((38,50,57,62,65,69),3.2,.95),end,.7);put(strings((26,38,45),3,.9,600,.02,1.6),end,.5)
    W=np.stack([fftconvolve(wet,i)[:len(wet)] for i in IR]);x=np.stack([dry,dry])+W*2.2;x=x[:,:N]
    x=np.stack([hp(c,28) for c in x]);x/=np.percentile(np.abs(x),99.7);x=np.tanh(x*.85);f=int(.5*SR);x[:,-f:]*=np.linspace(1,0,f)**1.5
    wavfile.write(out,SR,(x.T*30000).astype(np.int16));return T
VC=[('eyes',3.5),('door',4),('loom',2),('fight',4.5),('flee',3),('shield',3),('mons',4.5),('burn',3),('god',3.5),('card',3.5)]
HC=[('eyes',3.5),('door',4),('loom',2),('fight',4.5),('flee',3),('shield',3),('mons',4.5),('map',2.5),('burn',3),('city',3.5),('god',3.5),('inf',2.5),('xar',4.5),('card',4)]
if __name__=='__main__':
    print(make(VC,'mus_v.wav'),make(HC,'mus_h.wav'))
