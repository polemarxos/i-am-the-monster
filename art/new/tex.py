# υφές που επαναλαμβάνονται: κόκκινο/πράσινο = κλίση, μπλε = ύψος
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,map_coordinates
from scipy.spatial import cKDTree
N=512;rs=np.random.RandomState(4);yy,xx=np.mgrid[0:N,0:N]/N
def fb(k,o=5,sx=1,sy=1,p=.5):
    # θόρυβος που κλείνει στις άκρες
    f=np.fft.fftfreq(N)*N;fx,fy=np.meshgrid(f,f);r=np.hypot(fx/sx,fy/sy);a=np.where(r>0,1/np.maximum(r,k)**(1+p),0)*np.exp(-(r/(k*2**o))**2);w=np.fft.fft2(rs.normal(size=(N,N)));v=np.real(np.fft.ifft2(w*a));return (v-v.mean())/v.std()
def warp(a,d,k):u,v=fb(k)*d,fb(k)*d;return map_coordinates(a,[(yy*N+u*N)%N,(xx*N+v*N)%N],order=1,mode='wrap')
def wor(n,j=1,sx=1.,hexa=False,k=3):
    if hexa:
        m=int(np.sqrt(n));m+=m%2;g=np.array([((i+.5*(q%2)+.25)/m,(q+.5)/m)for q in range(m)for i in range(m)]);P=(g+rs.uniform(-.5,.5,g.shape)*j/m)%1
    else:P=rs.uniform(size=(n,2))
    Q=np.concatenate([P+[a,b]for a in(-1,0,1)for b in(-1,0,1)]);d,i=cKDTree(Q*[sx,1]).query(np.stack([xx*sx,yy],-1).reshape(-1,2),k=k);return d.reshape(N,N,k),(i%len(P)).reshape(N,N,k)
nz=lambda a:(a-np.percentile(a,.5))/(np.percentile(a,99.5)-np.percentile(a,.5))
def save(n,h,k,b=None):
    h=np.clip(nz(h),0,1);dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;l=np.sqrt(1+dx*dx+dy*dy);B=h if b is None else np.clip(nz(b),0,1)
    im=np.stack([.5-.5*dx/l,.5+.5*dy/l,B],-1);Image.fromarray((im*255).astype(np.uint8)).save(f'tex_{n}.png');Image.fromarray((im*255).astype(np.uint8)).save(f'tex_{n}.webp',quality=88)
# δέρμα: ζάρες σε τρία μεγέθη και πόροι
def crease(n,w):d,_=wor(n);e=d[...,1]-d[...,0];return np.exp(-(e/w)**2)
c1=warp(crease(70,.008),.012,5);c2=warp(crease(420,.0045),.006,8);c3=warp(crease(2600,.0024),.003,12);d,_=wor(5200);po=np.exp(-(d[...,0]/.0035)**2)
h=-.8*c1-.5*c2-.3*c3-.18*po+.16*fb(4);save('skin',gaussian_filter(h,.7,mode='wrap'),5.5,h+.35*fb(3))
# λέπια ερπετού: ακανόνιστα εξάγωνα, θολωτά, με ράχη
d,i=wor(340,.55,hexa=True);e=d[...,1]-d[...,0];pr=rs.uniform(.65,1,400)[i[...,0]%400];dome=np.clip(e/.03,0,1)**.55;ridge=np.exp(-(d[...,0]/.012)**2)*.25
h=dome*(.8+.2*pr)+ridge+.05*fb(30);save('scale',gaussian_filter(h,1,mode='wrap'),7,dome*pr+.12*fb(8))
# υπόστρωμα γούνας
h=warp(fb(40,3,2.2,.22),.01,4)+.7*warp(fb(90,3,2.4,.2),.006,6);save('fur',h,3.2)
# πηλός / πέτρα
c=warp(crease(26,.007),.02,4);h=.7*fb(3,7,p=.35)-1.6*c-.5*warp(crease(160,.004),.01,6);save('stone',h,9)
# ξύλο
g=np.sin((yy*26+1.1*fb(2,3,.35,1))*2*np.pi)*.35+warp(fb(40,3,.12,2.2),.004,4)*.55;save('wood',g,4)
# μπρούντζος: σφυριές, γρατζουνιές, πατίνα στο μπλε
d,_=wor(150);h=-np.exp(-(d[...,0]/.035)**2)*.8+.1*fb(30)
for _ in range(90):
    a=rs.uniform(0,np.pi);x0,y0=rs.uniform(size=2);u=((xx-x0+.5)%1-.5)*np.cos(a)+((yy-y0+.5)%1-.5)*np.sin(a);v=-((xx-x0+.5)%1-.5)*np.sin(a)+((yy-y0+.5)%1-.5)*np.cos(a);h-=np.exp(-(v/.0016)**2)*(np.abs(u)<rs.uniform(.03,.16))*.5
save('metal',gaussian_filter(h,.6,mode='wrap'),4,fb(3,6,p=.3))
# κάρτες με τρίχες: 4 στήλες
from PIL import ImageDraw
S=4;A=Image.new('L',(256*S,256*S),0);Lm=Image.new('L',(256*S,256*S),160);da=ImageDraw.Draw(A);dl=ImageDraw.Draw(Lm)
for col in range(4):
    for _ in range(42):
        x0=rs.uniform(7,57);bend=rs.uniform(-7,7)*(1 if col<2 else .4);L=rs.uniform(.55,1)*250 if col<2 else (1-.38*(abs(x0-32)/25)**1.3)*rs.uniform(.86,1)*250;w=rs.uniform(1.2,2.7)*(1 if col<2 else 1.25);tone=int(rs.uniform(70,255));cl=32+(x0-32)*(rs.uniform(.35,.8)if col<2 else rs.uniform(.0,.22))
        pts=[]
        for q in range(15):t=q/14;u=t**1.5;pts.append((col*64+min(62,max(2,x0*(1-u)+cl*u+bend*t*t)),254-L*t,w*(1-t**2.2)))
        for a,b in zip(pts,pts[1:]):
            for dd,cc in((da,255),(dl,tone)):dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=cc,width=max(1,int(a[2]*S)))
A=A.resize((256,256),Image.LANCZOS);Lm=Lm.resize((256,256),Image.LANCZOS);l=np.asarray(Lm);Image.merge('RGBA',[Lm]*3+[A]).save('tex_hair.png');Image.merge('RGBA',[Lm]*3+[A]).save('tex_hair.webp',quality=90,exact=True)
s=Image.new('RGB',(512*4,512*2))
for k,n in enumerate(('skin','scale','fur','stone','wood','metal','hair')):s.paste(Image.open(f'tex_{n}.png').convert('RGB').resize((512,512)),(k%4*512,k//4*512))
s.resize((1200,600)).save('tex.png')
