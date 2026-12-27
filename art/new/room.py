# Αίθουσα 1 σε Blender. Συντεταγμένες παιχνιδιού (x, y πάνω, z προς την κάμερα) -> Blender (x, -z, y)
import bpy,sys,random,math
from math import pi,sin,cos
from mathutils import Vector
MODE,SC,SMP,OUT,RM=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5])if len(sys.argv)>5 else 0
random.seed(7);R=random.random;U=random.uniform
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def lin(h):
    r=[int(h[i:i+2],16)/255 for i in(1,3,5)];return[*(c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4 for c in r),1]
def mat(n,a,b,rough=.8,scale=2,bump=.5,bsc=14,metal=0,em=0,spec=.4):
    m=bpy.data.materials.new(n);m.use_nodes=True;T=m.node_tree;L=T.links;p=next(x for x in T.nodes if x.type=='BSDF_PRINCIPLED');I=p.inputs;I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Specular IOR Level'].default_value=spec
    g=T.nodes.new('ShaderNodeNewGeometry');oi=T.nodes.new('ShaderNodeObjectInfo')
    def N(sc,det=8):
        q=T.nodes.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=sc;q.inputs['Detail'].default_value=det;L.new(g.outputs['Position'],q.inputs['Vector']);return q
    n1=N(scale);r=T.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.3;e[1].position=.72;e[0].color=lin(a);e[1].color=lin(b);L.new(n1.outputs[0],r.inputs[0])
    isl=T.nodes.new('ShaderNodeHueSaturation');mr=T.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=.62;mr.inputs[4].default_value=1.3;L.new(g.outputs['Random Per Island'],mr.inputs[0]);L.new(mr.outputs[0],isl.inputs['Value']);L.new(r.outputs[0],isl.inputs['Color'])
    ao=T.nodes.new('ShaderNodeAmbientOcclusion');ao.inputs['Distance'].default_value=.35;ao.samples=6;mx=T.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.85;L.new(isl.outputs[0],mx.inputs[6]);L.new(ao.outputs['Color'],mx.inputs[7]);L.new(mx.outputs[2],I['Base Color'])
    n2=N(bsc);B=T.nodes.new('ShaderNodeBump');B.inputs['Strength'].default_value=bump;B.inputs['Distance'].default_value=.06;L.new(n2.outputs[0],B.inputs['Height']);L.new(B.outputs[0],I['Normal'])
    if em:I['Emission Color'].default_value=lin(b);I['Emission Strength'].default_value=em
    return m
