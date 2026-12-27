# Ρεαλιστική εκδοχή: ίδια τέρατα, νέα σώματα από SDF (μύες), γούνα από κάρτες με τρίχες. python3 real.py [ονόματα]
import sys,os,json,math,random,numpy as np,bpy
from skimage.measure import marching_cubes
from mathutils import Vector,Matrix,Euler,noise
import chars,mon
from chars import P,rgb,put,ell,BVHTree
from mon import At,ct,curve,proj,bv,BASE
pi,sin,cos=math.pi,math.sin,math.cos
S1=(-1,1)
MO='mreal'if os.environ.get('LITE','1')=='1'else'mlite'
LITE=float(os.environ.get('LITE','1'))
# ---------- SDF
def _d(X,e):
    if e[0]in('c','-c'):
        a,b,ra,rb=np.array(e[1]),np.array(e[2]),e[3],e[4];ab=b-a;t=np.clip(((X-a)@ab)/max(ab@ab,1e-9),0,1);return np.linalg.norm(X-a-t[...,None]*ab,axis=-1)-(ra+(rb-ra)*t)
    if e[0]=='-':e=e[1:]
    p,r=np.array(e[0],float),np.array(e[1],float)
    q=X-p
    if len(e)>2:q=q@np.array(Euler(e[2]).to_matrix())
    k0=np.linalg.norm(q/r,axis=-1);k1=np.linalg.norm(q/(r*r),axis=-1);return k0*(k0-1)/np.maximum(k1,1e-6)
def sdf(part,k,c,E,vox=.028,sm=.045,rough=.0,dec=.55,seed=0):
    lo=np.full(3,9.);hi=-lo
    for e in E:
        if e[0]=='c':pts=[(np.array(e[1]),e[3]),(np.array(e[2]),e[4])]
        elif e[0]in('-','-c'):continue
        else:pts=[(np.array(e[0],float),max(e[1])if len(e)>2 else np.array(e[1]))]
        for p,r in pts:lo=np.minimum(lo,p-r);hi=np.maximum(hi,p+r)
    lo-=vox*3+sm*.5;hi+=vox*3+sm*.5;n=np.ceil((hi-lo)/vox).astype(int)+1
    G=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*vox for i in range(3)],indexing='ij'),-1).astype(np.float32);D=None
    for e in E:
        w=sm*(e[3]if e[0]not in('c','-c','-')and len(e)>3 else 1)
        d=_d(G,e)
        if e[0]in('-','-c'):h=np.clip(.5-.5*(D+d)/(sm*.6),0,1);D=D*(1-h)-d*h+sm*.6*h*(1-h)
        elif D is None:D=d
        else:h=np.clip(.5+.5*(D-d)/w,0,1);D=D*(1-h)+d*h-w*h*(1-h)
    if rough:
        rs=np.random.RandomState(seed+3)
        for f,a in((3.1,1),(6.7,.55),(13,.3)):
            v=np.zeros(D.shape,np.float32)
            for i in range(5):u=rs.normal(size=3);u/=np.linalg.norm(u);v+=np.sin(G@(u*f*2)+rs.uniform(0,7)+1.7*np.sin(G@(np.roll(u,1)*f*1.3)+rs.uniform(0,7)))
            D=D+v*rough*a*.3
    V,F,_,_=marching_cubes(D,0,spacing=(vox,)*3);V=V+lo
    me=bpy.data.meshes.new('s');me.from_pydata(V.tolist(),[],F[:,::-1].tolist());o=bpy.data.objects.new('s',me);bpy.context.scene.collection.objects.link(o)
    m=o.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=1;m=o.modifiers.new('d','DECIMATE');m.ratio=max(.12,dec*LITE);bpy.context.view_layer.update();chars.fromO(o,part,k,c)
def blob(part,k,c,E,vox=.035,dec=.3,sm=6,nz=0):sdf(part,k,c,E,max(.018,vox*.8),.018+.008*sm,nz*1.2,.5)
# ---------- γούνα
def card(part,c,Q,w,n0,uv=0,dark=.45,tip=1.25):
    """λωρίδα με τρίχες. Q σημεία, n0 κάθετη επιφάνειας"""
    V=[];N=[];C=[];T=[];m=len(Q)-1;c=rgb(c)if isinstance(c,str)else c
    for i,q in enumerate(Q):
        q=Vector(q);d=(Vector(Q[min(i+1,m)])-Vector(Q[max(i-1,0)])).normalized();s=d.cross(n0);s=s.normalized()if s.length>.05 else d.cross(Vector((.3,1,.2))).normalized();t=i/m;ww=w*(1-.35*t)
        nn=(n0*.8+s.cross(d)*.2*(1 if s.cross(d).dot(n0)>0 else -1)).normalized()
        for x in(-1,1):V.append(q+s*ww*x);N.append((nn+s*x*.35).normalized());C.append(c*(dark+(tip-dark)*t**.8));T.append((uv+(.015 if x<0 else .235),.99*t))
    F=[(2*i,2*i+1,2*i+3,2*i+2)for i in range(m)];P.append(dict(p=part,k='hair',c=c,V=V,F=F,s=True,N=N,C=C,T=T))
def fur(part,k,c,src,n,L,flow,w=.05,seed=1,keep=lambda v,nn:True):
    rnd=random.Random(seed);V=src['V'];F=src['F'];A=[]
    from mathutils.geometry import normal
    for f in F:a,b,d=V[f[0]],V[f[1]],V[f[2]];A.append((b-a).cross(d-a).length)
    B=BVHTree.FromPolygons(V,F);n=int(n*2.1*(LITE**.7));w=w*LITE**-.3;cc=rgb(c);ctr=sum(V,Vector())/len(V)
    for f in rnd.choices(F,weights=A,k=n):
        a,b,d=V[f[0]],V[f[1]],V[f[2]];u,v=rnd.random(),rnd.random()
        if u+v>1:u,v=1-u,1-v
        p=a+(b-a)*u+(d-a)*v;nn=(b-a).cross(d-a).normalized()
        h=B.ray_cast(p+nn*.004,nn,3)
        i=0
        # έξω ή μέσα: μονός αριθμός τομών = μέσα
        q=p+nn*.004
        while h[0]is not None and i<8:i+=1;h=B.ray_cast(h[0]+nn*.002,nn,3)
        if i%2:nn=-nn
        if not keep(p,nn):continue
        fl=flow(p);fl=fl-nn*fl.dot(nn);fl=fl.normalized()if fl.length>.01 else Vector((0,-1,0));l=L(p)*rnd.uniform(.7,1.35);j=Vector([rnd.uniform(-.22,.22)for _ in range(3)])
        d=(fl+nn*.42+j).normalized();d2=(fl+nn*.12+Vector((0,-.35,0))+j).normalized()
        a0=p-nn*.015;a1=a0+d*l*.4;a2=a1+d2*l*.35;a3=a2+(d2+Vector((0,-.25,0))).normalized()*l*.3
        card(part,cc*rnd.uniform(.75,1.3),[a0,a1,a2,a3],max(.035,w*.95)*rnd.uniform(.8,1.3),nn,rnd.randrange(4)*.25)
def hair(part,c,n,l,flow,w=.06,i=-1,seed=1,keep=lambda v,n:True,k='fur',c2=None):
    if i<0:i=max(j for j,q in enumerate(P)if q['k']!='hair'and len(q['V'])>100 and q['p']==part)
    n0=len(P);fur(part,k,c,P[i],n,(lambda p:l)if not callable(l)else l,flow,w,seed,keep)
    if c2:
        r=(rgb(c2)+1e-4)/(rgb(c)+1e-4)
        for j,q in enumerate(P[n0:]):
            if j%4==0:q['C']=[x*r for x in q['C']]
