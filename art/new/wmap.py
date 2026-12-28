# χάρτης του κόσμου: python3 wmap.py live|burnt W SAMPLES OUT
import bpy,sys,math,random,json
import numpy as np
from mathutils import noise,Vector
BU=sys.argv[1]=='burnt';W=int(sys.argv[2]);SM=int(sys.argv[3]);OUT=sys.argv[4]
random.seed(7);R=random.Random(7)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
L=48.;HW=6.2
N=[]
for i in range(28):
    y=2.1+i*1.58;x=2.9*math.sin(i*1.02+.5)+.5*math.sin(i*2.3)
    if i==27:x,y=0,45.6
    N.append((x,y))
def reg(y):return (y-1.3)/4.74
def road(y):
    if y<=N[0][1]:return N[0][0]
    for a,b in zip(N,N[1:]):
        if a[1]<=y<=b[1]:
            t=(y-a[1])/(b[1]-a[1]);t=t*t*(3-2*t);return a[0]+(b[0]-a[0])*t
    return 0
def fb(x,y,s,o=4):return noise.fractal(Vector((x*s,y*s,3.1)),1.,2.,o)
def sm(a,b,x):t=max(0,min(1,(x-a)/(b-a)));return t*t*(3-2*t)
C=[(.055,.085,.028),(.30,.21,.065),(.075,.085,.035),(.52,.36,.17),(.30,.095,.045),(.13,.125,.06),(.075,.07,.072),(.72,.78,.86),(.12,.15,.055),(.34,.32,.31)]
AM=[.5,.3,.18,.45,1.15,.35,2.3,1.0,.3,2.2]
def nd(x,y):
    return min(math.hypot((x-a),(y-b)) for a,b in N)
def sea(x,y):   # λιμάνι δεξιά, περιοχή 5
    r=reg(y);return sm(4.75,5.15,r)*(1-sm(5.75,6.1,r))*sm(.2,1.0,(x-road(y))-1.0+.5*fb(x,y,.8,2))
def H(x,y):
    r=max(0,min(9.99,reg(y)-.5));i=int(r);t=sm(.25,.75,r-i);am=AM[i]*(1-t)+AM[min(9,i+1)]*t
    n=fb(x,y,.42,5);rd=abs(noise.noise(Vector((x*.55,y*.55,9.))));h=am*(n*.45+(1-rd*2.2)*.42)
    d=abs(x-road(y));nr=min(sm(.35,1.7,d),sm(.55,1.6,nd(x,y)));h=h*(.12+.88*nr)
    h+=am*.55*sm(3.2,6,abs(x))*(1 if am>.8 else .3)
    h+=1.9*sm(43.2,45.3,y)*(1-sm(1.3,3.8,abs(x)))
    if sm(43,44,y)>0:h+=0
    s=sea(x,y);h=h*(1-s)-.55*s
    if 2<reg(y)<3.1:h-=.22*sm(.02,.3,fb(x+9,y,.6,3))*nr
    return h
V=[];F=[];K=[];EM=[]
def add(vs,fs,col,em=0,M=None):
    o=len(V)
    for v in vs:V.append(v);K.append(col);EM.append(em)
    for f in fs:F.append([o+q for q in f])
nx,ny=170,int(170*(L+6)/(2*HW))
G=[];cols=[]
for j in range(ny+1):
    y=-1.5+(L+6)*j/ny
    for i in range(nx+1):
        x=-HW+2*HW*i/nx;h=H(x,y);G.append((x,y,h))
        r=max(0,min(9.99,reg(y)-.5+.22*fb(x,y,.9,3)));q=int(r);t=sm(.3,.7,r-q);c=[C[q][k]*(1-t)+C[min(9,q+1)][k]*t for k in range(3)]
        v=.8+.5*fb(x,y,2.3,3);
        if 1<=reg(y)<2 and nd(x,y)>.5:
            cx=math.floor((x*.8+y*.5)/.9);cy=math.floor((y*.8-x*.5)/.7);u=random.Random(cx*77+cy).random();c=[c[0]*(.45+u*.9),c[1]*(.6+u*.75),c[2]*(.7+.4*u)];v*=.85+.3*(math.sin((x*.8+y*.5)*40)>0)
        if 6<=reg(y)<7.2 and h>1.0:c=[.6,.62,.66]
        c=[k*v for k in c]
        d=abs(x-road(y));rk=1-sm(.09,.2,d+.05*fb(x,y,3,2))
        if y>N[0][1]-.2 and y<45.4:
            rc=(.30,.225,.14) if not BU else (.20,.006,.004)
            c=[c[k]*(1-rk)+rc[k]*rk for k in range(3)]
        nk=1-sm(.3,.62,nd(x,y)+.1*fb(x,y,3,2));c=[c[k]*(1-.7*nk)+(.24,.19,.13)[k]*.7*nk for k in range(3)]
        if BU:
            b=.5+.5*fb(x,y,1.1,4);g=(c[0]+c[1]+c[2])/3;rk2=max(rk*.75,sm(.66,.8,b)*.85)
            a=(.022+c[0]*.36,.016+c[1]*.25,.014+c[2]*.24);c=[a[k]*(1-rk2)+(.17,.004,.003)[k]*rk2 for k in range(3)]
            q=sm(.80,.9,.5+.5*fb(x+5,y,2.2,3));c=[c[0]*(1-q)+q*.9,c[1]*(1-q)+q*.16,c[2]*(1-q)+q*.01];cols.append((c,q*.6));continue
        cols.append((c,0))