CS=[('#4b4a52','#8b8791'),('#3f474d','#7f8d90'),('#2a2022','#5e4643')][RM];CW=[('#403c44','#7d7680'),('#363f44','#737f80'),('#241a1c','#543c38')][RM];stone=mat('stone',*CS,.72,1.6,.75);wall=mat('wall',*CW,.85,1.3,.9);lavam=mat('lavam','#ff3a00','#ffb030',.6,1.6,.3,6,0,[1,1,1.5][RM]);crust=mat('crust','#0c0605','#2a1410',.9,4,.9,18);dark=mat('dark','#0b0a0c','#141216',.95);iron=mat('iron','#17171b','#3b3a40',.42,6,.4,30,.9);wood=mat('wood','#2a1a10','#5a3a22',.7,5,.6,40);rug=mat('rug','#3a0709','#7a1216',.95,7,.8,60);gold=mat('gold','#7a5518','#c9973a',.35,8,.3,30,1);bone=mat('bone','#a3967a','#e6dcc2',.55,6,.4,30);ban=mat('ban','#4d080b','#8c1418',.9,4,.5,40);fire=mat('fire','#ff7a1a','#ffb040',.5,3,0,3,0,14);blood=mat('blood','#250204','#4a0407',.18,3,.2,10);web=mat('web','#cccccc','#ffffff',.9)
def mesh(n,V,F,m,bev=0,smooth=False):
    me=bpy.data.meshes.new(n);me.from_pydata([(x,-z,y)for x,y,z in V],[],F);o=bpy.data.objects.new(n,me);S.collection.objects.link(o);me.materials.append(m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2;b.limit_method='ANGLE'
    if smooth:
        for f in me.polygons:f.use_smooth=True
    return o
class Boxes:
    def __init__(s):s.V=[];s.F=[]
    def add(s,x,y,z,a,b,c,j=.0,ry=0):
        i=len(s.V)
        for dx,dy,dz in((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)):
            px,pz=dx*a/2,dz*c/2;px,pz=px*cos(ry)+pz*sin(ry),-px*sin(ry)+pz*cos(ry);s.V.append((x+px+U(-j,j),y+dy*b/2+U(-j,j),z+pz+U(-j,j)))
        s.F+=[tuple(i+k for k in f)for f in((3,2,1,0),(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(0,4,7,3))]
    def go(s,n,m,bev=.03):
        o=mesh(n,s.V,s.F,m,bev);bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent();bpy.ops.object.mode_set(mode='OBJECT');o.select_set(False);return o
X,Z=7,10;floorO=[];wallO=[]
# πλάκες
b=Boxes();z=-Z-1.2
while z<Z+1:
    d=U(.85,1.25);x=-X-.4
    while x<X+.4:
        w=U(.8,1.75);b.add(x+w/2,-.12+U(-.03,.025),z+d/2,w-.05,.24,d-.05,.022);x+=w
    z+=d
floorO.append(b.go('floor',stone,.035));floorO.append(mesh('under',[(-9,-.13,-13),(9,-.13,-13),(9,-.13,12),(-9,-.13,12)],[(0,1,2,3)],dark))
# χαλί, φαγωμένο
PIT=[[],[(-4.8,-.4,1.7),(4.8,-.4,1.7),(0,1.6,1.5)],[(-4.3,-3.2,1.5),(4.3,-3.2,1.5),(-4.4,3.4,1.5),(4.4,3.4,1.5)]][RM]
n=60;V=[];F=[]
for i in range(n+1):
    zz=-Z-.6+i/n*16.2
    for k in range(9):
        u=k/8*2-1;edge=(U(-.05,.05)if k in(0,8)else 0);V.append((u*1.35+edge*(1.6+sin(i*.7)),.035+.014*sin(i*.9+k)+.008*R(),zz+(U(-.25,.1)if i==n else 0)))
for i in range(n):
    for k in range(8):
        a=i*9+k;F.append((a,a+1,a+10,a+9))
o=mesh('rug',V,F,rug,0,True);o.modifiers.new('s','SOLIDIFY').thickness=.025;floorO.append(o)
if RM:bpy.data.objects.remove(floorO.pop())
for s in(-1,1):
    if RM:break
    V=[];F=[]
    for i in range(121):
        zz=-Z-.6+i/120*15.7;V+=[(s*1.08,.092,zz),(s*1.2,.092,zz)]
        if i and R()>.05:F.append((2*i-2,2*i-1,2*i+1,2*i))
    floorO.append(mesh('trim',V,F,mat('tr%d'%s,'#5a3c10','#a87a2a',.6,5,.3,30,.3)))
# τοίχοι από πέτρες
b=Boxes()
for s in(-1,1):
    y=0
    for r in range(4):
        h=.52;z=-Z-1.4+(r%2)*.5
        while z<Z+1:
            w=U(.8,1.5);b.add(s*(X+.62+U(-.05,.05)),y+h/2,z+w/2,1.2,h-.03,w-.04,.02);z+=w
        y+=h
    z=-Z-1.2
    while z<Z+1:w=U(1.3,1.9);b.add(s*(X+.6),y+.11,z+w/2,1.5,.24,w-.05,.02);z+=w
    for q in(-8.3,-3.3,2.9,7.9):b.add(s*(X-.02),1.15,q,.5,2.3,.85,.015);b.add(s*(X-.02),2.42,q,.72,.28,1.1,.015)
y=0
for r in range(8):
    h=.55;x=-X-1.2+(r%2)*.5
    while x<X+1.2:
        w=U(.8,1.5);c=x+w/2
        if abs(c)>1.75+w*.32:b.add(c,y+h/2,-Z-.75+U(-.05,.05),w-.04,h-.03,1.1,.02)
        elif y>2.7:b.add(c,y+h/2,-Z-.75,w-.04,h-.03,1.1,.02)
        x+=w
    y+=h
for k in range(11):a=pi*(k+.5)/11;b.add(cos(a)*1.95,2.45+sin(a)*1.6,-Z-.35,.62,.72,.7,.015)if False else None
for s in(-1,1):
    for q in range(5):b.add(s*1.85,.3+q*.62,-Z-.42,.68+.1*(q%2),.58,.95,.02)
for k in range(-3,4):b.add(k*.62,3.42-.045*k*k,-Z-.42,.58,.72,.95,.02)
wallO.append(b.go('walls',wall,.04))
# κολόνες
def lathe(P,x,z,m,n=40,fl=0):
    V=[];F=[]
    for y,r in P:V+=[(x+(r-(fl if k%4==0 else 0))*cos(2*pi*k/n),y,z+(r-(fl if k%4==0 else 0))*sin(2*pi*k/n))for k in range(n)]
    for a in range(len(P)-1):F+=[(a*n+(k+1)%n,a*n+k,(a+1)*n+k,(a+1)*n+(k+1)%n)for k in range(n)]
    F.append(tuple(range((len(P)-1)*n,len(P)*n)));return mesh('l',V,F,m,.012)
for x,z in[[(-4.2,-2.6),(4.2,-2.6)],[(-3.6,-4.2),(3.6,-4.2),(-3.6,3.6),(3.6,3.6)],[]][RM]:
    bb=Boxes();bb.add(x,.16,z,1.75,.32,1.75,.01);bb.add(x,2.98,z,1.7,.26,1.7,.01);wallO.append(bb.go('pb',wall,.05))
    wallO.append(lathe([(.32,.82),(.44,.84),(.5,.7),(.62,.72),(.68,.62)],x,z,wall));wallO.append(lathe([(.68,.6),(1.5,.57),(2.4,.55)],x,z,stone,48,.05));wallO.append(lathe([(2.4,.6),(2.5,.66),(2.6,.62),(2.86,.82)],x,z,wall))
    wallO.append(lathe([(1.72,.63),(1.78,.66),(1.9,.66),(1.96,.63)],x,z,iron))
# πόρτα: σκούρο βάθος με φως
wallO.append(mesh('glow',[(-1.6,0,-Z-1.5),(1.6,0,-Z-1.5),(1.6,3.5,-Z-1.5),(-1.6,3.5,-Z-1.5)],[(0,1,2,3)],mat('dg','#ffcf8a','#ffe2b0',1,1,0,1,0,2.2)))
bb=Boxes()
for s in(-1,1):
    for k in range(4):bb.add(s*(1.62+.03*k),1.5,-Z+.02+.34*k,.12,3.0,.32,.006)
wallO.append(bb.go('doors',wood,.015));bb=Boxes()
for s in(-1,1):
    for y in(.6,1.6,2.6):bb.add(s*1.58,y,-Z+.52,.16,.12,1.35,.003)
wallO.append(bb.go('bands',iron,.01))
# πυρσοί, αλυσίδες, λάβαρα, κρανία
TOR=[(s*(X-.42),2.0,q)for s in(-1,1)for q in(-8.3,-3.3,2.9,7.9)]+[(-3.1,2.7,-Z+.12),(3.1,2.7,-Z+.12)]
def tube(P,r,m,cyc=False):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;s=c.splines.new('POLY');s.points.add(len(P)-1)
    for p,q in zip(s.points,P):p.co=(q[0],-q[2],q[1],1)
    s.use_cyclic_u=cyc;o=bpy.data.objects.new('t',c);S.collection.objects.link(o);c.materials.append(m);return o
def ball(p,r,m,sc=(1,1,1),seg=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,location=(p[0],-p[2],p[1]));o=bpy.context.object;o.scale=(r*sc[0],r*sc[2],r*sc[1]);bpy.ops.object.shade_smooth();o.data.materials.append(m);return o
for x,y,z in TOR:
    wallO.append(tube([(x+(.35*(1 if x>0 else -1)if abs(x)>5 else 0),y-.35,z-(0 if abs(x)>5 else .3)),(x,y-.3,z),(x,y+.05,z)],.05,iron));wallO.append(lathe([(y-.02,.09),(y+.14,.2),(y+.2,.21)],x,z,iron,16))
    l=bpy.data.lights.new('p','POINT');l.energy=330;l.color=[(1,.48,.16),(.62,1,.62),(1,.4,.12)][RM];l.shadow_soft_size=.18;q=bpy.data.objects.new('p',l);S.collection.objects.link(q);q.location=(x,-z,y+.5)
def chain(x,y,z,n,ax):
    for i in range(n):
        P=[]
        for k in range(12):
            a=2*pi*k/12;u,v=.075*cos(a),.12*sin(a);P.append((x+(u if i%2==0 else 0),y-i*.17+v,z+(u if i%2 else 0)))
        wallO.append(tube(P,.022,iron,True))
for x in(-5.6,-4.4,4.4,5.6):chain(x,3.9,-Z-.12,U(6,12).__int__(),0)
for s in(-1,1):
    for q in(-5.8,.0,5.4):chain(s*(X-.03),2.0,q,int(U(4,8)),1)
for x in(-3.75,3.75):
    V=[];F=[]
    for i in range(13):
        for k in range(7):
            t=i/12;u=k/6*2-1;V.append((x+(-1 if x<0 else 1)*1.35*0+u*.62,3.7-t*2.35-(.45*(1-abs(u)) if i==12 else 0)+(.12*R()if i==12 else 0),-Z-.12+.05*sin(u*7+t*2)))
    for i in range(12):
        for k in range(6):a=i*7+k;F.append((a,a+7,a+8,a+1))
    o=mesh('ban',V,F,ban,0,True);o.modifiers.new('s','SOLIDIFY').thickness=.02;wallO.append(o);wallO.append(tube([(x-.75,3.72,-Z-.1),(x+.75,3.72,-Z-.1)],.045,iron))
def skull(x,y,z,s,ry):
    f=lambda a,b,c:(x+s*(a*cos(ry)+c*sin(ry)),y+s*b,z+s*(-a*sin(ry)+c*cos(ry)));return[ball(f(0,.24,0),.25*s,bone,(1,.95,1.1)),ball(f(0,.07,.12),.16*s,bone,(1,.7,1)),ball(f(.1,.23,.21),.075*s,dark),ball(f(-.1,.23,.21),.075*s,dark),ball(f(0,.13,.26),.035*s,dark)]
for s in(-1,1):
    for i in range(16):
        floorO+=skull(s*(X-.35-R()*R()*1.1),U(-.03,.02),U(-9,9),U(.75,1.05),-s*pi/2+U(-1.2,1.2))
    for i in range(26):
        x,z,a=s*(X-.3-R()*R()*1.7),U(-9.2,9.2),R()*pi;L=U(.2,.36);floorO.append(tube([(x-cos(a)*L,.05,z-sin(a)*L),(x+cos(a)*L,.05,z+sin(a)*L)],.035,bone));
        for q in(-1,1):floorO.append(ball((x+q*cos(a)*L,.05,z+q*sin(a)*L),.055,bone,seg=8))
# θρόνος
bb=Boxes();bb.add(0,.14,Z-.7,4.4,.28,2.2,.015);bb.add(0,.4,Z-.45,3.2,.28,1.5,.015);wallO.append(bb.go('step',stone,.05))
for s in(-1,1):
    for k in range(3):P=[(s*(1.5+.25*k),.3,Z-.7+.4*k),(s*(1.85+.3*k),.9+.1*k,Z-.75+.4*k),(s*(1.75+.3*k),1.6+.25*k,Z-.85+.4*k)];o=tube(P,.13,bone);o.data.splines[0].points[2].radius=.05;wallO.append(o)
    wallO+=skull(s*.95,.54,Z-.35,1.2,pi if False else 0)
# κρύπτη: ιστοί, φέρετρα, αράχνες. λάβα: λίμνες με πέτρες γύρω
if RM==1:
    wm=mat('wm','#aab4b4','#ffffff',.9,3,0,3,0,.25)
    for x,z,rr in PIT:
        A=[2*pi*(i+U(-.25,.25))/13 for i in range(13)];E=[rr*U(.92,1.12)for i in A]
        for a,e in zip(A,E):floorO.append(tube([(x,.05,z),(x+cos(a)*e,.03,z+sin(a)*e)],.012,wm))
        for k in range(1,9):
            P=[]
            for i in range(14):
                a,e=A[i%13],E[i%13];q=k/8.5;P.append((x+cos(a)*e*q,.045,z+sin(a)*e*q));a2=(a+A[(i+1)%13]+(2*pi if i%13==12 else 0))/2;P.append((x+cos(a2)*e*q*.86,.03,z+sin(a2)*e*q*.86))
            floorO.append(tube(P[:27],.008,wm))
        for q in range(4):
            a,d=R()*6.3,rr*U(.2,.8);floorO.append(ball((x+cos(a)*d,.1,z+sin(a)*d),.13,wm,(1,.8,1.7)))
        a=R()*6;sx,sz=x+cos(a)*rr*.6,z+sin(a)*rr*.6;floorO+=[ball((sx,.2,sz),.2,dark,(1,.85,1.15)),ball((sx,.17,sz+.24),.12,dark)]
        for sd in(-1,1):
            for q in range(4):t=.5+q*.45;floorO.append(tube([(sx,.18,sz+.1),(sx+sd*.3*sin(t),.42,sz+.35*cos(t)+.1),(sx+sd*.62*sin(t),.02,sz+.72*cos(t)+.1)],.024,dark))
    for s in(-1,1):
        for q in(-6.2,6.6):
            bb=Boxes();bb.add(s*(X-.75),.3,q,.95,.6,2.1,.01);wallO.append(bb.go('cof',wall,.06));bb=Boxes();bb.add(s*(X-.75)-s*.16,.7,q+.12,1.02,.16,2.2,.01,s*.16);wallO.append(bb.go('lid',stone,.05))
    for i in range(0):
        x,z=U(-6,6),U(-9,9);floorO.append(ball((x,.0,z),U(.25,.8),mat('moss%d'%i,'#0f2a14','#2c5a2a',.95,8,.8,40),(1,.04,U(.6,1.3)),14))
if RM==2:
    for x,z,rr in PIT:
        V=[(x,.03,z)]+[(x+cos(2*pi*i/48)*rr*(1+.06*sin(i*1.7)),.03,z+sin(2*pi*i/48)*rr*(1+.06*sin(i*1.7)))for i in range(48)];floorO.append(mesh('lv',V,[(0,(i+1)%48+1,i+1)for i in range(48)],lavam))
        for i in range(26):a=2*pi*i/26+U(-.08,.08);e=rr*U(1.0,1.14);floorO.append(ball((x+cos(a)*e,.03,z+sin(a)*e),U(.14,.28),crust,(1,.7,U(.8,1.3)),8))
        for i in range(9):a,e=R()*6.3,rr*math.sqrt(R())*.8;floorO.append(ball((x+cos(a)*e,.02,z+sin(a)*e),U(.12,.34),crust,(1,.18,U(.7,1.2)),9))
        l=bpy.data.lights.new('p','POINT');l.energy=260;l.color=(1,.35,.08);l.shadow_soft_size=1;q=bpy.data.objects.new('p',l);S.collection.objects.link(q);q.location=(x,-z,1.1)
    for i in range(34): # ρωγμές
        x,z=U(-6.6,6.6),U(-9.6,9.6);a=R()*6.3;P=[(x,.012,z)]
        for q in range(5):a+=U(-.8,.8);x+=cos(a)*.34;z+=sin(a)*.34;P.append((x,.012,z))
        floorO.append(tube(P,U(.008,.018),lavam))
# παλιό αίμα
for i in range(0):
    x,z,r=U(-5.5,5.5),U(-8.5,8.5),U(.25,.8)
    for k in range(7):a=R()*6.3;d=r*R()*.8;floorO.append(ball((x+cos(a)*d,.0,z+sin(a)*d),r*U(.25,.5),blood,(1,.035/r,U(.7,1.2)),14))
# φώτα
def area(loc,to,size,e,col):
    l=bpy.data.lights.new('a','AREA');l.size=size;l.energy=e;l.color=col;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);A=Vector((loc[0],-loc[2],loc[1]));B=Vector((to[0],-to[2],to[1]));o.location=A;o.rotation_euler=(B-A).to_track_quat('-Z','Y').to_euler()
area((-6,15,-8),(0,0,0),5,[1500,1500,900][RM],[(.55,.68,1),(.55,.78,1),(.8,.5,.5)][RM]);area((0,2.2,-Z-1.1),(0,0,-3),2.6,420,(1,.8,.5));area((0,14,6),(0,0,0),9,300,(.7,.62,.9))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=[(.10,.10,.17,1),(.06,.13,.14,1),(.15,.07,.06,1)][RM];w.node_tree.nodes['Background'].inputs[1].default_value=.5
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
if MODE=='floor':
    c.type='ORTHO';c.ortho_scale=20.4;co.location=(0,0,30);S.render.resolution_x,S.render.resolution_y=int(1440*SC),int(2040*SC)
    for o in wallO:o.visible_camera=False
else: # από την κάμερα του παιχνιδιού
    d=30.;c.type='PERSP';c.sensor_fit='VERTICAL';c.angle_y=math.radians(44);P=Vector((0,-d*.55,d*.84));co.location=P;co.rotation_euler=(Vector((0,.2,0))-P).to_track_quat('-Z','Y').to_euler();S.render.resolution_x,S.render.resolution_y=int(1800*SC),int(2400*SC);S.render.film_transparent=True
S.render.engine='CYCLES';S.cycles.samples=SMP;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.render.image_settings.file_format='PNG';S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.25;S.render.filepath=OUT
bpy.ops.render.render(write_still=True)
