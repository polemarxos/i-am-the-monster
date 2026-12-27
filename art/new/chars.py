import bpy,bmesh,json,sys,math,random,base64,numpy as np
from math import pi,sin,cos
from mathutils import Vector,Matrix,Euler,noise
from mathutils.bvhtree import BVHTree
random.seed(3)
def rgb(h):return np.array([(int(h[i:i+2],16)/255)**2.2 for i in(1,3,5)])
P=[] # (part, kind, color, mesh data V,F,uv)
def put(part,kind,col,me,M=Matrix(),smooth=True):
    P.append(dict(p=part,k=kind,c=rgb(col),V=[M@v.co for v in me.vertices],F=[tuple(f.vertices)for f in me.polygons],s=smooth))
def fromO(o,part,kind,col,smooth=True):
    dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);me=bpy.data.meshes.new_from_object(e);put(part,kind,col,me,o.matrix_world.copy(),smooth);bpy.data.objects.remove(o)
def ell(part,k,c,p,r,rot=(0,0,0),seg=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=max(6,seg//2+1),location=p,rotation=rot);o=bpy.context.object;o.scale=r;bpy.context.view_layer.update();fromO(o,part,k,c)
def box(part,k,c,p,s,rot=(0,0,0),bv=.02):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p,rotation=rot);o=bpy.context.object;o.data.transform(Matrix.Diagonal((*s,1)));b=o.modifiers.new('b','BEVEL');b.width=bv;b.segments=2;bpy.context.view_layer.update();fromO(o,part,k,c)
def lathe(part,k,c,L,at=(0,0,0),n=20,flat=1,fold=0,rot=(0,0,0),cap=True):
    V=[];F=[]
    for i,(y,r) in enumerate(L):
        for q in range(n):
            a=2*pi*q/n;rr=r*(1+fold*(1-i/(len(L)-1))*sin(a*7+i*.3));V.append((rr*cos(a),y,rr*sin(a)*flat))
    for a in range(len(L)-1):F+=[(a*n+q,(a+1)*n+q,(a+1)*n+(q+1)%n,a*n+(q+1)%n)for q in range(n)]
    if cap:F+=[tuple(range(n)),tuple(range((len(L)-1)*n,len(L)*n))[::-1]]
    me=bpy.data.meshes.new('l');me.from_pydata(V,[],F);put(part,k,c,me,Matrix.Translation(at)@Euler(rot).to_matrix().to_4x4())
def tube(part,k,c,pts,n=10):
    # pts: x,y,z,r
    V=[];F=[];Q=[Vector(p[:3])for p in pts];up=Vector((0,0,1))
    for i,p in enumerate(Q):
        d=(Q[min(i+1,len(Q)-1)]-Q[max(i-1,0)]).normalized();a=d.cross(up);a=a.normalized()if a.length>.05 else d.cross(Vector((1,0,0))).normalized();b=d.cross(a)
        for q in range(n):t=2*pi*q/n;V.append(p+(a*cos(t)+b*sin(t))*pts[i][3])
    for i in range(len(Q)-1):F+=[(i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q)for q in range(n)]
    F+=[tuple(range(n))[::-1],tuple(range((len(Q)-1)*n,len(Q)*n))];me=bpy.data.meshes.new('t');me.from_pydata(V,[],F);put(part,k,c,me)
def spike(part,k,c,p,d,l,r,bend=(0,0,0),n=8):
    p=Vector(p);d=Vector(d).normalized();b=Vector(bend);tube(part,k,c,[(*(p+d*l*t+b*t*t),max(.003,r*(1-t**1.4)))for t in(0,.3,.6,.85,1)],n)
def blob(part,k,c,E,vox=.035,dec=.3,sm=6,nz=0):
    for o in bpy.context.selected_objects:o.select_set(False)
    L=[]
    for e in E:bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,location=e[0],rotation=e[2]if len(e)>2 else(0,0,0));o=bpy.context.object;o.scale=e[1];L.append(o)
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();o=bpy.context.object;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vox;m=o.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=sm;m=o.modifiers.new('d','DECIMATE');m.ratio=dec;bpy.context.view_layer.update();fromO(o,part,k,c)
    if nz:
        q=P[-1]
        for v in q['V']:v+=Vector([noise.noise(v*5+Vector((i*9,0,0)))for i in range(3)])*nz