o=len(V)
for (v,(c,e)) in zip(G,cols):V.append(v);K.append(c);EM.append(e)
for j in range(ny):
    for i in range(nx):
        a=o+j*(nx+1)+i;F.append([a,a+1,a+nx+2,a+nx+1])
NT=len(F)
def cone(x,y,z,r0,r1,h,n,col,em=0,ph=0):
    vs=[(x+r0*math.cos(ph+6.2832*k/n),y+r0*math.sin(ph+6.2832*k/n),z) for k in range(n)]+[(x+r1*math.cos(ph+6.2832*k/n),y+r1*math.sin(ph+6.2832*k/n),z+h) for k in range(n)]
    add(vs,[[k,(k+1)%n,n+(k+1)%n,n+k] for k in range(n)]+[list(range(n,2*n))],col,em)
def box(x,y,z,w,d,h,a,col,em=0,roof=None,rh=0):
    ca,sa=math.cos(a),math.sin(a);p=lambda u,v,q:(x+u*ca-v*sa,y+u*sa+v*ca,z+q)
    add([p(-w,-d,0),p(w,-d,0),p(w,d,0),p(-w,d,0),p(-w,-d,h),p(w,-d,h),p(w,d,h),p(-w,d,h)],[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7]],col,em)
    if roof:
        w*=1.18;d*=1.18;add([p(-w,-d,h),p(w,-d,h),p(w,d,h),p(-w,d,h),p(-w,0,h+rh),p(w,0,h+rh)],[[0,1,5,4],[2,3,4,5],[0,4,3],[1,2,5]],roof)
def fire(x,y,z,s):
    for k in range(3):
        a=R.random()*6.28;cone(x+math.cos(a)*s*.3,y+math.sin(a)*s*.3,z,s*(.32-.06*k),.0,s*(1+.5*R.random()),6,(1,.13+.1*k,.012),1.8)
def jc(c,q=.25):
    f=1-q/2+q*R.random();return tuple(k*f for k in c)
def house(x,y,s=1,wall=(.42,.36,.27),roof=(.30,.075,.04)):
    z=H(x,y)-.03;a=R.random()*3.14
    if BU:
        box(x,y,z,.13*s,.09*s,(.05+.1*R.random())*s,a,(.02,.017,.015));
        if R.random()<.6:fire(x,y,z+.03,.16*s)
        return
    box(x,y,z,.13*s,.09*s,.13*s,a,jc(wall),0,jc(roof),.11*s);box(x+.06*s*math.cos(a),y+.06*s*math.sin(a),z+.14*s,.017*s,.017*s,.12*s,a,(.2,.17,.15))
    w=a-1.5708;box(x+math.cos(w)*.088*s,y+math.sin(w)*.088*s,z+.045*s,.02*s,.006*s,.04*s,a,(1,.55,.15),5)
def tower(x,y,z,r,h,roof=True,st=(.27,.26,.25)):
    cut=.35+.5*R.random() if BU else 1;c=(.035,.03,.03) if BU else jc(st,.12);cone(x,y,z,r,r*.92,h*cut,10,c)
    if BU:
        if R.random()<.7:fire(x,y,z+h*cut-.05,r*1.5)
        return
    cone(x,y,z+h,r*1.18,r*1.18,h*.12,10,c)
    if roof:cone(x,y,z+h*1.12,r*1.28,0,h*.75,10,jc((.10,.055,.12)))