_sp=chars.spike
def spike(part,k,c,p,d,l,r,bend=(0,0,0),n=8):
    if k=='fur'and l/r>3.2:
        p=Vector(p);d=Vector(d).normalized();b=Vector(bend);a=d.cross(Vector((0,1,.01)));a=a.normalized()if a.length>.1 else Vector((1,0,0));Q=[p-d*.04]+[p+d*l*1.12*t+b*1.3*t*t for t in(.3,.65,1)];nn=a.cross(d).normalized();u=random.choice((.5,.75));cc=rgb(c)*random.uniform(.75,1.3)
        for m in(nn,(nn*.4+a*.9).normalized()):card(part,cc,Q,max(.045 if l>.12 else .012,r*1.35*(1 if l>.12 else .7)),m,u)
        return
    if k!='metal'and l<.6 and n<8:n=7
    p=Vector(p);d=Vector(d).normalized();b=Vector(bend)
    chars.tube(part,k,c,[(*(p+d*l*t+b*t*t),max(.0015,r*(1-t**1.7)*(1+.06*(i%2))))for i,t in enumerate((0,.15,.3,.45,.6,.75,.9,1)if LITE>.9 else(0,.3,.62,1))],max(n,7)if LITE>.9 else 5)
def eyes(p,y,z,x,r=.05,c='#ff2a10',tilt=.35,pupil=None,lid='#1a1210'):
    B=bv();r*=.74
    for s in S1:
        h=proj((s*x,y,z+.6),(0,0,-1),B);zz=h.z if h else z
        ell(p,'wet','#120a08',(s*x,y,zz-r*.45),(r*1.35,r*1.15,r*1.1),(0,0,s*tilt),14);ell(p,'glow',c,(s*x,y,zz+r*.42),(r*.66,r*.66,r*.26),seg=14);ell(p,'wet','#020101',(s*x,y,zz+r*.6),(r*.17,r*.56,r*.12),seg=10)
        for up in(1,-1):
            q=[]
            for i in range(7):
                a=-1+2*i/6;X=a*r*1.6;Y=up*r*(1.0 if up>0 else .8)*(1-a*a)**.6*.75;Z=zz+r*.62*(1-a*a)-r*.25;q.append((s*(x+X*cos(tilt)-Y*sin(tilt)*0),y+Y+X*sin(tilt)*.9+(r*.1 if up>0 else -r*.12),Z,r*(.34 if up>0 else .22)*(1-.55*a*a)))
            ct(p,'skin',lid,q,10,7)
def teeth(p,y,z,w,n,l,d=-1,c='#d8c9a0',dep=.0,r=.022):
    ct(p,'wet','#3a0f10',[(-w*1.08,y-d*.012,z-dep-.012,r*.9),(-w*.5,y-d*.014,z-dep*.25-.012,r*1.1),(0,y-d*.014,z-.012,r*1.1),(w*.5,y-d*.014,z-dep*.25-.012,r*1.1),(w*1.08,y-d*.012,z-dep-.012,r*.9)],12,7)
    for i in range(n):
        t=i/(n-1)*2-1;spike(p,'tooth',c,(t*w,y,z-dep*t*t),(random.uniform(-.12,.12),d,.12),l*(1.6 if i in(1,n-2)else random.uniform(.75,1.05)),r*.85,(0,0,-l*.25),6)
def handE(x,y,z,s,a,l=.3,n=4,curl=1):
    """παλάμη και δάχτυλα με κόμπους. επιστρέφει SDF και άκρα για νύχια"""
    E=[((x,y,z-.02),(a*.78,a*.55,a*.8)),((x,y+a*.4,z-a*.7),(a*.52,a*.6,a*.5))];T=[]
    for i in range(n):
        u=(i/(n-1)*2-1)if n>1 else 0;b=x+u*a*.62;w=a*.235;ll=l*(1-.13*abs(u))
        A=[(b,y+a*.02,z+a*.45),(b+u*a*.22,y+a*.18,z+a*.45+ll*.42),(b+u*a*.3,y-ll*.3*curl,z+a*.45+ll*.68),(b+u*a*.3,y-ll*.68*curl,z+a*.45+ll*.6)]
        E+=[('c',A[0],A[1],w*1.05,w*.92),('c',A[1],A[2],w*.95,w*.8),('c',A[2],A[3],w*.82,w*.62),(A[1],(w*1.18,)*3),(A[2],(w*1.0,)*3)];T.append((A[3],(u*.1,-1,-.02),w))
    A=[(x-s*a*.6,y,z-a*.1),(x-s*a*1.15,y-a*.12,z+l*.3),(x-s*a*1.1,y-l*.5,z+l*.5)];w=a*.26;E+=[('c',A[0],A[1],w*1.2,w),('c',A[1],A[2],w,w*.66)];T.append((A[2],(s*.1,-1,.1),w));return E,T
def claws(q,T,cl,k=1.9):
    for p,d,w in T:spike(q,'claw'if cl=='#121318'else'horn',cl,Vector(p)-Vector(d)*w*.55,d,w*4.2*k*.55+.05,w*.74,(0,0,-w*1.6),8)
