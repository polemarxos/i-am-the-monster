# αίθουσες της φωλιάς: python3 lair.py OUT_DIR SAMPLES [δωμάτια] [στάδια]
import bpy,sys,math,random,os
from mathutils import Vector
OUT,SM=sys.argv[1],int(sys.argv[2]);RS=(sys.argv[3] if len(sys.argv)>3 else 'hp,pw,sp,rev,spike,oil,door,bat,spy').split(',');ST=[int(x) for x in (sys.argv[4] if len(sys.argv)>4 else '0,1,2,3,4').split(',')]
os.makedirs(OUT,exist_ok=True)
sc=None;R=random.Random(1);M={}
def mt(n,c,r=.7,m=0,e=0,bump=0,sc_=6,c2=None):
    a=bpy.data.materials.new(n);a.use_nodes=True;N=a.node_tree.nodes;L=a.node_tree.links;b=N['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if e:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=e
    if bump:
        g=N.new('ShaderNodeNewGeometry');t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc_;t.inputs['Detail'].default_value=9;L.new(g.outputs['Position'],t.inputs['Vector']);u=N.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.06;L.new(t.outputs['Fac'],u.inputs['Height']);L.new(u.outputs[0],b.inputs['Normal'])
        x=N.new('ShaderNodeMapRange');x.inputs[1].default_value=.35;x.inputs[2].default_value=.65;L.new(t.outputs['Fac'],x.inputs[0]);k=N.new('ShaderNodeMix');k.data_type='RGBA';k.inputs['A'].default_value=(*(c2 or [q*.35 for q in c]),1);k.inputs['B'].default_value=(*[min(1,q*1.25) for q in c],1);L.new(x.outputs[0],k.inputs['Factor']);L.new(k.outputs['Result'],b.inputs['Base Color'])
    return a
def ob(o,m,loc=None,rot=None,s=None,bev=0,sm=False):
    o=bpy.context.object
    if rot:o.rotation_euler=rot
    if s:o.scale=s
    o.data.materials.append(M[m])
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=2
    if sm:
        for p in o.data.polygons:p.use_smooth=True
    return o
P=bpy.ops.mesh
def box(x,y,z,a,b,c,m,rot=None,bev=.02):P.primitive_cube_add(size=1,location=(x,y,z));return ob(0,m,rot=rot,s=(a,b,c),bev=bev)
def cyl(x,y,z,r,h,m,rot=None,n=24):P.primitive_cylinder_add(radius=r,depth=h,location=(x,y,z),vertices=n);return ob(0,m,rot=rot,bev=.012,sm=n>12)
def con(x,y,z,r,h,m,rot=None,r2=0,n=16):P.primitive_cone_add(radius1=r,radius2=r2,depth=h,location=(x,y,z),vertices=n);return ob(0,m,rot=rot,sm=True)
def sph(x,y,z,r,m,s=None,rot=None):P.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=22,ring_count=14);return ob(0,m,s=s,rot=rot,sm=True)
def tor(x,y,z,r,q,m,rot=None):P.primitive_torus_add(major_radius=r,minor_radius=q,location=(x,y,z),major_segments=24,minor_segments=8);return ob(0,m,rot=rot,sm=True)
def tube(pts,r,m,r2=None):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=3;s=c.splines.new('NURBS');s.points.add(len(pts)-1);s.use_endpoint_u=True;s.order_u=3
    for i,p in enumerate(pts):s.points[i].co=(*p,1);s.points[i].radius=r+((r if r2 is None else r2)-r)*i/(len(pts)-1)
    o=bpy.data.objects.new('t',c);c.materials.append(M[m]);sc.collection.objects.link(o);return o
def skull(x,y,z,s=.1,a=0):
    sph(x,y,z,s,'bone',(.85,1,.95));box(x-math.sin(-a)*0,y-s*.62*math.cos(a),z-s*.62,s*.95,s*.8,s*.6,'bone',(0,0,a),.02)
    for q in(-1,1):sph(x+q*s*.36*math.cos(a)+math.sin(a)*s*.8,y-s*.8*math.cos(a)+q*s*.36*math.sin(a),z+.02*s,s*.27,'dark')