def castle(x,y,s=1):
    z=H(x,y)-.08;P=[(-.42,-.32),(.42,-.32),(.42,.32),(-.42,.32)];w=(.035,.03,.03) if BU else (.25,.24,.23)
    for k in range(4):
        a,b=P[k],P[(k+1)%4];mx,my=(a[0]+b[0])/2*s,(a[1]+b[1])/2*s;l=math.hypot(b[0]-a[0],b[1]-a[1])/2*s;an=math.atan2(b[1]-a[1],b[0]-a[0]);hh=.26*s*((.4+.5*R.random()) if BU else 1);box(x+mx,y+my,z,l,.035*s,hh,an,w)
        if not BU:
            for q in range(7):
                t=(q+.5)/7*2-1;box(x+mx+math.cos(an)*l*t,y+my+math.sin(an)*l*t,z+hh,l*.07,.035*s,.045*s,an,w)
    for a,b in P:tower(x+a*s,y+b*s,z,.095*s,.42*s)
    box(x,y+.05*s,z,.17*s,.14*s,.5*s*(.5 if BU else 1),0,w);tower(x+.1*s,y+.1*s,z,.08*s,.85*s)
    if BU:fire(x,y,z+.22*s,.4*s);fire(x-.25*s,y-.1*s,z,.25*s)
    else:
        box(x,y-.32*s,z,.05*s,.045*s,.13*s,0,(1,.5,.12),3)
def tree(x,y,z,s,kind):
    if BU:
        cone(x,y,z,.018*s,.004*s,(.16+.16*R.random())*s,5,(.012,.01,.01));
        if R.random()<.5:cone(x,y,z+.08*s,.05*s,0,.09*s,5,(.02,.014,.012))
        if R.random()<.03:fire(x,y,z,.13)
        return
    if kind=='pine':
        g=jc((.03,.062,.026),.5);cone(x,y,z,.012*s,.012*s,.06*s,5,(.07,.045,.03))
        for k in range(3):cone(x,y,z+(.04+.075*k)*s,(.085-.022*k)*s,.0,.12*s,7,g,0,R.random())
    elif kind=='snow':
        for k in range(3):cone(x,y,z+(.03+.075*k)*s,(.08-.02*k)*s,.0,.12*s,7,jc((.10,.15,.14) if k<1 else (.62,.7,.76),.2),0,R.random())
    elif kind=='dead':
        cone(x,y,z,.02*s,.005*s,.3*s,5,(.05,.042,.034));
        for k in range(3):
            a=R.random()*6.28;zz=z+(.12+.05*k)*s;add([(x,y,zz),(x+.012,y,zz+.015),(x+math.cos(a)*.12*s,y+math.sin(a)*.12*s,zz+.1*s)],[[0,1,2]],(.05,.042,.034))
    else:
        g=jc((.055,.085,.022),.5);cone(x,y,z,.014*s,.01*s,.08*s,5,(.07,.045,.03));cone(x,y,z+.06*s,.05*s,.085*s,.07*s,7,g,0,R.random());cone(x,y,z+.13*s,.085*s,.02*s,.09*s,7,g,0,R.random())
CT=[N[8],N[17]]
def ok(x,y,m=.6):return nd(x,y)>m and min(math.hypot(x-a,(y-b)*1.15) for a,b in CT)>1.75 and abs(x-road(y))>.27 and sea(x,y)<.05
for _ in range(5200):
    x=R.uniform(-5.6,5.6);y=R.uniform(-1.2,L);r=reg(y)+.25*fb(x,y,.9,3);u=R.random();den=.5+.9*fb(x,y,.7,3)
    if not ok(x,y):continue
    k=None
    if r<1:k='pine' if u<den+.45 else None
    elif r<2:k='oak' if u<.07 else None
    elif r<3:k='dead' if u<.3 else 'oak' if u<.36 else None
    elif r<4:k=None
    elif r<5:k='dead' if u<.05 else None
    elif r<6:k='oak' if u<.22 else None
    elif r<7:k='pine' if u<.18 else None
    elif r<8:k='snow' if u<.42 else None
    elif r<8.9:k='oak' if u<.12 else None
    if k:tree(x,y,H(x,y)-.02,1.1+.7*R.random(),k)