def man(c,k='matte',sh=.62,ch=.5,be=.46,bz=.02,arm=.2,leg=.2,cl=None,foot=None,hunch=0,nz=.0,hoof=None,fl=.3,hand=None,c2=None):
    hand=hand or c;c2=c2 or c;h=hunch;lean=be<.5;E=[((0,1.7,h*.5-.02),(ch*.98,.42,.34)),((0,1.3,bz),(be*.86,.34,be*.72)),((0,1.03,0),(be*.8,.22,.29)),('c',(0,1.98,h-.02),(0,2.24,h+.14),.2,.165)]
    B=[]
    for s in S1:
        B+=[('c',(s*.09,2.2,h),(s*sh*.8,2.03,h-.04),.12,.13),('c',(s*.06,2.0,h+.2),(s*sh*.74,2.05,h+.14),.045,.05),((s*ch*.46,1.84,.25+h*.6),(ch*.5,.185,.14),(0,0,s*.22)),((s*ch*.42,1.68,.27+h*.5),(ch*.34,.1,.1)),((s*ch*.92,1.62,-.07+h*.4),(.15,.36,.2),(0,0,-s*.16)),((s*sh*.86,1.97,h),(.2,.21,.22)),((s*be*.8,1.27,bz+.03),(.1,.2,be*.45)),((s*.13,1.72,-.3+h*.5),(.15,.4,.12))]
        if lean:B+=[((s*.095,1.53-.155*i,bz+be*.66+.02*(i==1)),(.095,.078,.07))for i in range(4)]
        B+=[('c',(s*ch*.78,1.66-.1*i,.2),(s*ch*.95,1.62-.1*i,.02),.035,.03)for i in range(4)]
    if not lean:B+=[((0,1.26,bz+be*.35),(be*.72,.3,be*.6)),('-',(0,1.18,bz+be*1.02),(.035,.045,.07))]
    sdf('b',k,c,E+B,.03,.05,nz)
    for s,q in((-1,'l'),(1,'r')):
        x=s*(sh+.16);a=arm;z=h
        A=[((x,1.93,z),(a*1.18,.25,a*1.25)),((x+s*.05,1.8,z+.1),(a*.7,.2,a*.6)),((x+s*.07,1.62,z+a*.42),(a*.68,.2,a*.62)),((x+s*.12,1.64,z-a*.42),(a*.7,.25,a*.62)),('c',(x+s*.06,1.8,z),(x+s*.12,1.36,z+.03),a*.62,a*.5),((x+s*.12,1.37,z-.03),(a*.5,.09,a*.55)),((x+s*.12+s*a*.36,1.22,z+.13),(a*.52,.22,a*.55)),((x+s*.12-s*a*.3,1.18,z+.16),(a*.5,.23,a*.55)),('c',(x+s*.12,1.3,z+.08),(x+s*.12,.93,z+.27),a*.6,a*.44)]
        H,T=handE(x+s*.12,.82,z+.36,s,a*.98,fl,4)
        if hand==c:sdf(q,k,c,A+H,.024,.035,nz)
        else:sdf(q,k,c,A,.028,.035,nz);sdf(q,k if k=='metal'else'skin',hand,[('c',(x+s*.12,.98,z+.25),(x+s*.12,.86,z+.32),a*.44,a*.5)]+H,.02,.026,.0)
        if cl:claws(q,T,cl)
        else:
            for p,d,w in T:ell(q,'horn','#3a2c22',Vector(p)+Vector((0,0,w*.6)),(w*.6,w*.7,w*.35),seg=8)
        q='fl'if s<0 else'fr';x=s*.29;g=leg
        L=[((x,.94,-.07),(g*1.15,.24,g*1.2)),((x*1.2,.72,.08),(g*.75,.28,g*.78)),((x*.88,.7,.08),(g*.65,.26,g*.7)),((x*1.05,.72,-.12),(g*.85,.27,g*.68)),((x*1.08,.47,.1),(g*.55,.1,g*.5))]
        if hoof:L+=[('c',(x*1.08,.5,.07),(x*1.1,.3,-.12),g*.6,g*.45),((x*1.1,.36,-.09),(g*.5,.12,g*.55)),('c',(x*1.1,.3,-.12),(x*1.1,.1,.02),g*.42,g*.5)]
        else:L+=[('c',(x*1.08,.5,.06),(x*1.1,.14,-.02),g*.6,g*.4),((x*1.14,.34,-.08),(g*.5,.19,g*.55)),((x*1.02,.33,-.07),(g*.42,.17,g*.5))]
        fc=foot or hand;Fo=[]
        if not hoof:
            Fo=[('c',(x*1.1,.12,-.06),(x*1.13,.1,g*.95),g*.46,g*.42)]+[('c',(x*1.13+u*g*.62,.075,g*.9),(x*1.13+u*g*.8,.06,g*1.65-.05*abs(u)),g*.27,g*.22)for u in(-1,-.33,.33,1)]
        if fc==c2 and Fo:sdf(q,k,c2,L+Fo,.026,.035,nz)
        else:
            sdf(q,k,c2,L,.028,.035,nz)
            if Fo:sdf(q,k if k=='metal'else'skin',fc,[('c',(x*1.1,.24,-.02),(x*1.1,.12,-.02),g*.42,g*.44)]+Fo,.022,.03)
        if hoof:
            for u in S1:sdf(q,'horn',hoof,[('c',(x*1.1+u*.065,.05,.1),(x*1.1+u*.05,.17,.0),.075,.06),((x*1.1+u*.065,.035,.09),(.07,.035,.11))],.02,.03)
        elif cl:
            for u in(-1,-.33,.33,1):spike(q,'horn',cl,(x*1.13+u*g*.8,.075,g*1.68),(u*.15,-.18,1),.17,.036,(0,-.05,0),7)
    return dict(b=(0,0,0),h=(0,2.12,.08+h),j=(0,2.18,.2+h),l=(-sh-.16,1.95,h),r=(sh+.16,1.95,h),fl=(-.29,.9,0),fr=(.29,.9,0))
def quad(c,h=1.15,L=.75,W=.42,k='fur',leg=.17,cl='#17151a',paw=None,rump=1.0,ch=1.0,nz=0,hoof=False):
    E=[((0,h-.02,L*.42),(W*.86*ch,.45*ch,.6)),((0,h+.04,-L*.25),(W*.72,.33,.5)),((0,h+.03,-L*.82),(W*.78*rump,.36*rump,.38)),('c',(0,h+.12,L*.8),(0,h+.4,L*1.25),.33*ch,.25),((0,h-.12,L*.95),(W*.6,.3,.26)),('c',(0,h+.38*ch,L*.5),(0,h+.33,-L*.7),.09,.1)]
    for s in S1:E+=[((s*W*.66,h+.14,L*.74),(.12,.34,.22),(-.25,0,-s*.18)),((s*W*.6,h+.05,-L*.72),(.16,.28,.28))]+[('c',(s*W*.72,h+.16,L*.3-.13*i),(s*W*.66,h-.24,L*.38-.13*i),.03,.025)for i in range(5)]
    sdf('b',k,c,E,.034,.05,nz)
    for z,A in((L*.85,('l','r')),(-L*.85,('fl','fr'))):
        for s,q in zip(S1,A):
            x=s*W*.8;g=leg;y=h
            if hoof:M=[((x,h-.1,z),(g*1.2,.36,g*1.45)),('c',(x,h*.7,z),(x*1.03,h*.36,z+(-.06 if z<0 else .03)),g*1.0,g*.78),((x*1.03,h*.38,z+(.05 if z>0 else -.03)),(g*.8,.1,g*.8)),('c',(x*1.03,h*.36,z),(x*1.03,.12,z+.02),g*.76,g*.86),((x*1.03,.09,z+.05),(g*1.05,.1,g*1.15))]
            elif z>0:M=[((x*.98,h-.04,z),(g*.95,.3,g*1.5),(.2,0,0)),((x*1.05,h*.66,z-.08),(g*.7,.2,g*.85)),('c',(x,h*.72,z-.03),(x*1.05,h*.48,z-.09),g*.75,g*.6),('c',(x*1.05,h*.5,z-.09),(x*1.05,h*.2,z+.0),g*.62,g*.42),((x*1.08,h*.42,z-.05),(g*.55,.15,g*.6)),((x*1.05,h*.19,z+.01),(g*.46,.07,g*.48)),('c',(x*1.05,h*.18,z),(x*1.05,.12,z+.08),g*.42,g*.5)]
            else:M=[((x*.95,h-.1,z+.03),(g*1.0,.36,g*1.9),(-.35,0,0)),((x*1.0,h*.56,z+.2),(g*.62,.12,g*.65)),('c',(x*1.0,h*.6,z+.16),(x*1.05,h*.34,z-.2),g*.72,g*.4),((x*1.02,h*.5,z-.02),(g*.55,.15,g*.6)),((x*1.05,h*.34,z-.22),(g*.36,.07,g*.42)),('c',(x*1.05,h*.34,z-.2),(x*1.05,.12,z-.03),g*.4,g*.44)]
            zz=z+(.1 if z>0 else 0)
            if not hoof:
                M+=[((x*1.05,.11,zz+.02),(g*.75,.095,g*.85))]
                for u in(-1,-.36,.36,1):M+=[('c',(x*1.05+u*g*.55,.11,zz+g*.5),(x*1.05+u*g*.72,.065,zz+g*1.35-.03*abs(u)),g*.32,g*.27)]
            sdf(q,k,c,M,.026,.034,nz)
            for u in((-1,0,1)if hoof else(-1,-.36,.36,1)):
                if hoof:ell(q,'horn',cl,(x*1.03+u*g*.62,.06,z+.05+g*1.0),(g*.33,.065,g*.24),seg=10)
                else:spike(q,'horn',cl,(x*1.05+u*g*.72,.085,zz+g*1.42),(u*.15,-.25,1),.17,.032,(0,-.07,0),7)
    return dict(b=(0,0,0),h=(0,h+.4,L*1.25),j=(0,h+.4,L*1.25),l=(-W*.8,h,L*.85),r=(W*.8,h,L*.85),fl=(-W*.8,h,-L*.85),fr=(W*.8,h,-L*.85))