def torch(x,y,z):
    cyl(x,y,z,.028,.42,'wood',(.25,0,0),8);con(x,y-.06,z+.32,.07,.26,'fire');con(x+.02,y-.05,z+.27,.05,.18,'fire2')
    l=bpy.data.lights.new('l','POINT');l.energy=27;l.color=(1,.42,.12);l.shadow_soft_size=.12;o=bpy.data.objects.new('l',l);o.location=(x,y-.3,z+.36);sc.collection.objects.link(o)
def chain(x,y,z0,z1,m='iron',q=.05):
    z=z0;i=0
    while z>z1:tor(x,y,z,q,q*.28,m,(1.57,0,1.57*(i%2)));z-=q*1.5;i+=1
def candle(x,y,z,h=.14):
    cyl(x,y,z+h/2,.03,h,'wax',None,10);con(x,y,z+h+.04,.017,.08,'fire',None,0,8)
def barrel(x,y,s=1,m='wood',lie=0):
    rot=(1.57,0,lie) if lie else None;z=.26*s if lie else .33*s
    c=cyl(x,y,z,.23*s,.62*s,m,rot);
    for k in(-.2,0,.2):
        if lie:tor(x+math.sin(lie)*k*s*0,y+k*s,z,.236*s,.018*s,'iron',(1.57,0,0))
        else:tor(x,y,z+k*s,.236*s,.018*s,'iron')