for _ in range(1500):
    x=R.uniform(-5.6,5.6);y=R.uniform(0,L);r=reg(y)
    if (r<3.2 and R.random()<.85) or not ok(x,y,.5):continue
    c=(.02,.016,.015) if BU else jc((.36,.25,.13) if 3<r<4 else (.22,.075,.04) if r<5 else (.13,.125,.12) if r<7 else (.5,.55,.6) if r<8 else (.2,.19,.18));s=.03+.09*R.random()**2;z=H(x,y)-.02;cone(x,y,z,s,s*.55,s*1.2,5,c,0,R.random()*6)
# ειδικά σημεία
def pyr(x,y,s):
    z=H(x,y)-.15;c=(.05,.035,.03) if BU else (.50,.35,.17)
    for k in range(9):cone(x,y,z+k*s*.1,s*(1-.1*k),s*(1-.1*k)*.99,s*.1,4,jc(c,.12),0,.785)
    if BU:fire(x,y,z+s*.85,.3)
for x,y,s in((-3.9,17.6,.95),(-4.7,18.9,.62),(4.3,19.4,.8)):pyr(x,y,s)
def ship(x,y,a,s=1):
    ca,sa=math.cos(a),math.sin(a);c=(.02,.015,.012) if BU else (.13,.07,.035);p=lambda u,v,q:(x+(u*ca-v*sa)*s,y+(u*sa+v*ca)*s,-.2+q*s)
    add([p(-.3,-.07,.0),p(.22,-.07,0),p(.4,0,.12),p(.22,.07,0),p(-.3,.07,0),p(-.34,-.1,.14),p(.22,-.1,.12),p(.22,.1,.12),p(-.34,.1,.14)],[[0,1,6,5],[1,2,6],[3,4,8,7],[2,3,7],[4,0,5,8],[5,6,2,7,8]],c)
    for m in(-.12,.12):
        cone(*p(m,0,.1),.012*s,.008*s,.42*s,5,c)
        if not BU:add([p(m,-.16,.2),p(m,.16,.2),p(m+.05,.13,.48),p(m+.05,-.13,.48)],[[0,1,2,3]],(.5,.45,.36))
    if BU:fire(*p(0,0,.12),.2*s)
for x,y,a,s in((4.0,26.2,.5,1.2),(4.9,27.6,2.4,1),(3.7,28.5,-.4,1),(5.2,25.6,1.2,.9)):ship(x,y,a,s)
z=H(2.6,25.0);cone(2.6,25.0,z-.1,.13,.09,.8,10,(.04,.03,.03) if BU else (.55,.5,.45));cone(2.6,25.0,z+.7,.08,.08,.1,8,(1,.6,.2),12 if not BU else 0);cone(2.6,25,z+.8,.12,0,.14,8,(.2,.03,.02))
def mill(x,y):
    z=H(x,y)-.03;cone(x,y,z,.13,.09,.36,9,(.03,.025,.02) if BU else (.48,.42,.34));
    if BU:fire(x,y,z+.3,.2);return
    cone(x,y,z+.36,.12,0,.14,9,(.2,.08,.05))
    for k in range(4):
        a=.4+k*1.5708;ca,sa=math.cos(a),math.sin(a);add([(x-.02*sa,y-.14,z+.36+.02*ca),(x+.02*sa,y-.14,z+.36-.02*ca),(x+ca*.3+.05*sa,y-.14,z+.36+sa*.3-.05*ca),(x+ca*.3-.03*sa,y-.14,z+.36+sa*.3+.03*ca)],[[0,1,2,3]],(.45,.4,.3))
for x,y in((-3.6,7.9),(3.8,9.4),(-1.9,10.2)):mill(x,y)
def tent(x,y,s,c):
    z=H(x,y)-.02
    if BU:cone(x,y,z,.05*s,.01,.12*s,5,(.02,.015,.015));return
    cone(x,y,z,.13*s,.0,.2*s,7,jc(c));
def banner(x,y,c):
    z=H(x,y);cone(x,y,z,.012,.008,.62,5,(.08,.05,.03));
    if not BU:add([(x,y,z+.6),(x+.26,y-.03,z+.56),(x+.18,y-.03,z+.47),(x+.26,y-.03,z+.38),(x,y,z+.34)],[[0,1,2,3,4]],c)