def ear(p,k,c,x,y,z,s,l,w,out=.35):
    d=Vector((s*out,1,-.12)).normalized();a=Vector((x,y,z));T=a+d*l;sd=Vector((d.y,-d.x,0)).normalized()
    sdf(p,k,c,[('c',tuple(a+sd*w*u*.55),tuple(T+sd*w*u*.02),w*.42,.012)for u in(-1,0,1)]+[('-c',tuple(a+d*l*.15+Vector((0,0,w*.55))),tuple(a+d*l*.78+Vector((0,0,w*.3))),w*.42,w*.12)],.016,.03)
def wolfh(c,p='h',j='j',eye='#ff2a10',k='fur',sn=1.,ear_=.34,c2=None,fr=70,dark='#0c0a0c',**kw):
    ear_=kw.get('ear',ear_)
    E=[((0,.02,-.05),(.2,.19,.25)),('c',(0,-.0,.12),(0,-.045,.54*sn),.135,.082),((0,.045,.3*sn),(.06,.05,.22*sn)),((0,-.05,.5*sn),(.085,.07,.09))]
    for s in S1:E+=[((s*.105,.115,.135),(.075,.04,.09),(0,0,-s*.35)),((s*.15,-.03,.05),(.085,.115,.16)),((s*.06,-.065,.42*sn),(.055,.06,.13*sn)),('-',(s*.115,.066,.215),(.05,.032,.05))]+[('c',(s*.03,.045-.012*i,.24*sn+.07*i),(s*.1,.0-.012*i,.21*sn+.075*i),.012,.01)for i in range(3)]
    sdf(p,k,c,E,.017,.03)
    if fr:hair(p,c,fr*3,.13,lambda q:Vector((q.x*1.3,-.15,-1)),.045,keep=lambda v,n:v.z<.17,k=k,c2=c2)
    sdf(p,'wet',dark,[((0,.0,.585*sn),(.052,.038,.04)),('-',(.026,-.006,.62*sn),(.014,.012,.03)),('-',(-.026,-.006,.62*sn),(.014,.012,.03))],.009,.014);eyes(p,.066,.2,.113,.044,eye,.42,lid='#0c0a0b')
    for s in S1:
        if ear_:ear(p,k,c,s*.145,.14,-.08,s,ear_*.85,.13)
        ct(p,'wet','#160a0b',[(s*.13,-.075,.1,.016),(s*.095,-.115,.3*sn,.018),(s*.075,-.118,.5*sn,.016),(s*.02,-.1,.585*sn,.012)],10,6)
        for i in range(8):t=i/7;spike(p,'tooth','#d8caa4',(s*(.07+.035*t),-.112,(.555-.4*t)*sn),(s*.08,-1,.08),(.05,.14,.045,.05,.06,.07,.055,.04)[i],(.012,.021,.013,.015,.018,.02,.018,.014)[i],(0,0,-.03 if i==1 else 0),6)
    n=len(P);sdf(j,k,c,[('c',(0,-.01,.0),(0,-.015,.47*sn),.085,.05),((0,0,-.02),(.13,.08,.12)),('-',(0,.055,.28*sn),(.05,.035,.24*sn))],.016,.025);ct(j,'wet','#6d1a20',[(0,.03,.05,.045),(0,.045,.3*sn,.05),(.015,.02,.47*sn,.042),(.03,-.07,.54*sn,.026),(.03,-.12,.54*sn,.006)],14,10)
    for s in S1:
        for i in range(7):t=i/6;spike(j,'tooth','#d8caa4',(s*(.045+.035*t),.025,(.49-.36*t)*sn),(s*.1,1,.05),(.045,.115,.04,.045,.05,.055,.04)[i],(.011,.019,.012,.014,.016,.017,.014)[i],(0,0,-.02),6)
    for q in P[n:]:
        R=mon.M4((0,-.13,.0),(.4,0,0));q['V']=[R@v for v in q['V']]
        if'N'in q:q['N']=[R.to_3x3()@v for v in q['N']]
def lionh(c,mane,p='h',j='j',eye='#ffb21c',horn=False,m2=None):
    E=[((0,.04,-.04),(.23,.2,.25)),('c',(0,.05,.1),(0,-.0,.36),.115,.09),((0,-.07,.3),(.125,.085,.13)),((0,-.02,.2),(.17,.12,.16))]
    for s in S1:E+=[((s*.12,.125,.16),(.09,.042,.08),(0,0,-s*.3)),((s*.17,-.03,.08),(.09,.1,.13)),((s*.065,-.085,.36),(.07,.062,.075)),('-',(s*.115,.07,.24),(.052,.034,.05))]+[('c',(s*.03,.06-.015*i,.22+.045*i),(s*.1,.015-.012*i,.2+.045*i),.012,.01)for i in range(3)]
    K='fur'if c!='#1f6f86'else'scale';sdf(p,K,c,E,.018,.032)
    if K=='fur':hair(p,c,190,.08,lambda q:Vector((q.x*1.5,q.y*.8,-1)),.035,keep=lambda v,n:v.z<.3)
    sdf(p,'wet','#2a0f0d',[((0,.02,.435),(.06,.026,.03)),((0,-.01,.44),(.03,.03,.025)),('-',(.032,.008,.46),(.013,.012,.03)),('-',(-.032,.008,.46),(.013,.012,.03))],.009,.014);eyes(p,.07,.27,.113,.046,eye,.32)
    for r in range(7):
        for i in range(26):
            a=2*pi*i/26+r*.24+random.uniform(-.1,.1);R=.24+.018*r;z=.06-.075*r;l=(.3+.075*r)*random.uniform(.75,1.3)
            spike(p,'fur',mane if(i+r)%3 else(m2 or c),(R*cos(a),R*sin(a)-.02,z),(cos(a),sin(a)-.3,-.3-.18*r),l,.055,(0,-.2,-.1),6)
    for s in S1:
        sdf(p,K,c,[((s*.2,.21,-.0),(.075,.085,.04)),('-',(s*.2,.21,.04),(.045,.055,.035))],.016,.025);ct(p,'wet','#160a0b',[(s*.15,-.1,.16,.016),(s*.1,-.145,.34,.018),(s*.01,-.12,.42,.012)],8,6)
        for i,(l,r)in enumerate(((.05,.013),(.2,.03),(.05,.016),(.06,.018),(.07,.02),(.05,.017))):t=i/5;spike(p,'tooth','#dccfa8',(s*(.045+.075*t),-.135,.385-.2*t),(s*.05,-1,.08),l,r,(0,0,-.05 if i==1 else 0),7)
    n=len(P);sdf(j,K,c,[('c',(0,-.02,.02),(0,-.03,.27),.11,.075),((0,0,-.01),(.17,.09,.11)),((0,-.07,.27),(.06,.05,.06)),('-',(0,.05,.17),(.075,.04,.16))],.017,.028);ct(j,'wet','#6d1a20',[(0,.0,.0,.05),(0,.02,.15,.065),(0,.01,.28,.045),(0,-.01,.32,.01)],12,10)
    for s in S1:
        for i,(l,r)in enumerate(((.04,.012),(.15,.026),(.045,.015),(.055,.017),(.05,.016))):t=i/4;spike(j,'tooth','#dccfa8',(s*(.035+.075*t),.02,.3-.2*t),(s*.06,1,.08),l,r,(0,0,-.03),7)
    for i in range(16):a=pi*i/15;spike(j,'fur',mane,(cos(a)*.1,-.09,.08+.16*sin(a)),(cos(a)*.4,-1,.0),.26,.05,n=5)
    for q in P[n:]:
        R=mon.M4((0,-.17,.05),(.42,0,0));q['V']=[R@v for v in q['V']]
        if'N'in q:q['N']=[R.to_3x3()@v for v in q['N']]