def blood(x,y,r):cyl(x,y,.006,r,.01,'blood');[cyl(x+R.uniform(-r,r)*1.5,y+R.uniform(-r,r),.005,r*R.uniform(.12,.35),.01,'blood') for _ in range(4)]
def room(k,s):
    global R;R=random.Random(hash(k)%999 if 0 else sum(map(ord,k)))
    box(0,0,-.1,6.4,3.4,.2,'floor');
    for i in range(9):
        for j in range(5):box(-2.9+i*.72+(j%2)*.3,-1.4+j*.62,.0,.69,.59,.05,'floor',None,.03)
    for j in range(6):
        for i in range(8):box(-3+i*.86+(j%2)*.43,1.55+R.uniform(-.03,.03),.2+j*.4,.83,.35,.38,'wall',None,.045)
    for q in(-1,1):box(q*3.15,0,1.2,.3,3.2,2.6,'wall')
    if s<1:
        for _ in range(26):sph(R.uniform(-2.7,2.7),R.uniform(-.9,1.2),.05,R.uniform(.04,.16),'wall',(1,1,.7))
        for q in(-1,1):
            for a in range(6):tube([(q*2.95,1.3,2.25),(q*(2.95-.8*math.cos(a*.31)),1.25,2.25-.8*math.sin(a*.31))],.006,'web')
            for r in(.3,.5,.7):tube([(q*(2.95-r*math.cos(a*.31)),1.25,2.25-r*math.sin(a*.31)) for a in range(6)],.005,'web')
    else:torch(-2.25,1.3,1.35);torch(2.25,1.3,1.35)
    if s>3:
        for q in(-1.35,1.35):torch(q,1.3,1.55)
        for q in(-1,1):
            box(q*2.7,1.3,1.65,.42,.03,1.0,'cloth');skull(q*2.7,1.24,1.75,.12)
        for _ in range(60):cyl(R.uniform(-2.8,2.8),R.uniform(-1.1,1.1),.04,.04,.012,'gold',(R.random(),R.random(),0),12)
    if s>2:
        for q in(-1,1):
            for i in range(5):skull(q*(2.45+.18*(i%3)),.95-.2*(i//3),.1+.17*(i//3),.11,R.uniform(-.5,.5))
    if s:ROOM[k](s)
def r_hp(s):
    n=[0,2,3,4,5][s]
    for i in range(n):
        x=-1.9+i*3.8/max(1,n-1);
        for q in(-.36,.36):cyl(x+q,.85,.75,.03,1.5,'wood',None,8)
        cyl(x,.85,1.45,.03,.9,'wood',(0,1.57,0),8);cyl(x,.85,.25,.03,.9,'wood',(0,1.57,0),8);o=sph(x,.83,.86,.34,'hide' if i%2 else 'hide2',(1.0,.07,1.5));
        for a in(-1,1):
            for b in(.35,1.35):tube([(x+a*.22,.83,b+(.12 if b<1 else -.12)),(x+a*.36,.83,b+(-.05 if b<1 else .05))],.008,'rope')
    if s>1:box(0,-.1,.35,1.5,.6,.1,'wood');[box(q,-.1,.16,.1,.5,.32,'wood') for q in(-.6,.6)];sph(0,-.1,.46,.4,'hide2',(1.5,.7,.16));blood(.2,-.7,.35);box(.55,-.28,.45,.4,.07,.02,'steel',(0,0,.4))
    if s>2:[(chain(q,.2,2.6,1.75),sph(q,.2,1.35,.24,'flesh',(.8,.7,1.7)),blood(q,.2,.2)) for q in(-1.2,1.2)]
    if s>3:sph(0,.6,2.0,.5,'hide',(1.9,.12,.55));[con(q*.9,.5,2.2,.07,.5,'bone',(0,q*.6,0)) for q in(-1,1)];skull(0,.42,2.05,.24)
def r_pw(s):
    box(0,.0,.3,.9,.5,.5,'wood');w=cyl(0,-.05,.85,.45,.18,'stone2',(1.57,0,0),32);cyl(0,-.05,.85,.05,.5,'iron',(1.57,0,0));[box(q,0,.6,.09,.12,.75,'wood') for q in(-.32,.32)]
    n=[0,3,5,7,9][s]
    for i in range(n):
        x=-2.3+i*4.6/max(1,n-1)
        if abs(x)<.5 and s<3:x+=.01
        con(x,1.25,1.25+.1*(i%2),.09,.85+.1*(i%3),'steel' if s>1 else 'iron',(.12,.0,0),0,4);box(x,1.24,.80,.3,.06,.06,'gold' if s>3 else 'wood');cyl(x,1.24,.66,.03,.24,'wood',None,8)
    if s>1:box(-1.7,.1,.4,.6,.4,.12,'iron');box(-1.7,.1,.18,.3,.28,.35,'iron');con(-2.1,.1,.42,.1,.4,'iron',(0,-1.57,0))
    if s>2:cyl(1.75,.2,.3,.45,.6,'stone2');cyl(1.75,.2,.6,.36,.06,'fire2');[con(1.75+R.uniform(-.25,.25),.2+R.uniform(-.2,.2),.78,.08,.35,'fire') for _ in range(7)];[con(1.6+i*.15,.1,.85,.03,.6,'hot',(.3,.3*i-.3,0),0,4) for i in range(3)]
    if s>3:
        for i in range(5):a=-.8+i*.4;con(math.sin(a)*.75,1.0,1.75+math.cos(a)*.45,.11,.9,'gold',(0,a,0),0,8)
        skull(0,.9,1.7,.2)
def r_sp(s):
    n=[0,2,3,4,5][s]
    for i in range(n):
        x=-1.8+i*3.6/max(1,n-1);cyl(x,.35,.28+.03*s,.022+.008*s,1.0,'iron',(0,1.57,0),10);[sph(x+q*.48,.35,.28,.17+.035*s,'stone2') for q in(-1,1)]
    if s>1:[chain(q,.95,2.6,1.35-.1*abs(q)) or tor(q,.95,1.2-.1*abs(q),.15,.028,'iron',(1.57,0,0)) for q in(-1.4,-.5,.5,1.4)]
    if s>2:
        tor(0,.95,1.0,.78,.07,'wood',(1.57,0,0));[cyl(0,.95,1.0,.025,1.5,'wood',(0,a*.785,0),8) for a in range(4)];[cyl(q,.95,.5,.05,1.0,'wood',(0,-q*.6,0),8) for q in(-.35,.35)]
    if s>3:[(box(q,-.2,.12,.7,.7,.24,'stone2'),sph(q,-.2,.62,.38,'gold')) for q in(-2.0,2.0)];[con(q*1.0,1.15,2.0,.09,.7,'bone',(0,q*.9,0)) for q in(-1,1)];skull(0,1.1,2.0,.24)
def r_rev(s):
    box(0,.35,.25,1.5,.8,.5,'stone2');box(0,.35,.53,1.7,.95,.08,'stone2');h=.17+.04*s;sph(0,.3,.72+.04*s,h,'heart',(1,.85,1.2));[tube([(q*.05,.3,.9),(q*.16,.3,1.05+.04*s),(q*.3,.35,1.0+.05*s)],.035,'heart') for q in(-1,1)]
    l=bpy.data.lights.new('h','POINT');l.energy=8*s;l.color=(1,.08,.04);o=bpy.data.objects.new('h',l);o.location=(0,-.2,1.2);sc.collection.objects.link(o)
    for i in range(3+3*s):a=i/(3+3*s)*6.283;candle(math.cos(a)*(1.35+.2*(i%2)),.25+math.sin(a)*.75,.03,.1+.12*R.random())
    if s>1:tor(0,.25,.035,1.5,.02,'blood');[tube([(math.cos(a*2.513)*1.45,.25+math.sin(a*2.513)*.85,.04),(math.cos((a+1)*2.513)*1.45,.25+math.sin((a+1)*2.513)*.85,.04)],.016,'blood') for a in range(5)]
    if s>2:[(cyl(q,1.0,.9,.16,1.8,'stone2'),box(q,1.0,1.85,.45,.45,.12,'stone2'),skull(q,.95,2.03,.13)) for q in(-1.5,1.5)];[tube([(q*.08,.35,.8),(q*.9,.7,1.5),(q*1.5,.95,1.6)],.022,'heart') for q in(-1,1)]
    if s>3:
        for i in range(9):a=-1.3+i*.325;con(math.sin(a)*.75,1.05,1.35+math.cos(a)*.75,.05,.55,'gold',(0,a,0),0,8)
        tor(0,1.05,1.35,.62,.05,'gold',(1.57,0,0))
def r_spike(s):
    n=[0,5,8,11,13][s]
    for j in range([0,2,3,4,4][s]):
        for i in range(n):con(-2.3+i*4.6/(n-1)+(j%2)*.15,-.6+j*.45,.3+.05*s,.06+.008*s,.55+.12*s,'steel' if s>1 else 'wood',(R.uniform(-.12,.12),R.uniform(-.12,.12),0),0,8)
    if s>1:[blood(R.uniform(-2,2),R.uniform(-.8,.8),.22) for _ in range(s*2)]
    if s>2:[(skull(q,.3,.92,.13),) for q in(-1.5,.2,1.7)];[cyl(-1.0+q*2.2,.0,.75,.05,.5,'bone',(1.2,.5,0),8) for q in(0,1)]
    if s>3:[con(-2.4+i*.6,.9,2.35,.09,.8,'steel',(3.14,0,0),0,8) for i in range(9)];box(0,.9,2.72,5.4,.5,.12,'iron')
def r_oil(s):
    for i in range([0,2,4,5,6][s]):barrel(-2.2+i*.55 if i<3 else 1.0+(i-3)*.58,.95-(i%2)*.15,1+.1*s)
    if s>1:sph(0,.2,.55,.5,'iron',(1,1,.85));tor(0,.2,.85,.43,.05,'iron');cyl(0,.2,.86,.4,.03,'oil');[cyl(q*.33,.2+(-.2 if q else .25),.12,.05,.3,'iron') for q in(-1,1,0)];[con(R.uniform(-.3,.3),.1+R.uniform(-.2,.2),.12,.08,.26,'fire') for _ in range(6)]
    cyl(.9,-.65,.008,.3+.13*s,.012,'oil');cyl(-1.1,-.75,.008,.2+.1*s,.012,'oil')
    if s>2:[(tube([(q*.4,1.2,1.9),(q*1.2,1.2,1.95),(q*1.9,1.15,1.7),(q*1.9,1.0,1.2)],.06,'copper')) for q in(-1,1)];sph(0,1.2,1.75,.34,'copper');tube([(0,1.0,1.6),(0,.5,1.35),(0,.25,1.05)],.045,'copper')
    if s>3:skull(0,.98,1.8,.2);[tor(0,1.2,1.75,.36,.03,'gold',(1.57,a,0)) for a in(0,.8)];[con(q,.2,1.0,.07,.5,'bone',(0,q*1.1,0)) for q in(-.55,.55)]
def r_door(s):
    m='wood' if s<3 else 'iron'
    for i in range(6):box(-.75+i*.3,1.25,.95,.28,.14,1.9,m)
    for z in(.4,1.0,1.55)[:1+min(s,2)]:box(0,1.15,z,1.85,.05,.13,'iron' if s<4 else 'gold')
    [box(q,1.2,1.0,.24,.4,2.1,'stone2') for q in(-1.08,1.08)];box(0,1.2,2.1,2.4,.4,.24,'stone2')
    for i in range(s*2):x=-.6+.4*(i%4);z=.55+.45*(i//4);box(x,1.04,z,.17,.09,.17,'brass');tor(x,1.04,z+.12,.055,.016,'steel',(1.57,0,0))
    if s>1:[tube([(q*1.1,1.0,1.85),(0,.9,1.0+.05*q),(-q*1.1,1.0,.3)],.035,'iron') for q in(-1,1)]
    if s>2:[con(-.75+i*.3,1.05,1.75,.05,.3,'steel',(1.57,0,0),0,8) for i in range(6)];sph(-1.95,.3,.45,.42,'stone2');chain(-1.95,.3,2.6,.9)
    if s>3:skull(0,.95,1.35,.27);[con(q*.42,.95,1.72,.08,.55,'bone',(0,q*.6,0)) for q in(-1,1)]
def bat(x,y,z,s=1):
    sph(x,y,z,.09*s,'bat',(1,.9,1.5));sph(x,y-.03*s,z-.17*s,.075*s,'bat');[con(x+q*.04*s,y-.03*s,z-.25*s,.025*s,.08*s,'bat',(3.14,0,0)) for q in(-1,1)];[sph(x+q*.03*s,y-.1*s,z-.17*s,.012*s,'eye') for q in(-1,1)]
    for q in(-1,1):sph(x+q*.1*s,y+.01,z,.13*s,'bat',(.5,.25,1.45))
def r_bat(s):
    tube([(-2.8,.7,2.15),(-1,.75,2.3),(1,.7,2.25),(2.8,.75,2.1)],.05,'wood')
    n=[0,3,6,9,12][s]
    for i in range(n):x=-2.4+i*4.8/max(1,n-1);bat(x,.65+.1*(i%2),1.93-.05*(i%3),1+.12*s)
    if s>1:[(cyl(q,.8,.6,.05,1.2,'wood',None,8),box(q,.8,1.2,.7,.35,.05,'wood'),sph(q,.8,1.3,.16,'flesh',(1.3,1,.6))) for q in(-1.6,1.6)];blood(-1.6,.5,.2);blood(1.6,.5,.2)
    if s>2:[(tor(q,.3,.9,.36,.02,'iron'),tor(q,.3,.3,.36,.02,'iron'),[cyl(q+math.cos(a*.785)*.36,.3+math.sin(a*.785)*.36,.6,.014,.9,'iron',None,6) for a in range(8)],sph(q,.3,.35,.14,'bone')) for q in(-.6,.6)]
    if s>3:bat(0,.35,1.75,3.0)
def r_spy(s):
    box(0,.3,.55,1.6,.7,.08,'wood');[box(q,.3,.27,.09,.6,.54,'wood') for q in(-.7,.7)];box(-.1,.25,.6,.95,.55,.012,'paper',(0,0,.1));candle(.6,.35,.59);[tube([(-.4,.1,.61),(-.1,.3,.612),(.2,.15,.61)],.008,'blood')]
    if s>1:[(box(x,1.32,1.35,.5,.02,.6,'paper',(0,.06*(i%3-1),0)),con(x,1.28,1.63,.025,.1,'steel',(1.57,0,0))) for i,x in enumerate((-1.5,-.85,.85,1.5))];[tube([(a,1.27,1.5),(b,1.26,1.25)],.006,'blood') for a,b in((-1.5,-.85),(-.85,.85),(.85,1.5))]
    if s>2:cyl(1.75,.2,.55,.04,1.1,'wood',(.0,.15,0),8);cyl(1.75,.0,1.2,.1,.95,'brass',(1.1,0,.3));tor(1.62,-.42,1.42,.11,.02,'gold',(1.1,0,.3));box(-1.95,.6,.5,.7,.4,1.0,'wood');[box(-2.2+i*.12,.38,.3+.38*j,.09,.05,.3,['cloth','hide','paper'][i%3]) for i in range(5) for j in range(2)]
    if s>3:sph(0,.95,1.65,.4,'eyew');sph(0,.62,1.65,.2,'eyei',(1,.45,1));sph(0,.54,1.65,.09,'dark',(.45,.5,1.3));[tube([(math.cos(a*.7)*.36,.98,1.65+math.sin(a*.7)*.36),(math.cos(a*.7)*.75,1.2,1.65+math.sin(a*.7)*.7)],.03,'flesh',.008) for a in range(9)]
ROOM=dict(hp=r_hp,pw=r_pw,sp=r_sp,rev=r_rev,spike=r_spike,oil=r_oil,door=r_door,bat=r_bat,spy=r_spy)
for k in RS:
    for s in ST:
        bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;M.clear()
        M.update(floor=mt('a',(.17,.15,.16),.85,0,0,.6,5),wall=mt('b',(.20,.175,.18),.9,0,0,.8,4),wood=mt('c',(.16,.085,.04),.75,0,0,.6,9),iron=mt('d',(.11,.11,.125),.42,.9,0,.3,12),steel=mt('e',(.55,.56,.6),.22,1),bone=mt('f',(.52,.43,.29),.6,0,0,.35,9),dark=mt('g',(.006,.004,.004),1),
            hide=mt('h',(.22,.10,.05),.8,0,0,.7,8),hide2=mt('i',(.36,.17,.12),.6,0,0,.6,7),rope=mt('j',(.3,.22,.12),.9),blood=mt('k',(.16,.004,.003),.12),flesh=mt('l',(.34,.035,.025),.3,0,0,.7,8),fire=mt('m',(1,.30,.04),1,0,14),fire2=mt('n',(1,.12,.01),1,0,5),web=mt('o',(.45,.45,.48),1),wax=mt('p',(.6,.5,.35),.5),
            gold=mt('q',(.75,.42,.09),.25,1),cloth=mt('r',(.26,.012,.012),.9,0,0,.3,14),stone2=mt('s',(.23,.215,.21),.8,0,0,.7,6),hot=mt('t',(1,.2,.02),1,0,3),heart=mt('u',(.42,.012,.012),.18,0,0,.5,9),oil=mt('v',(.008,.007,.005),.04),copper=mt('w',(.55,.21,.09),.3,1,0,.2,9),brass=mt('x',(.5,.32,.1),.35,1),bat=mt('y',(.035,.025,.03),.6,0,0,.3,14),eye=mt('z',(1,.1,.02),1,0,6),paper=mt('A',(.48,.38,.23),.9,0,0,.2,9),eyew=mt('B',(.6,.5,.42),.12,0,0,.1,6),eyei=mt('C',(.75,.28,.02),.15,0,.25))
        room(k,s)
        w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.35,.42,.7,1);b.inputs[1].default_value=.16
        l=bpy.data.lights.new('k','AREA');l.energy=[45,90,100,105,110][s];l.size=3;l.color=(.75,.8,1) if s<1 else (1,.82,.66);o=bpy.data.objects.new('k',l);o.location=(-1.5,-3.2,3.6);o.rotation_euler=(.75,0,-.4);sc.collection.objects.link(o)
        c=bpy.data.cameras.new('c');c.lens=34;o=bpy.data.objects.new('c',c);o.location=(0,-5.1,1.75);o.rotation_euler=(Vector((0,.6,.98))-Vector(o.location)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);sc.camera=o
        sc.render.engine='CYCLES';sc.cycles.samples=SM;sc.cycles.use_denoising=True;sc.cycles.max_bounces=4;sc.render.resolution_x=640;sc.render.resolution_y=290;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.12
        sc.render.image_settings.file_format='PNG';sc.render.filepath=f'{OUT}/{k}{s}.png';bpy.ops.render.render(write_still=True);print('OK',k,s,flush=True)