T='vfbvfbvfcvfbvfbvfcvfbvfbvfcg'
for i,(x,y) in enumerate(N):
    k=T[i];r=i//3
    if k=='v':
        sn=r==7;w,f=((.42,.36,.27),(.62,.68,.74) if sn else (.30,.075,.04)) if r!=3 else ((.5,.38,.22),(.42,.3,.17))
        for q in range(10):
            a=q*.63+R.random()*.4;d=.34+.34*R.random();hx,hy=x+math.cos(a)*d*1.25,y+math.sin(a)*d*.85
            if abs(hx-road(hy))>.13 and sea(hx,hy)<.2:house(hx,hy,1.05+.35*R.random(),w,f)
        cx,cy=x-.02,y+.36;z=H(cx,cy)-.03
        if not BU:box(cx,cy,z,.1,.14,.2,0,(.5,.46,.4),0,(.13,.07,.06),.12);box(cx,cy-.16,z,.055,.055,.42,0,(.5,.46,.4));cone(cx,cy-.16,z+.42,.085,0,.24,4,(.13,.07,.06),0,.785)
        else:box(cx,cy-.16,z,.055,.055,.25,0,(.02,.02,.02));fire(cx,cy,z,.35)
    elif k in'fb':
        for q in range(6 if k=='f' else 9):
            a=q*6.28/(6 if k=='f' else 9)+.3;d=.42 if k=='f' else .5;tent(x+math.cos(a)*d*1.15,y+math.sin(a)*d*.8,1 if k=='f' else 1.15,((.36,.30,.2),(.28,.05,.035),(.08,.11,.2))[q%3] if k=='f' else ((.4,.28,.06),(.3,.03,.03))[q%2])
        banner(x+.05,y+.12,(.5,.03,.02) if k=='f' else (.6,.4,.05));
        if not BU:fire(x-.12,y-.12,H(x,y),.12)
    elif k=='c':castle(x,y+.1,1.35 if r<8 else 2.0)
# οι δύο άλλες πόλεις: σπίτια γύρω από το κάστρο και τείχος με πύργους
for a,b in CT:
    P=[]
    for _ in range(900):
        t=R.random()*6.28;d=.78+.78*R.random();x,y=a+math.cos(t)*d,b+math.sin(t)*d/1.15
        if abs(x)>5.4 or abs(x-road(y))<.2 or sea(x,y)>.05 or nd(x,y)<.62 or any(math.hypot(x-u,y-v)<.27 for u,v in P):continue
        P.append((x,y));house(x,y,1.0+.45*R.random(),(.42,.38,.33),(.25,.09,.06) if R.random()<.6 else (.16,.09,.12))
        if len(P)>44:break
    for k in range(14):
        t=k*6.2832/14;x,y=a+math.cos(t)*1.72,b+math.sin(t)*1.72/1.15
        if abs(x)<5.6 and sea(x,y)<.05 and abs(x-road(y))>.18:tower(x,y,H(x,y)-.1,.085,.36)
# βασιλική πόλη
for _ in range(90):
    x=R.uniform(-3.8,3.8);y=R.uniform(39.6,43.2)
    if ok(x,y,.75):house(x,y,1.05+.5*R.random(),(.42,.38,.33),(.16,.09,.12))
for x in(-3.9,-2.6,-1.3,1.3,2.6,3.9):tower(x,39.35,H(x,39.35)-.1,.13,.55)
# ναός στην κορυφή
x,y=N[27];y+=.25;z=H(x,y)-.05;mb=(.10,.02,.015) if BU else (.74,.69,.6)
for k in range(3):box(x,y,z+k*.06,1.15-.1*k,.62-.08*k,.06,0,mb)
for q in range(8):
    for w in(-1,1):
        a=x-.85+q*.243;h=.62*((.3+.7*R.random()) if BU else 1);cone(a,y+w*.38,z+.18,.06,.05,h,10,mb)