def fem(c,cloth,p='b',y=1.35,k2='matte',cl='#1b1016',s=1.,h=True,arms=True):
    E=[((0,y+.05,0),(.215,.19,.165)),((0,y+.33,.0),(.155,.24,.12)),((0,y+.6,-.01),(.225,.2,.145)),('c',(0,y+.76,-.01),(0,y+1.0,.03),.072,.066),((0,y+.02,.06),(.14,.14,.12))]
    for s in S1:E+=[('c',(s*.04,y+.78,.05),(s*.26,y+.79,-.0),.022,.026),((s*.27,y+.74,-.02),(.085,.09,.09)),('c',(s*.05,y+.84,-.03),(s*.22,y+.77,-.04),.05,.05),((s*.1,y+.56,.1),(.105,.1,.085)),((s*.2,y+.5,-.03),(.06,.2,.09))]+[((s*.045,y+.4-.1*i,.115),(.042,.045,.022))for i in range(3)]
    sdf(p,'skinf',c,E,.021,.04)
    sdf(p,'metal'if k2=='metal'else k2,cloth,[((.1,y+.56,.108),(.122,.112,.1)),((-.1,y+.56,.108),(.122,.112,.1)),((0,y+.5,.0),(.225,.1,.155)),((0,y+.4,.0),(.19,.09,.14))],.02,.03)
    if arms:
        for d,q in((-1,'l'),(1,'r')):
            x=d*.3;W=(x+d*.17,y+.05,.42);H,T=handE(W[0],W[1]-.01,W[2]+.07,d,.082,.2,4)
            sdf(q,'skinf',c,[((x-d*.0,y+.73,-.02),(.085,.1,.09)),('c',(x+d*.02,y+.7,-.02),(x+d*.2,y+.33,-.01),.07,.052),((x+d*.12,y+.52,.02),(.055,.13,.055)),('c',(x+d*.2,y+.33,-.01),W,.056,.036),((x+d*.2,y+.24,.1),(.052,.07,.1)),('c',W,(W[0],W[1],W[2]+.05),.036,.045)]+H,.015,.02);claws(q,T,cl,2.2)
def girlh(c,eye='#e8ff3a',p='h',j='j',lip='#7c1420',fang=True,cap=None):
    E=[((0,.065,-.03),(.142,.165,.165)),((0,-.03,.055),(.108,.15,.1)),((0,-.15,.095),(.045,.032,.04)),('c',(0,.05,.135),(0,-.04,.178),.014,.02),((0,-.048,.168),(.027,.016,.02)),('c',(0,-.15,-.02),(0,-.3,-.05),.075,.07),((0,.12,.09),(.1,.07,.07)),((0,-.09,.13),(.045,.04,.04))]
    for s in S1:E+=[((s*.078,-.022,.1),(.045,.03,.045)),('c',(s*.02,.062,.15),(s*.095,.075,.115),.017,.014),((s*.018,-.05,.168),(.014,.012,.016)),('c',(s*.1,-.08,.02),(s*.03,-.145,.09),.035,.028),((s*.142,.0,-.02),(.018,.04,.028)),('-',(s*.056,.026,.168),(.036,.021,.03))]
    sdf(p,'skinf',c,E,.0125,.02);eyes(p,.026,.15,.056,.033,eye,.22,'#0a0a0a',lid='#2a1518')
    if cap:sdf(p,'fur',cap,[((0,.09,-.05),(.155,.165,.165)),((.12,.02,-.07),(.05,.15,.1)),((-.12,.02,-.07),(.05,.15,.1)),('-',(0,-.075,.2),(.112,.17,.14))],.02,.03);hair(p,cap,170,.16,lambda q:Vector((q.x*.6,-.9,-.7)),.04,keep=lambda v,n:v.z<(.02 if v.y>.12 else .06))
    ell(j,'wet','#1c0508',(0,-.098,.158),(.036,.016,.014),seg=12)
    ct(j,'wet',lip,[(-.044,-.095,.146,.004),(-.018,-.083,.17,.0085),(0,-.087,.174,.007),(.018,-.083,.17,.0085),(.044,-.095,.146,.004)],14,7);ct(j,'wet',lip,[(-.042,-.097,.146,.004),(0,-.116,.168,.011),(.042,-.097,.146,.004)],12,7)
    if fang:
        for s in S1:spike(j,'tooth','#e6dcc0',(s*.02,-.087,.168),(0,-1,.05),.034,.0055,n=6)
def snakeh(c,p,j,eye='#ffc21c',b='#c9b46a'):
    E=[((0,.0,-.02),(.17,.105,.2)),('c',(0,.0,.12),(0,-.02,.4),.1,.068),((0,.05,.12),(.09,.05,.2))]
    for s in S1:E+=[((s*.125,-.015,-.04),(.085,.08,.15)),((s*.1,.085,.13),(.05,.032,.09),(0,s*.25,0)),('-',(s*.127,.05,.18),(.035,.026,.04)),('-',(s*.035,.03,.475),(.012,.01,.02))]
    sdf(p,'scale',c,E,.017,.028);eyes(p,.052,.17,.112,.036,eye,.35,lid='#10170f')
    for s in S1:
        for i,l in enumerate((.05,.17,.045,.05,.045,.04)):spike(p,'tooth','#dccfa8',(s*(.05+.012*i),-.07,.44-.06*i),(s*.08,-1,.12),l,.017 if i==1 else .011,(0,0,-.05 if i==1 else 0),6)
        spike(p,'horn',b,(s*.12,.07,-.1),(s*.55,.4,-1),.24,.035,(0,.07,0),7);spike(p,'horn',b,(s*.05,.095,-.1),(s*.2,.55,-1),.2,.03,(0,.06,0),7);spike(p,'horn',b,(s*.17,-.0,-.1),(s*.8,.05,-1),.16,.026,(0,.03,0),6)
    n=len(P);sdf(j,'scale',c,[('c',(0,0,.0),(0,.0,.4),.1,.055),('-',(0,.055,.22),(.06,.035,.2))],.016,.022);ct(j,'wet','#5a141a',[(0,.02,.05,.03),(0,.045,.32,.022),(0,.05,.46,.013)],8,8)
    for s in S1:
        ct(j,'wet','#5a141a',[(0,.05,.45,.011),(s*.02,.04,.54,.008),(s*.06,.05,.62,.002)],6,5)
        for i in range(4):spike(j,'tooth','#dccfa8',(s*.05,.025,.4-.07*i),(s*.05,1,.05),.06 if i==0 else .035,.01,n=6)
    for q in P[n:]:R=mon.M4((0,-.075,.0),(.42,0,0));q['V']=[R@v for v in q['V']]