def finish(name,piv,out):
    # AO με ακτίνες πάνω σε ολόκληρη τη φιγούρα
    V=[];F=[]
    for q in P:n=len(V);V+=q['V'];F+=[tuple(i+n for i in f)for f in q['F']]
    B=BVHTree.FromPolygons(V,F,epsilon=0);D=[]
    for i in range(28):
        y=1-2*(i+.5)/28;r=math.sqrt(1-y*y);a=i*2.39996;D.append(Vector((r*cos(a),y,r*sin(a))))
    G={}
    for q in P:
        bm=bmesh.new();vs=[bm.verts.new(v)for v in q['V']]
        for f in q['F']:
            try:bm.faces.new([vs[i]for i in f])
            except ValueError:pass
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bmesh.ops.triangulate(bm,faces=bm.faces);bm.normal_update();bm.verts.index_update()
        pv=Vector(piv[q['p']]);g=G.setdefault((q['p'],q['k']),dict(v=[],n=[],c=[],i=[]));b0=len(g['v'])//3
        for v in bm.verts:
            hit=0;tot=0
            for d in D:
                w=d.dot(v.normal)
                if w>.05:
                    tot+=w
                    if B.ray_cast(v.co+v.normal*.012,d,.45)[0] is not None:hit+=w
            ao=1-.82*hit/max(tot,.01);gr=.86+.14*min(1,max(0,v.co.y/1.2));nz=1+.16*noise.noise(v.co*7)+.1*noise.noise(v.co*23)
            c=np.clip(q['c']*ao*gr*nz,0,1) if q['k']!='glow' else q['c']
            g['v']+=[round(x,4)for x in v.co-pv];g['n']+=[round(x,3)for x in v.normal];g['c']+=[round(float(x),4)for x in c]
        for f in bm.faces:g['i']+=[b0+v.index for v in f.verts]
        bm.free()
    out[name]=dict(piv=piv,parts=[dict(p=p,k=k,**g)for(p,k),g in G.items()]);print(name,sum(len(g['i'])//3 for g in G.values()),'tris',flush=True);P.clear()
OUT={}
SK='#c98d66';ST='#8d97a5';DK='#2b2f38';GD='#b98a35';LE='#4a2f1d'
PV={'b':(0,0,0),'hd':(0,1.36,0),'a':(.34,1.2,0),'o':(-.34,1.2,0),'l':(-.15,.72,0),'r':(.15,.72,0),'w':(.4,.72,.12)}
def legs(c,boot,metal=False):
    for s,q in((-1,'l'),(1,'r')):
        x=s*.15;tube(q,'matte',c,[(x,.76,0,.125),(x*1.05,.5,.015,.105),(x*1.05,.36,.0,.085)]);tube(q,'metal'if metal else'matte',boot,[(x*1.05,.42,0,.11),(x*1.05,.25,-.015,.1),(x*1.05,.08,0,.085)]);ell(q,'metal'if metal else'matte',boot,(x*1.05,.07,.07),(.09,.07,.17));
        if metal:ell(q,'metal',boot,(x*1.05,.45,.06),(.09,.09,.07))
def arms(c,glove,metal=False,hand=SK):
    for s,q in((1,'a'),(-1,'o')):
        x=s*.34;k='metal'if metal else'matte';tube(q,'matte',c,[(x,1.2,0,.105),(x+s*.05,1.02,0,.095),(x+s*.06,.92,.03,.08)]);tube(q,k,glove,[(x+s*.06,.95,.02,.095),(x+s*.065,.82,.07,.085),(x+s*.06,.76,.1,.07)]);ell(q,'matte',hand,(x+s*.06,.72,.12),(.07,.075,.08))
def face(c=SK,beard=None,y=1.5):
    blob('hd','matte',c,[((0,y,0),(.165,.2,.18)),((0,y-.1,.06),(.12,.11,.12)),((0,y-.02,.17),(.035,.05,.05)),((0,y+.05,.13),(.13,.035,.06))],.026,.5,3)
    for s in(-1,1):ell('hd','matte','#efe9dc',(s*.062,y+.015,.155),(.032,.022,.02),seg=8);ell('hd','matte','#15100e',(s*.06,y+.015,.172),(.014,.016,.012),seg=8);box('hd','matte','#2a1a12',(s*.065,y+.055,.17),(.07,.018,.03),(0,0,s*-.18),.005)
def sword(l=1.0,p='w'):
    x,y,z=.4,.72,.12;box(p,'metal','#cfd6df',(x,y+.18+l/2,z),(.085,l,.022),bv=.01);spike(p,'metal','#cfd6df',(x,y+.17+l,z),(0,1,0),.12,.04,n=4);box(p,'metal',GD,(x,y+.15,z),(.32,.05,.06));tube(p,'matte',LE,[(x,y-.1,z,.03),(x,y+.14,z,.03)]);ell(p,'metal',GD,(x,y-.12,z),(.045,.045,.045),seg=8)
def war():
    legs(DK,ST,True);blob('b','metal',ST,[((0,1.08,.02),(.27,.2,.19)),((0,.92,0),(.21,.16,.16))],.03,.4,4);lathe('b','matte','#28528f',[(.5,.31),(.66,.28),(.8,.235),(.92,.22)],n=28,flat=.8,fold=.09);box('b','matte','#28528f',(0,1.02,.19),(.2,.42,.03),(-.08,0,0));box('b','metal',GD,(0,1.06,.215),(.05,.2,.02));box('b','metal',GD,(0,1.09,.215),(.14,.045,.02))
    lathe('b','matte',LE,[(.84,.235),(.9,.235)],n=20,flat=.85);box('b','metal',GD,(0,.87,.2),(.1,.09,.04))
    arms(DK,ST,True,'#59616d')
    for s,q in((1,'a'),(-1,'o')):
        for i in range(3):ell(q,'metal',ST,(s*(.35+.035*i),1.27-.075*i,0),(.15-.012*i,.085,.155-.01*i),(0,0,-s*.45))
    lathe('hd','metal',ST,[(1.3,.17),(1.42,.195),(1.58,.2),(1.68,.165),(1.74,.09),(1.76,.02)],n=24);box('hd','matte','#050506',(0,1.53,.185),(.26,.035,.05),bv=.005);box('hd','metal',GD,(0,1.52,.2),(.035,.36,.03),bv=.006);box('hd','metal',GD,(0,1.565,.19),(.3,.03,.05),bv=.006)
    for i in range(7):t=i/6;tube('hd','matte','#b01219',[(0,1.72,.06-.05*i,.035),(.02*(-1)**i,1.93-.03*i,.03-.09*i,.055),(.03*(-1)**i,1.88-.09*i,-.1-.13*i,.012)],7)
    sword()
    L=[(0,.36),(.12,.33),(.26,.2),(.33,.02)];V=[(-.24,1.36,-.23),(.24,1.36,-.23),(.25,1.05,-.25),(0,.62,-.22),(-.25,1.05,-.25)];me=bpy.data.meshes.new('s');me.from_pydata(V+[(x*.9,y*.99+.01,z-.07)for x,y,z in V],[],[(0,1,2,3,4),(9,8,7,6,5)]+[(i,(i+1)%5,5+(i+1)%5,5+i)for i in range(5)]);put('b','matte','#1e3f73',me,smooth=False);box('b','metal',GD,(0,1.05,-.325),(.06,.5,.02));box('b','metal',GD,(0,1.12,-.325),(.34,.06,.02))
    finish('war',PV,OUT)
def arc():
    legs('#3a2c1d','#5a3a22');blob('b','matte','#36542c',[((0,1.06,.01),(.235,.2,.16)),((0,.9,0),(.18,.15,.14))],.03,.4,4);lathe('b','matte','#36542c',[(.56,.29),(.7,.25),(.88,.19)],n=28,flat=.8,fold=.12);lathe('b','matte',LE,[(.82,.2),(.88,.2)],flat=.85);tube('b','matte',LE,[(.24,1.27,.06,.03),(.02,1.06,.18,.03),(-.2,.86,.12,.03)],8)
    lathe('b','matte','#24401f',[(.32,.4),(.6,.35),(.95,.28),(1.22,.2),(1.32,.13)],(0,0,-.1),28,.55,.1);arms('#36542c',LE);face()
    blob('hd','matte','#2c4b24',[((0,1.54,-.05),(.215,.23,.22)),((0,1.68,-.13),(.12,.13,.17)),((0,1.36,-.03),(.23,.09,.2))],.028,.45,4);ell('hd','matte','#0c120a',(0,1.51,.09),(.16,.17,.1));P[:]=[q for q in P if not(q['p']=='hd'and q['c'][0]>.4)];face(y=1.49)
    for q in P:
        if q['p']=='hd'and q['c'][0]>.08:
            for v in q['V']:v.z+=.045
    tube('b','matte','#6b4526',[(-.12,.8,-.33,.075),(-.2,1.4,-.3,.085)],10)
    for i in range(5):x=-.2+.035*(i-2);tube('b','matte','#b89a66',[(x,1.38,-.3+.03*(i%2),.008),(x,1.55,-.3+.03*(i%2),.008)],5);box('b','matte','#d8d2c2',(x,1.58,-.3+.03*(i%2)),(.035,.09,.006),bv=.001)
    B=[(-.4,.72+.62*t,.16+.2*(1-t*t)-.12,.026-.012*abs(t))for t in[k/8-1 for k in range(17)]];tube('o','matte','#7a4a24',B,8);tube('o','matte','#e8e2d0',[B[0][:3]+(.005,),B[-1][:3]+(.005,)],4)
    finish('arc',PV,OUT)
def mag():
    legs('#2a1c3c','#2a1c1a');lathe('b','matte','#4b2a80',[(.04,.42),(.2,.36),(.5,.28),(.8,.215),(1.05,.225),(1.24,.19),(1.34,.1)],n=36,flat=.85,fold=.13);lathe('b','matte',GD,[(.05,.43),(.1,.41)],n=36,flat=.85,fold=.13);lathe('b','matte','#8a6a24',[(.82,.225),(.88,.225)],flat=.88);box('b','matte','#6d49a8',(0,.5,.25),(.13,.72,.03),(-.17,0,0));lathe('b','matte','#38205f',[(1.12,.29),(1.26,.23),(1.36,.12)],n=28,flat=.85,fold=.06)
    for s,q in((1,'a'),(-1,'o')):x=s*.34;tube(q,'matte','#4b2a80',[(x*.95,1.22,0,.11),(x+s*.05,1.0,.01,.12),(x+s*.06,.84,.07,.16)],14);ell(q,'matte','#1a0f2c',(x+s*.06,.83,.08),(.14,.03,.14));ell(q,'matte',SK,(x+s*.06,.76,.12),(.06,.07,.07))
    face('#d3a07c');blob('hd','matte','#d9d6cf',[((0,1.36,.13),(.125,.13,.08)),((0,1.2,.17),(.09,.16,.06)),((0,1.06,.18),(.05,.12,.04)),((.08,1.41,.15),(.07,.03,.04),(0,0,-.3)),((-.08,1.41,.15),(.07,.03,.04),(0,0,.3))],.024,.5,2,.012)
    lathe('hd','matte','#3a2168',[(1.6,.4),(1.625,.41),(1.66,.23),(1.82,.17),(1.98,.1),(2.1,.05)],n=28,fold=.02);tube('hd','matte','#3a2168',[(0,2.07,0,.06),(.04,2.18,-.05,.045),(.13,2.22,-.1,.012)],10);lathe('hd','matte',GD,[(1.655,.24),(1.7,.225)],n=28);box('hd','metal','#d9a93f',(0,1.68,.235),(.08,.09,.02))
    x,z=.4,.12;tube('a','matte','#5b3a20',[(x,.02,z,.024),(x+.01,.7,z,.028),(x-.01,1.45,z,.03)],8)
    for k in range(4):a=k*pi/2;tube('a','matte','#5b3a20',[(x,1.43,z,.022),(x+.09*cos(a),1.55,z+.09*sin(a),.018),(x+.05*cos(a),1.7,z+.05*sin(a),.008)],6)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.075,location=(x,1.58,z));fromO(bpy.context.object,'a','glow','#b06aff',False);finish('mag',PV,OUT)
def lavam():
    pv={'b':(0,0,0),'h':(0,2.3,.45),'j':(0,2.16,.62),'l':(-1.02,2.0,.05),'r':(1.02,2.0,.05),'fl':(-.45,.85,0),'fr':(.45,.85,0)}
    H='#4b3a2f';T='#e6d3a2'
    B=[((0,1.55,0),(.85,.62,.55)),((.42,1.78,.3),(.45,.33,.32)),((-.42,1.78,.3),(.45,.33,.32)),((0,1.15,.05),(.62,.5,.46)),((0,.85,0),(.62,.3,.45)),((0,2.12,-.22),(.8,.4,.42)),((.75,2.05,-.05),(.36,.36,.36)),((-.75,2.05,-.05),(.36,.36,.36)),((0,2.1,.25),(.4,.28,.32))]+[((s*.17,1.42-.21*i,.43-.03*i),(.17,.1,.1))for s in(-1,1)for i in range(3)]
    blob('b','lava','#ffffff',B,.045,.3,5);
    for i in range(5):spike('b','matte',H,(0,2.42-.28*i,-.5-.1*sin(i)),(0,.65-.2*i,-1),.62-.07*i,.13,(0,.12,0))
    for s in(-1,1):
        for i in range(2):spike('b','matte',H,(s*(.32+.3*i),2.42-.06*i,-.36),(s*.3,1,-.5),.5-.08*i,.1)
    hd=[((0,2.42,.5),(.33,.3,.34)),((0,2.36,.78),(.24,.13,.2)),((.2,2.34,.6),(.16,.17,.2)),((-.2,2.34,.6),(.16,.17,.2)),((.15,2.52,.74),(.17,.055,.11),(0,0,.38)),((-.15,2.52,.74),(.17,.055,.11),(0,0,-.38)),((0,2.42,.9),(.1,.07,.08))];blob('h','lava','#ffffff',hd,.03,.45,3)
    for s in(-1,1):
        ell('h','glow','#ff3a00',(s*.135,2.445,.8),(.07,.042,.05),(0,0,s*.32),12);ell('h','glow','#ffe27a',(s*.13,2.445,.84),(.025,.025,.02),seg=8)
        C=[(.26,2.62,.42),(.58,2.6,.42),(.88,2.74,.48),(1.0,3.02,.58),(.9,3.28,.68),(.78,3.4,.74)];Q=[Vector(c)for c in C];pts=[]
        for a in range(46):
            t=a/45*5;k=min(int(t),4);f=t-k;g=[Q[max(0,k-1)],Q[k],Q[k+1],Q[min(5,k+2)]];q=.5*((2*g[1])+(g[2]-g[0])*f+(2*g[0]-5*g[1]+4*g[2]-g[3])*f*f+(3*g[1]-g[0]-3*g[2]+g[3])*f**3);u=a/45;pts.append((s*q.x,q.y,q.z,max(.008,.16*(1-u)**.75*(1+(.13 if a%5<2 else -.05)*(1-u)))))
        tube('h','matte',H,pts,12);spike('h','lava','#ffffff',(s*.28,2.42,.45),(s,.25,-.45),.42,.1,(0,.1,0))
        for i in range(3):spike('h','matte',H,(s*(.33-.05*i),2.28-.07*i,.62+.03*i),(s*.8,-.6,.2),.2,.05)
        for x,l in((.05,.09),(.12,.17),(.19,.1)):spike('h','matte',T,(s*x,2.27,.87-1.2*x*x),(0,-1,.05),l,.03)
        for x,l in((.05,.08),(.14,.18)):spike('j','matte',T,(s*x,2.09,.83-1.2*x*x),(0,1,.05),l,.032)
    for i in range(3):spike('h','matte',H,((i-1)*.13,2.66-.02*abs(i-1),.6),((i-1)*.25,1,.1),.26-.05*abs(i-1),.06)
    blob('j','lava','#ffffff',[((0,2.04,.68),(.21,.1,.23)),((.18,2.1,.55),(.08,.13,.16)),((-.18,2.1,.55),(.08,.13,.16))],.03,.5,2);ell('j','matte','#6a0f18',(0,2.11,.68),(.15,.03,.17));spike('j','matte',H,(0,1.98,.82),(0,-1,.35),.22,.06)
    for s,q in((-1,'l'),(1,'r')):
        x=s*1.02;blob(q,'lava','#ffffff',[((x,2.0,.05),(.36,.36,.36)),((x+s*.12,1.66,.06),(.24,.36,.26)),((x+s*.2,1.36,.14),(.21,.2,.21)),((x+s*.26,1.12,.24),(.27,.36,.27)),((x+s*.28,.82,.36),(.24,.19,.25))]+[((x+s*.28+.13*k,.72,.52),(.075,.13,.1))for k in(-1.4,-.45,.5,1.4)],.04,.32,4)
        for k in(-1.4,-.45,.5,1.4):spike(q,'matte','#1d1613',(x+s*.28+.13*k,.64,.57),(0,-.55,1),.28,.06,(0,-.07,0))
        for i in range(3):spike(q,'matte',H,(x+s*(.12+.12*i),2.28-.14*i,-.05),(s*(.5+.25*i),1,-.3),.42-.07*i,.095)
        for i in range(3):spike(q,'matte',H,(x+s*.46,1.36-.2*i,.12+.05*i),(s*1,.35,-.35),.3,.065)
        q2='fl'if s<0 else'fr';y=s*.45;blob(q2,'lava','#ffffff',[((y,.82,0),(.33,.36,.34)),((y*1.08,.5,.06),(.25,.26,.26)),((y*1.1,.26,-.02),(.21,.24,.21)),((y*1.1,.1,.14),(.26,.12,.34))],.04,.32,4)
        for k in(-1,0,1):spike(q2,'matte','#1d1613',(y*1.1+k*.15,.09,.42),(k*.1,-.1,1),.2,.06)
        spike(q2,'matte',H,(y*1.08,.55,.28),(0,.5,1),.2,.07)
    finish('drak',pv,OUT)
def fur(part,k,c,src,n,L,flow,w=.05,seed=1,keep=lambda v,nn:True):
    rnd=random.Random(seed);V=src['V'];F=src['F'];A=[]
    for f in F:
        a,b,c0=V[f[0]],V[f[1]],V[f[2]];nn=(b-a).cross(c0-a);A.append(nn.length)
    ctr=sum(V,Vector())/len(V)
    for f in rnd.choices(F,weights=A,k=n):
        a,b,c0=V[f[0]],V[f[1]],V[f[2]];u,v=rnd.random(),rnd.random()
        if u+v>1:u,v=1-u,1-v
        p=a+(b-a)*u+(c0-a)*v;nn=(b-a).cross(c0-a).normalized()
        if nn.dot(p-ctr)<0:nn=-nn
        if not keep(p,nn):continue
        d=(nn*.42+flow(p)*1.1+Vector((rnd.uniform(-.25,.25),rnd.uniform(-.25,.25),rnd.uniform(-.25,.25)))).normalized();l=L(p)*rnd.uniform(.65,1.3);q=p-nn*.03;b2=flow(p)*l*.45
        tube(part,k,c if rnd.random()<.75 else '#15171e',[(*(q+d*l*t+b2*t*t),max(.003,w*(l/.4)**.4*(1-t**1.5)))for t in(0,.4,.75,1)],4)
def shade():
    pv={'b':(0,0,0),'h':(0,2.15,.5),'j':(0,1.95,.6),'l':(-.95,1.95,.1),'r':(.95,1.95,.1),'fl':(-.4,.85,0),'fr':(.4,.85,0)};C='#08090c';HC='#0d0e13'
    blob('b','fur',C,[((0,1.55,-.05),(.8,.6,.55)),((0,1.05,0),(.6,.55,.46)),((0,2.02,-.15),(.82,.42,.48)),((.7,1.95,0),(.36,.34,.34)),((-.7,1.95,0),(.36,.34,.34)),((0,2.12,.2),(.42,.32,.36))],.05,.28,5);src=P[-1]
    fur('b','fur',C,src,520,lambda p:.36+.2*max(0,p.y-1.3)*(p.z<.2),lambda p:Vector((p.x*.35,-.55+.35*max(0,p.y-1.9),-.45 if p.z<.1 else .1)),.075,1)
    for i in range(9):
        t=i/8;spike('b','fur',HC,(0.09*(-1)**i,2.4-1.5*t,-.52-.12*sin(t*3)),(.1*(-1)**i,.55-.7*t,-1),.72-.3*t,.11,(0,.1,0),5)
    for s in(-1,1):
        for i in range(5):spike('b','fur',HC,(s*(.35+.16*i),2.32-.05*i*i*.3,-.12-.05*i),(s*(.3+.15*i),.9-.12*i,-.6),.55-.04*i,.09,(0,-.05,0),5)
    blob('h','fur',C,[((0,2.33,.55),(.4,.4,.4)),((0,2.2,.75),(.26,.22,.22)),((0,2.5,.45),(.36,.28,.34))],.035,.35,4);h=P[-1]
    fur('h','fur',C,h,260,lambda p:.22+.42*max(0,p.y-2.35)+.25*(p.z<.4),lambda p:Vector((p.x*.9,.75 if p.y>2.4 else -.65,-.75 if p.z<.75 else -.05)),.05,2,lambda p,n:not(p.z>.74 and 2.27<p.y<2.5 and abs(p.x)<.33))
    for i,(x,l,q)in enumerate([(0,.85,.05),(-.16,.62,-.35),(.17,.66,.4),(-.3,.5,-.8),(.32,.48,.8),(.05,.6,.2)]):spike('h','fur',HC,(x,2.58-.12*abs(x),.42-.06*(i%2)),(q*.8+.12,1,-.35),l*1.05,.15,(-.22+q*.1,0,-.22),6)
    for s in(-1,1):
        for k,(c,z,q)in enumerate((('#ff1206',.965,1.3),('#ffb090',.985,.6))):
            V=[Vector(v)for v in((s*.105,2.31,z),(s*.16,2.345,z+.008),(s*.24,2.42,z-.05),(s*.32,2.5,z-.12),(s*.25,2.36,z-.05),(s*.17,2.3,z))]
            m=sum(V,Vector())/6;V=[m+(v-m)*q for v in V];me=bpy.data.meshes.new('e');me.from_pydata([*V,*[v-Vector((0,0,.05))for v in V]],[],[(0,1,2,3,4,5),(11,10,9,8,7,6)]+[(i,(i+1)%6,6+(i+1)%6,6+i)for i in range(6)]);put('h','glow',c,me,smooth=False)
        spike('h','fur',HC,(s*.08,2.38,.9),(s,.75,-.1),.42,.075,(0,.05,-.1),5)
    ell('j','fur',C,(0,2.02,.66),(.16,.1,.16),seg=8)
    for s,q in((-1,'l'),(1,'r')):
        x=s*.95;blob(q,'fur',C,[((x,1.95,.08),(.33,.33,.33)),((x+s*.14,1.6,.1),(.2,.34,.22)),((x+s*.2,1.28,.22),(.17,.2,.18)),((x+s*.2,1.0,.42),(.18,.3,.22)),((x+s*.2,.76,.62),(.27,.2,.24))],.04,.32,4);src=P[-1]
        fur(q,'fur',C,src,330,lambda p:.34 if p.y>1.2 else .22,lambda p:Vector((s*.3,-.85,.12 if p.z>.1 else -.45)),.07,5+s,lambda p,n:p.z<.6)
        for i in range(4):spike(q,'fur',HC,(x+s*(.05+.09*i),2.24-.07*i,-.02),(s*(.35+.2*i),1,-.5),.52-.05*i,.09,(0,-.04,0),5)
        for i in range(3):spike(q,'fur',HC,(x+s*.32,1.3-.17*i,.2+.12*i),(s*.7,.45,-.8),.42,.07,(0,0,0),5)
        for j,(a,l)in enumerate(((-1.45,.9),(-.5,1.08),(.45,1.05),(1.35,.85))):
            bx=x+s*.2+a*.15;B=[Vector((bx,.8,.72)),Vector((bx+a*.12,1.02,1.0)),Vector((bx+a*.21,.88,1.28)),Vector((bx+a*.24,.5,1.44*l)),Vector((bx+a*.17,.1,1.3*l))];W=[.1,.105,.115,.07,.003]
            Q=[]
            for i in range(13):
                t=i/12*4;k=min(int(t),3);f=t-k;g=[B[max(0,k-1)],B[k],B[k+1],B[min(4,k+2)]];p=.5*((2*g[1])+(g[2]-g[0])*f+(2*g[0]-5*g[1]+4*g[2]-g[3])*f*f+(3*g[1]-g[0]-3*g[2]+g[3])*f**3);Q.append((*p,W[k]*(1-f)+W[k+1]*f+(.022 if i in(3,6)else -.008 if i in(1,2,4,5)else 0)))
            tube(q,'claw','#121318',Q,8)
        bx=x-s*.1;tube(q,'claw','#121318',[(bx,.8,.6,.1),(bx-s*.16,.72,.78,.09),(bx-s*.2,.5,.95,.06),(bx-s*.14,.3,.98,.004)],7)
        q2='fl'if s<0 else'fr';y=s*.4;blob(q2,'fur',C,[((y,.82,0),(.32,.36,.33)),((y*1.1,.48,.07),(.23,.27,.25)),((y*1.1,.24,-.04),(.17,.24,.18)),((y*1.12,.09,.14),(.23,.11,.32))],.04,.35,4)
        fur(q2,'fur',C,P[-1],60,lambda p:.26,lambda p:Vector((s*.2,-.8,-.35)),.05,9+s,lambda p,n:p.y>.25)
        for k in(-1,0,1):spike(q2,'claw','#121318',(y*1.12+k*.14,.1,.4),(k*.15,-.05,1),.3,.065,(0,-.08,0),6)
    finish('drak',pv,OUT)
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True);OUT.update(json.load(open('models.json')));shade();json.dump(OUT,open('models.json','w'),separators=(',',':'))