if not BU:box(x,y,z+.8,.95,.48,.08,0,mb,0,(.62,.45,.14),.24)
box(x,y,z+.18,.3,.2,.35,0,(1,.7,.25) if not BU else (1,.1,.03),2)
if BU:fire(x-.5,y,z+.2,.4);fire(x+.55,y,z+.2,.35)
# θάλασσα, βάλτοι
wc=(.012,.045,.06) if not BU else (.10,.003,.003)
add([(-7,23,-.2),(7,23,-.2),(7,30.2,-.2),(-7,30.2,-.2)],[[0,1,2,3]],wc,-1);add([(-7,10.5,-.13),(7,10.5,-.13),(7,16.2,-.13),(-7,16.2,-.13)],[[0,1,2,3]],(.03,.05,.02) if not BU else wc,-1)
import gc
me=bpy.data.meshes.new('m');me.from_pydata(V,[],F);print('V',len(V));del F,V,G,cols;gc.collect();me.update()
ca=me.color_attributes.new('c','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.array([(*map(lambda q:max(0,min(1,q)),k),1) for k in K],'f').ravel())
ea=me.attributes.new('e','FLOAT','POINT');ea.data.foreach_set('value',np.array(EM,'f'))
sf=np.zeros(len(me.polygons),bool);sf[:NT]=True;me.polygons.foreach_set('use_smooth',sf)
K=EM=None;gc.collect()
ob=bpy.data.objects.new('m',me);sc.collection.objects.link(ob)
m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF']
c=n.new('ShaderNodeAttribute');c.attribute_name='c';e=n.new('ShaderNodeAttribute');e.attribute_name='e'
g=n.new('ShaderNodeNewGeometry');t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=9;t.inputs['Detail'].default_value=8;l.new(g.outputs['Position'],t.inputs['Vector'])
mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=.3;mr.inputs[2].default_value=.7;mr.inputs[3].default_value=.6;mr.inputs[4].default_value=1.35;l.new(t.outputs['Fac'],mr.inputs[0])
mx=n.new('ShaderNodeVectorMath');mx.operation='SCALE';l.new(c.outputs['Color'],mx.inputs[0]);l.new(mr.outputs[0],mx.inputs['Scale']);l.new(mx.outputs[0],b.inputs['Base Color'])
wt=n.new('ShaderNodeMath');wt.operation='LESS_THAN';wt.inputs[1].default_value=-.5;l.new(e.outputs['Fac'],wt.inputs[0])
ro=n.new('ShaderNodeMapRange');ro.inputs[3].default_value=.85;ro.inputs[4].default_value=.12;l.new(wt.outputs[0],ro.inputs[0]);l.new(ro.outputs[0],b.inputs['Roughness'])
bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.05;l.new(t.outputs['Fac'],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
mm=n.new('ShaderNodeMath');mm.operation='MAXIMUM';mm.inputs[1].default_value=0;l.new(e.outputs['Fac'],mm.inputs[0]);l.new(mm.outputs[0],b.inputs['Emission Strength']);l.new(c.outputs['Color'],b.inputs['Emission Color'])
me.materials.append(m)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.22,.3,.45,1) if not BU else (.3,.17,.16,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55 if not BU else .8
s=bpy.data.lights.new('s','SUN');s.energy=4.6 if not BU else 3.2;s.angle=.05;s.color=(1,.78,.55) if not BU else (1,.55,.38);so=bpy.data.objects.new('s',s);so.rotation_euler=(math.radians(38),math.radians(-44),0);sc.collection.objects.link(so)
TL=math.radians(56) # γωνία κάμερας από το οριζόντιο
sw=10.4;y0,y1=-.2,49.4;sh=(y1-y0)*math.sin(TL);cy=(y0+y1)/2
cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.clip_end=200;co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
co.rotation_euler=(math.pi/2-TL,0,0);co.location=(0,cy-math.cos(TL)*60,math.sin(TL)*60)
Hp=int(W*sh/sw)//2*2;cam.ortho_scale=max(sw,sh);sc.render.resolution_x=W;sc.render.resolution_y=Hp;sc.render.resolution_percentage=100
pos=[]
for x,y in N:
    z=max(H(x,y),-.13);v=(y-cy)*math.sin(TL)+z*math.cos(TL);pos.append((round((x/sw+.5)*100,2),round((.5-v/sh)*100,2)))
json.dump({'a':Hp/W,'n':pos},open('wmap.json','w'))
sc.render.engine='CYCLES';sc.cycles.samples=SM;sc.cycles.use_denoising=True;sc.render.use_persistent_data=False;sc.cycles.use_auto_tile=True;sc.cycles.tile_size=512;sc.cycles.max_bounces=3;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35
sc.render.image_settings.file_format='PNG';sc.render.filepath=OUT
if len(sys.argv)>5:
    a,b_=map(float,sys.argv[5].split(','));sc.render.use_border=True;sc.render.use_crop_to_border=True;sc.render.border_min_x=0;sc.render.border_max_x=1;sc.render.border_min_y=a;sc.render.border_max_y=b_
bpy.ops.render.render(write_still=True)