def ogre(c,one=False,eye='#ffd23a',lidc='#3a1a14',tusk=0,brow=None,old=False,p='h',j='j'):
    '''ανθρώπινο βαρύ πρόσωπο'''
    E=[((0,.09,-.04),(.205,.2,.215)),((0,-.03,.06),(.165,.19,.15)),('c',(0,.06,.19),(0,-.045,.275),.03,.045),((0,-.055,.26),(.05,.036,.045)),((0,.14,.13),(.16,.08,.1)),((0,-.125,.17),(.085,.05,.075)),('c',(0,-.1,-.05),(0,-.34,-.08),.15,.17)]
    for s in S1:E+=[('c',(s*.03,.1,.225),(s*.16,.115,.15),.034,.028),((s*.125,-.03,.15),(.06,.042,.06)),((s*.045,-.06,.25),(.028,.024,.03)),('-',(s*.024,-.085,.275),(.014,.014,.02)),('c',(s*.165,-.09,.0),(s*.06,-.21,.13),.055,.045),((s*.215,.01,-.03),(.022,.07,.05),(0,-s*.3,s*.15)),((s*.215,-.05,-.02),(.018,.025,.025)),('c',(s*.06,-.045,.235),(s*.115,-.14,.165),.016,.014)]
    E+=[('c',(-.09,.165+.03*i,.2-.02*i),(.09,.165+.03*i,.2-.02*i),.013,.013)for i in range(3)]
    if one:E+=[('-',(0,.075,.25),(.085,.06,.07)),('c',(-.13,.12,.2),(0,.155,.27),.032,.035),('c',(.13,.12,.2),(0,.155,.27),.032,.035)]
    else:E+=[('-',(s*.075,.055,.225),(.043,.028,.045))for s in S1]
    sdf(p,'skin',c,E,.0145,.022)
    if one:
        ell(p,'wet','#c9b58e',(0,.075,.17),(.088,.08,.085),seg=24);ell(p,'wet','#7a3f12',(0,.07,.238),(.04,.04,.022),seg=18);ell(p,'wet','#050202',(0,.07,.25),(.018,.02,.013),seg=12)
        for a in range(9):t=a*.7+.3;ct(p,'wet','#7a1410',[(cos(t)*.08,.075+sin(t)*.07,.205,.0025),(cos(t+.15)*.055,.075+sin(t+.15)*.05,.243,.0018),(cos(t)*.044,.075+sin(t)*.04,.247,.0008)],6,4)
        for u,w in((1,.022),(-1,.016)):ct(p,'skin',lidc if u<0 else c,[(-.105,.07,.195,.008),(-.055,.075+u*.048,.24,w),(0,.075+u*(.05 if u>0 else .062),.258,w),(.055,.075+u*.048,.24,w),(.105,.07,.195,.008)],14,8)
    else:eyes(p,.055,.19,.075,.045,eye,.3,lid=lidc)
    if brow:
        for s in S1:
            for i in range(26):t=i/25;spike(p,'fur',brow,(s*(.02+.15*t)if not one else s*.14*t,(.13 if not one else .17)+.035*sin(t*2.4)*(1 if not one else -.6),(.262 if not one else .29)-.1*t*t),(s*(.5+t),.55-.3*t,.5),.075,.02,(0,-.02,0),5)
    n=len(P);sdf(j,'skin',c,[((0,-.225,.12),(.105,.05,.09)),((0,-.245,.18),(.06,.045,.045)),('c',(-.12,-.17,.03),(-.05,-.23,.15),.045,.04),('c',(.12,-.17,.03),(.05,-.23,.15),.045,.04)],.0145,.024)
    ell(j,'wet','#1a0505',(0,-.172,.17),(.095,.035,.06),seg=14)
    ct(j,'skin','#33170f',[(-.1,-.16,.165,.01),(-.045,-.138,.222,.018),(0,-.143,.235,.016),(.045,-.138,.222,.018),(.1,-.16,.165,.01)],14,8);ct(j,'skin','#33170f',[(-.098,-.168,.165,.01),(-.05,-.2,.212,.018),(0,-.208,.226,.02),(.05,-.2,.212,.018),(.098,-.168,.165,.01)],14,8)
    teeth(p,-.142,.215,.075,7,.034,-1,dep=.035,c='#b9a56f',r=.0125);teeth(j,-.198,.205,.07,6,.032,1,dep=.03,c='#b9a56f',r=.0125)
    if tusk:
        for s in S1:spike(j,'tooth','#dccfa8',(s*.078,-.2,.2),(s*.18,1,.22),tusk,.024,(s*.02,0,-.03),9)
def beard(c,n=60,l=.3,p='j',y=-.23,w=.13):
    for i in range(n):a=pi*random.random();u=random.random();spike(p,'fur',c,(cos(a)*w*(1-.2*u),y-.02*u+.07*(1-sin(a)),.05+.13*sin(a)*(1-.35*u)),(cos(a)*.35,-1,.18*sin(a)),l*random.uniform(.7,1.2)*(.6+.4*sin(a)),.045,(0,0,-.05),5)
mon.ogre=ogre;mon.beard=beard;mon.ear=ear;mon.sdf=sdf
def icon():
    pv={'b':(0,0,0),'h':(0,2.1,.45),'j':(0,1.95,.6),'l':(-.95,1.9,.12),'r':(.95,1.9,.12),'fl':(-.4,.85,0),'fr':(.4,.85,0)};C='#0a0a0d';C2='#15161c'
    R=random.Random(11)
    def coat(part,i,n,l,w,flow,keep=lambda v,n:True,seed=1):
        q=P[i];n0=len(P);fur(part,'fur',C,q,n,l if callable(l)else(lambda p:l),flow,w,seed,keep)
        for j,k in enumerate(P[n0:]):
            u=R.choice((.5,.5,.75,.75,0,.25));k['T']=[(t[0]%.25+u,t[1])for t in k['T']]
            m=.6+R.random()*.6 if j%6 else 1.5;k['C']=[c*m for c in k['C']]
    sdf('b','fur',C,[((0,1.5,-.05),(.78,.6,.5)),((0,1.0,0),(.58,.5,.42)),((0,1.98,-.12),(.74,.36,.44)),('c',(0,2.0,.0),(0,2.2,.42),.46,.36)]+[((s*.72,1.95,.02),(.32,.32,.32))for s in S1],.045,.1);b=len(P)-1
    coat('b',b,560,lambda p:.4+.25*max(0,p.y-1.2),.1,lambda p:Vector((p.x*.5,-1,-.35 if p.z<.2 else .12)))
    coat('b',b,150,.62,.13,lambda p:Vector((p.x*.9,-.35,-1)),lambda v,n:v.y>1.85 and v.z<.25,3)
    for s in S1: # τούφες που πετάγονται στους ώμους
        for i in range(26):
            a=R.random();p=(s*(.25+.85*a),2.3-.36*a*a+R.uniform(-.05,.05),-.12+R.uniform(-.2,.22));card('b',rgb(C2)*R.uniform(.5,1.2),[p,(p[0]+s*.14,p[1]+.12,p[2]-.1),(p[0]+s*.36,p[1]+.16,p[2]-.26),(p[0]+s*.6,p[1]+.1+R.uniform(-.05,.1),p[2]-.42)],.095,Vector((s*.2,1,.35)).normalized(),R.choice((.5,.75)))
    with At((0,2.32,.55),(.16,0,0),1.08):
        sdf('h','fur',C,[((0,.06,0),(.3,.34,.31)),((0,-.12,.12),(.22,.26,.24)),((0,.12,.2),(.24,.1,.13)),('c',(0,.1,.31),(0,-.3,.33),.05,.07)]+[('c',(s*.02,.06,.335),(s*.24,.17,.21),.045,.04)for s in S1]+[('-',(s*.13,.03,.33),(.085,.035,.05),(0,0,s*.45))for s in S1],.022,.04);h=len(P)-1
        coat('h',h,210,.3,.062,lambda p:Vector((p.x*1.5,-1,.0)),lambda v,n:v.z>.0 and v.y<-.075+.35*max(0,abs(v.x)-.12))
        coat('h',h,170,.3,.075,lambda p:Vector((p.x*.9,.75,-1)),lambda v,n:v.z<.12 and v.y>-.15,2)
        coat('h',h,120,.17,.05,lambda p:Vector((p.x*1.2,1.5,-.1)),lambda v,n:v.z>.05 and v.y>.17+.25*abs(v.x),4)
        for i in range(74): # το στέμμα από φλόγες, γέρνει όπως στο εικονίδιο
            a=-1.5+3.0*i/73+R.uniform(-.08,.08);z=R.uniform(-.2,.2);l=(.34+.34*math.exp(-((a+.12)/.22)**2)+.2*math.exp(-((a-.75)/.16)**2))*R.uniform(.75,1.12);d=Vector((sin(a),cos(a),-.25+z));p=Vector((sin(a)*.27,.1+cos(a)*.27,z));sw=Vector((-.12+.05*sin(i*2.1),.02,0))
            for m in(Vector((0,.15,1)),Vector((cos(a),-sin(a),.5)).normalized()):card('h',rgb(C2)*R.uniform(.4,1.1),[p-d*.08,p+d*l*.35+sw*.5,p+d*l*.72+sw*.6,p+d*l*1.05-sw*.9],.105,m,R.choice((.5,.75)))
        for s in S1:
            def eye(k,cc,g,z,n=9):
                V=[];F=[]
                for i in range(n):
                    t=i/(n-1);x=.05+.235*t;m=.0+.135*t**1.25;up=.034*sin(pi*t)**.8*g*(1.0-.25*t);dn=.046*sin(pi*t)**.75*g
                    zz=.425-.36*max(0,x-.05)**1.6*2.0+z
                    V+=[(s*x,.0+m+up,zz-.004),(s*x,.0+m-dn,zz+.004)]
                for i in range(n-1):F.append((2*i,2*i+1,2*i+3,2*i+2))
                me=bpy.data.meshes.new('e');me.from_pydata(V+[(a,b,c-.03)for a,b,c in V],[],F+[tuple(2*n+x for x in f)[::-1]for f in F]);put('h',k,cc,me)
            eye('glow','#e80800',1.45,.0);eye('glow','#ff2a12',.95,.006);eye('glow','#ffd9b8',.36,.011)
            for i in range(16): # τρίχες πάνω από το μάτι: θυμωμένο φρύδι
                t=i/15;x=.03+.24*t;card('h',rgb(C)*R.uniform(.5,1.4),[(s*(x-.03),.075+.14*t,.38-.5*max(0,x-.05)**1.6*2),(s*(x+.02),.062+.15*t,.45-.5*max(0,x-.05)**1.6*2),(s*(x+.09),.075+.165*t,.44-.6*max(0,x-.05)**1.6*2)],.02,Vector((s*.3,.4,1)).normalized(),R.choice((.5,.75)))
    ell('j','fur',C,(0,1.98,.72),(.1,.08,.08),seg=8)
    for s,q in((-1,'l'),(1,'r')):
        x=s*.95
        sdf(q,'fur',C,[((x,1.92,.08),(.31,.32,.32)),('c',(x+s*.05,1.85,.05),(x+s*.2,1.3,.2),.24,.15),('c',(x+s*.2,1.32,.18),(x+s*.2,.98,.5),.15,.125)],.035,.07);i=len(P)-1
        coat(q,i,210,lambda p:.42 if p.y>1.4 else .27,.095,lambda p:Vector((s*.35,-1,-.25)),lambda v,n:v.y>1.02,5)
        a=.25;W=(x+s*.2,.93,.62);E=[('c',(x+s*.2,1.05,.45),W,.12,.15),((W[0],W[1],W[2]+.03),(.2,.105,.19)),((W[0],W[1]-.05,W[2]-.02),(.16,.09,.15))]
        for j,(u,l)in enumerate(((-1.25,.9),(-.42,1.12),(.42,1.08),(1.2,.84))):
            b=W[0]+u*.125;K=[(b,W[1]+.02,W[2]+.13,.085),(b+u*.06,W[1]+.17*l,W[2]+.33*l,.092),(b+u*.095,W[1]+.12*l,W[2]+.47*l,.07),(b+u*.115,W[1]-.03*l,W[2]+.6*l,.083),(b+u*.115,W[1]-.24*l,W[2]+.66*l,.056),(b+u*.095,W[1]-.44*l,W[2]+.62*l,.028),(b+u*.07,W[1]-.62*l,W[2]+.5*l,.004)]
            Q=curve(K,16);E+=[('c',m[:3],n[:3],m[3],n[3])for m,n in zip(Q,Q[1:])]
            E+=[('-c',(m[0]-.09,m[1]+.0,m[2]),(m[0]+.09,m[1]+.0,m[2]),.0,.0)for m in()]
        K=[(W[0]-s*.13,W[1]-.02,W[2]+.02,.085),(W[0]-s*.27,W[1]+.0,W[2]+.17,.078),(W[0]-s*.32,W[1]-.1,W[2]+.33,.07),(W[0]-s*.29,W[1]-.27,W[2]+.4,.042),(W[0]-s*.24,W[1]-.42,W[2]+.33,.004)];Q=curve(K,14);E+=[('c',m[:3],n[:3],m[3],n[3])for m,n in zip(Q,Q[1:])]
        sdf(q,'claw','#14141a',E,.0165,.022,.012,.6);q2='fl'if s<0 else'fr';y=s*.4
        sdf(q2,'fur',C,[((y,.82,0),(.3,.34,.31)),('c',(y,.7,.05),(y*1.1,.2,-.02),.22,.14)],.035,.07);coat(q2,len(P)-1,90,.32,.09,lambda p:Vector((s*.2,-1,-.2)),lambda v,n:v.y>.2,8)
        E=[('c',(y*1.1,.2,-.03),(y*1.12,.12,.16),.14,.13)]
        for u in(-1,0,1):K=[(y*1.12+u*.1,.12,.2,.075),(y*1.12+u*.16,.15,.36,.07),(y*1.12+u*.19,.08,.52,.045),(y*1.12+u*.19,.015,.64,.004)];Q=curve(K,8);E+=[('c',m[:3],n[:3],m[3],n[3])for m,n in zip(Q,Q[1:])]
        sdf(q2,'claw','#14141a',E,.018,.022,.01,.6)
    return pv
def horn(p,c,s,B,ri=True,n=16):
    Q=curve([(s*x,y,z,r)for x,y,z,r in B],n*(3 if LITE>.9 else 2));chars.tube(p,'horn',c,[(x,y,z,r*(1+(.05*(1-abs((i%3)-1)*2)if ri and i<n*2.4 else 0)))for i,(x,y,z,r)in enumerate(Q)],14 if LITE>.9 else 8)
def ct2(p,k,c,B,n=14,s=10):
    big=max(b[3]for b in B)>.09;chars.tube(p,k,c,curve(B,int(n*(2 if big else 1)*(1 if LITE>.9 else .7))+1),max(5,int((max(s,20)if big else s)*(1 if LITE>.9 else .7))))
for n,f in dict(blob=blob,hair=hair,fur=fur,spike=spike,eyes=eyes,teeth=teeth,man=man,quad=quad,wolfh=wolfh,lionh=lionh,fem=fem,girlh=girlh,snakeh=snakeh,horn=horn,ct=ct2).items():setattr(mon,n,f)
def legfur(c,c2,n=70,l=.16):
    for i in[i for i,q in enumerate(P)if q['p']in('l','r','fl','fr')and q['k']=='fur'and len(q['V'])>120]:hair(P[i]['p'],c,n*2,l*.8,lambda p:Vector((0,-1,-.3)),.045,i,i,lambda v,n:v.y>.22,c2=c2)
mon.legfur=legfur
_ex=mon.At.__exit__
def ex(s,*a):
    R=s.M.to_3x3().normalized()
    for q in P[s.n:]:
        if'N'in q:q['N']=[(R@v).normalized()for v in q['N']]
    _ex(s,*a)
mon.At.__exit__=ex
# ---------- χρώμα ανά κορυφή: σκιά, κηλίδες, βρωμιά, αίμα
def finish(name,piv,out,blood=1):
    V=[];F=[]
    for q in P:
        if q['k']=='hair':continue
        n=len(V);V+=q['V'];F+=[tuple(i+n for i in f)for f in q['F']]
    B=BVHTree.FromPolygons(V,F);D=[]
    for i in range(24):y=1-2*(i+.5)/24;r=math.sqrt(1-y*y);a=i*2.39996;D.append(Vector((r*cos(a),y,r*sin(a))))
    G={};lo={}
    for q in P:
        if q['p']in('l','r'):lo[q['p']]=min(lo.get(q['p'],9),min(v.y for v in q['V']))
    import bmesh
    J=[v for q in P if q['p']=='j'and q['k']!='hair'for v in q['V']];mz=None
    if J and blood:
        zs=sorted(J,key=lambda v:-v.z)[:max(6,len(J)//4)];mz=sum(zs,Vector())/len(zs)
        for v in random.Random(7).sample(sorted(zs,key=lambda v:v.y)[:max(9,len(zs)//4)],min(7,len(zs))):
            l=random.uniform(.05,.24);chars.tube('j','wet','#3d0205',[(v.x,v.y+.01,v.z-.01,.008),(v.x,v.y-l*.5,v.z,.0045),(v.x,v.y-l*.88,v.z,.005),(v.x,v.y-l,v.z,.0095),(v.x,v.y-l-.012,v.z,.002)],6)
    EY=[]
    for q in P:
        if q['k']=='glow'and len(q['V'])<330 and name!='baba':
            m=sum(q['V'],Vector())/len(q['V']);
            if not any((m-Vector(e[1:4])).length<.05 for e in EY):EY.append([q['p'],*[round(x,3)for x in m],*[round(float(x)**(1/2.2),3)for x in q['c']],round(max((v-m).length for v in q['V']),3)])
    for q in P:
        K=(q['p'],q['k']);g=G.setdefault(K,dict(v=[],n=[],c=[],i=[],**({'t':[]}if q['k']=='hair'else{})));b0=len(g['v'])//3;pv=Vector(piv[q['p']])
        if q['k']=='hair':
            h=B.find_nearest(q['V'][0]);ao=1
            for v,n,c,t in zip(q['V'],q['N'],q['C'],q['T']):
                m=noise.noise(v*3.1)*.18+1;g['v']+=[round(x,4)for x in v-pv];g['n']+=[round(x,3)for x in n];g['c']+=[round(float(min(1,x*m)),4)for x in c];g['t']+=[round(t[0],3),round(t[1],3)]
            for f in q['F']:g['i']+=[b0+f[0],b0+f[1],b0+f[2],b0+f[0],b0+f[2],b0+f[3]]
            continue
        bm=bmesh.new();vs=[bm.verts.new(v)for v in q['V']]
        for f in q['F']:
            try:bm.faces.new([vs[i]for i in f])
            except ValueError:pass
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bmesh.ops.triangulate(bm,faces=bm.faces);bm.normal_update();bm.verts.index_update();org=q['k']in('skin','skinf','scale','fur','matte')and len(q['V'])>150
        for v in bm.verts:
            hit=tot=0
            for d in D:
                w=d.dot(v.normal)
                if w>.05:
                    tot+=w;t=B.ray_cast(v.co+v.normal*.01,d,.5)
                    if t[0]is not None:hit+=w*(1-.5*t[3]/.5)
            ao=1-.88*hit/max(tot,.01);c=q['c']
            if q['k']!='glow':
                m=1
                if org:
                    e=sum((v.co-x.other_vert(v).co).normalized().dot(v.normal)for x in v.link_edges)/max(1,len(v.link_edges)) # κοίλο ή κυρτό
                    a=noise.noise(v.co*2.3);b=noise.noise(v.co*6.1+Vector((9,2,4)));f=noise.noise(v.co*17);m=(1+.28*a+.2*b+.1*f)*min(1.35,max(.45,1+e*1.7))*(.72+.28*min(1,max(0,v.co.y/.7)))
                    if q['k']=='skin':c=c*(1+np.array([.22,-.05,-.08])*max(0,b)*1.6)
                c=np.clip(c*ao*m,0,1)
                if blood and q['k']not in('hair',):
                    w=0
                    if q['p']in lo:w=max(0,1-(v.co.y-lo[q['p']])/.42)
                    if q['p']=='j'or q['k']=='tooth':w=max(w,.68)
                    if q['p']=='h'and mz is not None:w=max(w,.72-1.5*(v.co-mz).length)
                    if q['p']=='b'and mz is not None and v.normal.z>0:w=max(w,.42-.45*abs(v.co.x-mz.x)-.22*abs(mz.y-.45-v.co.y))
                    w=max(0,min(1,(w*1.15+noise.noise(v.co*7+Vector((3,1,8)))*.9+noise.noise(v.co*19)*.4-.62)*3))*blood
                    c=c*(1-w)+np.array([.085,.004,.004])*w
            g['v']+=[round(x,4)for x in v.co-pv];g['n']+=[round(x,3)for x in v.normal];g['c']+=[round(float(x),4)for x in c]
        for f in bm.faces:g['i']+=[b0+v.index for v in f.verts]
        bm.free()
    out[name]=dict(eyes=EY,piv=piv,parts=[dict(p=p,k=k,**g)for(p,k),g in G.items()]);print(name,sum(len(g['i'])//3 for g in G.values()),'tris',flush=True);P.clear()
DK=dict(cerb=1.15,kali=1.0,kram=1.0,joro=.9,yeti=.75,skyl=.8,talos=.95,hydra=.85,fenr=.85,baba=.85,golem=.7)
SKIN={'golem':'stone','baba':'wood'}
if __name__=='__main__':
    os.makedirs(MO,exist_ok=True)
    for n in sys.argv[1:]or mon.ALL+['drak']:
        bpy.ops.wm.read_factory_settings(use_empty=True);random.seed(3);P.clear();BASE[0]=0;O={}
        try:
            if n=='drak':
                pv=icon()
                finish(n,pv,O,0);json.dump(O[n],open(MO+'/%s.json'%n,'w'),separators=(',',':'));continue
            pv=getattr(mon,n)()
            for q in P:
                if q['k']=='glow':continue
                k=DK.get(n,.8)*.36*(1.45 if n in('mino','cerb','fenr','kali','kram','joro')else 1);f=lambda c:(c*.66+c.mean()*.34)*k
                sc=q['k']=='matte'and any(np.allclose(q['c'],rgb(h))for h in mon.SCALE.get(n,[]))
                q['c']=f(q['c'])
                if'C'in q:q['C']=[f(c)*2.3+.004 for c in q['C']]
                if sc:q['k']='scale'
                elif q['k']=='matte':q['k']=SKIN.get(n,'skin')if len(q['V'])>100 or n in SKIN else'matte'
            finish(n,pv,O,0 if n in('baba',)else 1);json.dump(O[n],open(MO+'/%s.json'%n,'w'),separators=(',',':'))
        except Exception:
            import traceback;print('FAIL',n,traceback.format_exc()[-700:],flush=True)
