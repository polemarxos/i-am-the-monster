# Οι τόποι των τεράτων (3 χιόνι, 4 καράβι, 5 δάσος, 6 τάφος, 7 ναός, 8 ιερό). Ίδιοι όγκοι με το room.py, για να ταιριάζει η προβολή στο παιχνίδι
import sys
src=open('/home/claude/gfx/room.py').read();N_=int(sys.argv[5]);sys.argv[5]='0'
head=src[:src.index('CS=[(')].replace("RM=sys.argv[1]","RM=sys.argv[1]")
exec(head);RM=N_;random.seed(20+RM)
iron=mat('iron','#17171b','#3b3a40',.42,6,.4,30,.9);dark=mat('dark','#0b0a0c','#141216',.95);bone=mat('bone','#a3967a','#e6dcc2',.55,6,.4,30);gold=mat('gold','#7a5518','#c9973a',.35,8,.3,30,1)
a=src.index('def mesh(');b=src.index('# πλάκες');exec(src[a:b])
a=src.index('def lathe(');b=src.index('for x,z in[[(-4.2');exec(src[a:b])
a=src.index('def tube(');b=src.index('for x,y,z in TOR');exec(src[a:b])
a=src.index('def skull(');b=src.index('for s in(-1,1):\n    for i in range(16)');exec(src[a:b])
TOR=[(s*(X-.42),2.0,q)for s in(-1,1)for q in(-8.3,-3.3,2.9,7.9)]+[(-3.1,2.7,-Z+.12),(3.1,2.7,-Z+.12)]
F_,W_=floorO,wallO
def noise(x,z):return sin(x*1.7+z*.6)*.5+sin(z*2.3-x*.9)*.3+sin(x*4.1+z*3.3)*.2
def ground(m,h=.05,n=90,cut=[]):
    V=[];Q=[];nx,nz=int(n*.72),n
    for i in range(nz+1):
        for j in range(nx+1):
            x,z=-7.4+14.8*j/nx,-11.4+22*i/nz;y=h*noise(x,z)+h*.35*U(-1,1)
            for px,pz,r in cut:
                d=math.hypot(x-px,z-pz)
                if d<r*1.15:y-=.5*max(0,1-(d/(r*1.02))**6)
            V.append((x,y-.03,z))
    for i in range(nz):
        for j in range(nx):a=i*(nx+1)+j;Q.append((a,a+1,a+nx+2,a+nx+1))
    o=mesh('gr',V,Q,m,0,True);F_.append(o);return o
def disc(x,z,r,m,y=.0,k=40,wob=.04):
    V=[(x,y,z)]+[(x+cos(2*pi*i/k)*r*(1+wob*sin(i*1.7)),y,z+sin(2*pi*i/k)*r*(1+wob*sin(i*1.7)))for i in range(k)];o=mesh('d',V,[(0,(i+1)%k+1,i+1)for i in range(k)],m);F_.append(o);return o
def lump(p,r,m,sc=(1,1,1),st=.35,sub=3,fr=1.6):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=1,location=(0,0,0));o=bpy.context.object;q=U(0,50)
    for v in o.data.vertices:
        c=v.co;d=1+st*(sin(c.x*fr*2+q)*sin(c.y*fr*2.3+q*1.3)+.5*sin(c.z*fr*3.1+q)*sin(c.x*fr*4.2)+.25*sin(c.y*fr*8+q));c*=d
    o.scale=(r*sc[0],r*sc[2],r*sc[1]);o.location=(p[0],-p[2],p[1]);o.rotation_euler[2]=0;bpy.ops.object.shade_smooth();o.data.materials.append(m);return o
def cone(p,q,r,m):
    o=tube([p,tuple((a+b)/2 for a,b in zip(p,q)),q],r,m);S_=o.data.splines[0].points;S_[0].radius=1;S_[1].radius=.6;S_[2].radius=.05;return o
def boxes(L,m,bev=.03,to=None,j=.01):
    b=Boxes()
    for q in L:b.add(*q[:6],j,q[6]if len(q)>6 else 0)
    o=b.go('bx',m,bev);(W_ if to is None else to).append(o);return o
def torch(m=None,wallr=1):
    for x,y,z in TOR:
        W_.append(tube([(x+(.35*(1 if x>0 else -1)if abs(x)>5 else 0),y-.35,z-(0 if abs(x)>5 else .3)),(x,y-.3,z),(x,y+.05,z)],.05,iron));W_.append(lathe([(y-.02,.09),(y+.14,.2),(y+.2,.21)],x,z,iron,16))
        l=bpy.data.lights.new('p','POINT');l.energy=TE;l.color=TC;l.shadow_soft_size=.18;q=bpy.data.objects.new('p',l);S.collection.objects.link(q);q.location=(x,-z,y+.5)
def light(x,y,z,e,c,r=.6):l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=c;l.shadow_soft_size=r;q=bpy.data.objects.new('p',l);S.collection.objects.link(q);q.location=(x,-z,y)
def stones(m,j=.03,hs=.52,rows=4,back=8):
    b=Boxes()
    for s in(-1,1):
        y=0
        for r in range(rows):
            z=-Z-1.4+(r%2)*.5
            while z<Z+1:w=U(.8,1.6);b.add(s*(X+.66),y+hs/2,z+w/2,1.2,hs-.03,w-.04,j);z+=w
            y+=hs
    y=0
    for r in range(back):
        h=.55;x=-X-1.2+(r%2)*.5
        while x<X+1.2:
            w=U(.8,1.5);c=x+w/2
            if abs(c)>1.75+w*.32 or y>2.7:b.add(c,y+h/2,-Z-.75,w-.04,h-.03,1.1,j)
            x+=w
        y+=h
    W_.append(b.go('st',m,.04))
def door(m,col='#ffcf8a',e=2.2,jamb=1):
    W_.append(mesh('glow',[(-1.6,0,-Z-1.5),(1.6,0,-Z-1.5),(1.6,3.5,-Z-1.5),(-1.6,3.5,-Z-1.5)],[(0,1,2,3)],mat('dg',col,col,1,1,0,1,0,e)))
    if jamb:
        L=[(s*1.85,.3+q*.62,-Z-.42,.68+.1*(q%2),.58,.95)for s in(-1,1)for q in range(5)]+[(k*.62,3.42-.045*k*k,-Z-.42,.58,.72,.95)for k in range(-3,4)];boxes(L,m,.04,j=.02)
POSTS=[(s,q)for s in(-1,1)for q in(-8.3,-3.3,2.9,7.9)]
PITS={3:[(-4.4,-2.4,1.5),(4.3,3.2,1.6)],4:[(-4.3,3.0,1.5),(4.4,-3.4,1.5)],5:[(-4.5,-1.8,1.7),(4.5,2.6,1.8)],6:[(-4.4,.4,1.45),(4.4,.4,1.45)],7:[(-4.5,-4.6,1.3),(4.5,-4.6,1.3)],8:[(-4.6,1.8,1.7),(4.6,-3.4,1.7)],9:[],10:[],11:[]}[RM]
PIL_={3:[(3.9,-4.4),(-4.1,4.6)],4:[(-4.0,-5.2),(4.1,4.9)],5:[(-3.6,-5.2),(4.1,-3.0),(-4.4,4.4)],6:[(-3.5,-4.4),(3.5,-4.4),(-3.5,4.6),(3.5,4.6)],7:[(-4.1,-.6),(4.1,-.6),(-4.1,5.0),(4.1,5.0)],8:[(-3.7,-3.8),(3.7,3.4)],9:[],10:[],11:[]}[RM]
TE,TC=300,(1,.48,.16);MOON=(1500,(.55,.68,1));WORLD=((.10,.10,.17,1),.5);DL=(420,(1,.8,.5))
if RM==3:
    snow=mat('snow','#8fa3bd','#e4edf6',.75,1.2,.35,20,0,0,.5);ice=mat('ice','#6fa6c8','#d5f0fa',.12,2,.25,8,0,0,.9);rock=mat('rock','#23272f','#59616d',.85,1.5,1.,9);water=mat('water','#02080f','#08202e',.05,2,.15,6,0,0,.8);TE,TC=330,(1,.5,.2);MOON=(2600,(.6,.76,1));WORLD=((.12,.17,.27,1),.7);DL=(500,(.45,.75,1))
    ground(snow,.07,110,PITS)
    for x,z,r in PITS:
        disc(x,z,r*1.02,water,-.13)
        for i in range(17):a=2*pi*i/17+U(-.1,.1);e=r*U(.93,1.1);o=lump((x+cos(a)*e,.0,z+sin(a)*e),U(.18,.36),ice,(1,.35,U(.7,1.2)),.25,2);F_.append(o)
        for i in range(4):a,e=R()*6.3,r*U(.1,.6);o=boxes([(x+cos(a)*e,-.09,z+sin(a)*e,U(.35,.7),.07,U(.3,.6),R()*3)],ice,.02,F_)
    for i in range(46):# πατημασιές
        t=i/46;x=(.45 if i%2 else -.45)+sin(t*9)*.8;z=-10+t*19;o=ball((x,-.02,z),.17,mat('ft%d'%i,'#66809d','#8fa6c0',.9),(1,.12,1.6),10);F_.append(o)
    for i in range(30):x,z=U(-6.6,6.6),U(-9.6,9.6);F_.append(lump((x,-.02,z),U(.08,.3),rock if R()<.6 else snow,(1,.6,1),.4,2))
    for s in(-1,1):
        z=-11
        while z<10.6:
            r=U(.75,1.15);W_.append(lump((s*(X+.95),U(.35,.7),z),r,rock,(.72,U(.95,1.25),1),.4,4));W_.append(lump((s*(X+1.0),U(1.35,1.65),z+U(-.2,.2)),r*.82,snow,(.72,.42,1.05),.2,3));z+=r*1.05
    for s in(-1,1):
        for x in(2.6,3.9,5.2,6.6,8):
            for y in(.8,2.1,3.2):W_.append(lump((s*x+U(-.2,.2),y,-Z-.95),U(.95,1.2),rock,(1,1,.55),.4,4))
            W_.append(lump((s*x,3.95,-Z-.9),1.0,snow,(1.1,.4,.6),.2,3))
    for s,q in POSTS:W_.append(lump((s*(X+.05),1.1,q),.5,rock,(.75,2.2,1.05),.3,3));W_.append(lump((s*(X+.02),2.33,q),.42,snow,(.85,.45,1.2),.15,3))
    for s in(-1,1):W_.append(lump((s*1.95,1.5,-Z-.45),.5,ice,(.85,3.2,1),.25,4))
    W_.append(lump((0,3.75,-Z-.55),1,ice,(2.35,.62,.6),.25,4));door(ice,'#8fd6ff',1.6,0)
    for i in range(18):x=U(-1.7,1.7);W_.append(cone((x,3.4,-Z-.15),(x,3.4-U(.3,.95),-Z-.15),U(.05,.09),ice))
    for x,z in PIL_:W_.append(lathe([(0,.84),(.35,.78),(.8,.6),(1.5,.55),(2.2,.6),(2.7,.72),(3.05,.6)],x,z,ice,9));W_.append(lump((x,3.05,z),.75,snow,(1,.3,1),.12,3))
    W_.append(lump((0,.12,Z-.7),1,snow,(2.1,.17,1),.1,4));W_.append(lump((0,.42,Z-.45),1,ice,(1.5,.16,.7),.15,4))
    for s in(-1,1):
        for q in range(5):F_.extend(skull(s*(X-.5-R()*.6),0,U(-8,8),.9,R()*6))
if RM==4:
    pl=mat('pl','#2c1a0e','#6e4a2a',.7,1.4,.7,34);pd=mat('pd','#160c07','#3a2415',.8,2,.8,30);water=mat('water','#01060a','#04222a',.05,1.5,.5,5,0,0,.9);rope=mat('rope','#6b5637','#a38a5e',.95,20,.9,60);sail=mat('sail','#8d8168','#cfc4a6',.95,2,.4,30);redp=mat('redp','#4a0f0c','#8a2218',.7,3,.5,20);MOON=(1900,(.5,.72,1));WORLD=((.05,.11,.16,1),.7);TE,TC=300,(1,.62,.24)
    b=Boxes();x=-X-.4
    while x<X+.4:
        w=.42;z=-Z-4-R()*2
        while z<Z+1.2:
            L=U(2.6,4.6);cx,cz=x+w/2,z+L/2;segs=[(z,z+L-.03)]
            for px,pz,r in PITS:
                n_=[]
                for a,c in segs:
                    if abs(cx-px)<r:
                        h=math.sqrt(r*r-(cx-px)**2);lo,hi=pz-h+U(-.22,.22),pz+h+U(-.22,.22)
                        if a<lo:n_.append((a,min(c,lo)))
                        if c>hi:n_.append((max(a,hi),c))
                    else:n_.append((a,c))
                segs=n_
            for a,c in segs:
                if c-a>.08:b.add(cx,-.07+U(-.012,.012),(a+c)/2,w-.025,.14,c-a,.004)
            z+=L
        x+=w
    F_.append(b.go('deck',pl,.012));F_.append(mesh('sea',[(-9,-.55,-13),(9,-.55,-13),(9,-.55,12),(-9,-.55,12)],[(0,1,2,3)],water))
    for x,z,r in PITS:
        light(x,.3,z,16,(.2,.8,.9),.8)
        for i in range(12):a=2*pi*i/12+U(-.2,.2);F_.append(cone((x+cos(a)*r*1.0,-.02,z+sin(a)*r),(x+cos(a)*r*U(.6,.8),U(-.2,.12),z+sin(a)*r*U(.6,.8)),U(.05,.1),pd))
    for i in range(70):F_.append(ball((U(-6.8,6.8),.0,U(-9.8,9.8)),.022,iron,seg=6))
    for x,z in((-5.9,-5.6),(5.8,6.2),(5.7,.4)):
        for k in range(4):F_.append(tube([(x+(.2+.085*k)*cos(t/20*6.283),.045,z+(.2+.085*k)*sin(t/20*6.283))for t in range(20)],.042,rope,True))
    L=[]
    for s in(-1,1):
        for r in range(4):
            z=-Z-1.4-R()
            while z<Z+1:w=U(2,3.4);L.append((s*(X+.6),.26+r*.44,z+w/2,1.05,.42,w-.03));z+=w
    boxes(L,pl,.02);boxes([(s*(X+.6),1.97,-.2,1.28,.2,22.6)for s in(-1,1)],redp,.05);boxes([(s*(X-.02),1.2,q,.5,2.4,.6)for s,q in POSTS]+[(s*(X-.02),2.45,q,.7,.22,.85)for s,q in POSTS],pd,.05)
    for s in(-1,1):
        for q in(-5.8,.0,5.4):W_.append(tube([(s*(X-.03),1.85,q-1.9+k*.38+0)if 0 else(s*(X-.04),1.8-.5*math.sin(k/10*pi),q-1.9+k*.38)for k in range(11)],.05,rope))
    L=[]
    for r in range(10):
        x=-X-1.3-R()
        while x<X+1.3:
            w=U(1.4,2.6);c=x+w/2
            if abs(c)-w/2>1.7 or r*.45>2.9:L.append((c,.22+r*.45,-Z-.8,w-.03,.43,.9))
            elif abs(c)+w/2>1.7 and abs(c)>1.7:
                e=abs(c)+w/2;cc=(1.72+e)/2*(1 if c>0 else -1);L.append((cc,.22+r*.45,-Z-.8,e-1.72,.43,.9))
            x+=w
    boxes(L,pl,.02);boxes([(s*1.85,1.55,-Z-.4,.5,3.1,.9)for s in(-1,1)]+[(0,3.35,-Z-.4,4.4,.5,.9)],redp,.05);boxes([(s*x,2.2,-Z-.32,.22,4.4,.3)for s in(-1,1)for x in(3.2,5.4,6.9)]+[(s*5,4.35,-Z-.5,6.4,.24,.7)for s in(-1,1)],pd,.04)
    win=mat('win','#ffb050','#ffd890',1,1,0,1,0,3.)
    for s in(-1,1):boxes([(s*4.3,2.3,-Z-.33,1.1,1.0,.06)],win,.01);boxes([(s*4.3+d,2.3,-Z-.29,.07,1.1,.06)for d in(-.55,-.18,.18,.55)]+[(s*4.3,2.3+d,-Z-.29,1.2,.07,.06)for d in(-.5,0,.5)],pd,.01)
    door(pd,'#ffb860',1.8,0)
    for x,z in PIL_:
        W_.append(lathe([(0,.84),(.3,.8),(.34,.62),(1.2,.58),(3.1,.55)],x,z,pl,20))
        for y in(.8,1.5,2.4):W_.append(lathe([(y-.07,.63),(y+.07,.63)],x,z,iron,20))
        for y in(1.0,1.08,1.16,1.24):W_.append(tube([(x+.62*cos(t/20*6.283),y,z+.62*sin(t/20*6.283))for t in range(20)],.045,rope,True))
    boxes([(0,.14,Z-.7,4.2,.27,2.0)],pd,.03);boxes([(0,.42,Z-.45,2.2,.28,1.1)],pl,.04);boxes([(s*.7,.42,Z-.45,.12,.31,1.16)for s in(-1,1)],gold,.02)
    for i in range(20):W_.append(ball((U(-1,1),.57,Z-.45+U(-.4,.4)),.07,gold,(1,.35,1),10))
if RM==5:
    soil=mat('soil','#15120a','#3d3a1e',.95,1.1,1.,16);moss=mat('moss','#16240e','#3f5a22',.95,3,.9,40);bark=mat('bark','#1a120c','#4a3624',.9,3,1.,12);leaf=mat('leaf','#1a2a10','#48682a',.8,2,.4,30);dead=mat('dead','#4a2410','#9a5a22',.85,3,.3,20);swamp=mat('swamp','#0a1a08','#2c4a14',.08,1.4,.3,8,0,.04,.7);cap=mat('cap','#7a100c','#c42a1a',.4,5,.2,20);stem=mat('stem','#b8ac90','#e8dfc8',.7);TE,TC=280,(1,.5,.18);MOON=(1500,(.5,.78,.9));WORLD=((.06,.12,.10,1),.6)
    ground(soil,.08,110,PITS)
    for i in range(40):x,z=U(-6.8,6.8),U(-9.8,9.8);F_.append(lump((x,-.05,z),U(.25,.8),moss,(1,.12,U(.7,1.2)),.2,3))
    V=[];Q=[]
    for i in range(1500):
        x,z,a,r=U(-7,7),U(-10.2,10.2),R()*6.3,U(.05,.11)
        if any(math.hypot(x-p,z-q)<k*1.02 for p,q,k in PITS)and R()<.93:continue
        y=U(.03,.09);n=len(V);V+=[(x+cos(a+k*pi/2)*r*(1 if k%2 else 1.7),y+U(-.02,.03),z+sin(a+k*pi/2)*r*(1 if k%2 else 1.7))for k in range(4)];Q.append((n,n+1,n+2,n+3))
    F_.append(mesh('lv',V,Q,dead))
    for x,z,r in PITS:
        disc(x,z,r*1.03,swamp,-.12)
        for i in range(9):a,e=R()*6.3,r*math.sqrt(R())*.8;F_.append(ball((x+cos(a)*e,-.1,z+sin(a)*e),U(.1,.24),leaf,(1,.08,1),14))
        for i in range(20):a=R()*6.3;e=r*U(.95,1.12);p=(x+cos(a)*e,0,z+sin(a)*e);F_.append(cone(p,(p[0]+U(-.1,.1),U(.3,.6),p[2]+U(-.1,.1)),.025,leaf))
    for i in range(16):
        x,z,a=U(-6.6,6.6),U(-9.4,9.4),R()*6.3;P=[]
        for k in range(8):P.append((x,.01+.05*sin(k),z));a+=U(-.6,.6);x+=cos(a)*.4;z+=sin(a)*.4
        F_.append(tube(P,U(.04,.09),bark))
    for i in range(22):
        s=1 if R()<.5 else -1;x,z,h=s*U(4.4,6.7),U(-9,9),U(.12,.26);F_.append(tube([(x,0,z),(x,h,z)],h*.18,stem));F_.append(ball((x,h,z),h*.55,cap,(1,.6,1),12))
    def trunk(x,z,r,h,m=bark,n=22):
        P=[(0,r*1.45),(h*.06,r*1.2),(h*.16,r),(h*.5,r*.93),(h*.8,r*.95),(h,r*.9)];o=lathe(P,x,z,m,n,r*.09);W_.append(o)
    for s in(-1,1):
        z=-10.8
        while z<10:
            r=U(.3,.46);trunk(s*(X+.72),z,r,2.1);z+=r*2.1;
            for k in range(2):W_.append(lump((s*(X+U(.45,.9)),U(.25,.8),z+U(-.3,.3)),U(.35,.55),leaf,(1,.9,1),.5,3,3))
            z+=.35
        x=2.4
        while x<8.4:r=U(.36,.52);trunk(s*x,-Z-.85,r,4.4);x+=r*2.1;W_.append(lump((s*x,U(.3,1),-Z-.5),U(.4,.6),leaf,(1,.9,.7),.5,3,3))
        for q in range(9):W_.append(lump((s*U(2.6,8),U(3.2,4.1),-Z-.6),U(.5,.75),leaf,(1.2,.7,.6),.5,3,3))
    for s,q in POSTS:trunk(s*(X+.02),q,.33,2.5)
    for s in(-1,1):
        for k in range(5):W_.append(tube([(s*(1.75+.1*k),0,-Z-.4+.12*k-.25),(s*(1.95-.08*k),1.4,-Z-.35),(s*(1.7+.05*k),2.7,-Z-.4),(s*.7,3.35+.1*k,-Z-.4),(0-s*.3,3.5+.12*k,-Z-.4)],.13,bark))
    door(bark,'#ffbf60',1.5,0)
    for x,z in PIL_:
        trunk(x,z,.58,3.1,n=28);W_.append(lathe([(3.08,.56),(3.15,.54)],x,z,mat('ring','#6b4a2a','#a87e4c',.8,9,.2),28))
        for k in range(6):W_.append(ball((x+.6*cos(k*2.1),.5+.4*k*.8,z+.6*sin(k*2.1)),.16,mat('fun%d'%k,'#8a6a3a','#cfa860',.7),(1,.3,1),10))
    W_.append(lathe([(0,1.05),(.2,.95),(.5,.9),(.54,.86)],0,Z-.6,bark,30,.08));W_.append(lathe([(.545,.82),(.55,.8)],0,Z-.6,mat('ring2','#6b4a2a','#b08a56',.8,9,.2),30))
if RM==6:
    sand=mat('sand','#6a4c28','#b48a50',.95,1.2,.5,50);st=mat('st','#5a4024','#a47c48',.85,1.5,.8);st2=mat('st2','#4a341e','#8c6638',.85,1.3,.8);lap=mat('lap','#0a2a4a','#1c5a8a',.4,4,.3);red=mat('red','#5a1a10','#9a3420',.7,4,.3);TE,TC=230,(1,.58,.26);MOON=(1500,(.7,.72,1));WORLD=((.16,.11,.07,1),.6)
    b=Boxes();z=-Z-1.2
    while z<Z+1:
        d=1.3;x=-X-.4
        while x<X+.4:
            w=U(1.2,1.9)
            if not any(math.hypot(x+w/2-px,z+d/2-pz)<r*.0 for px,pz,r in PITS):b.add(x+w/2,-.12+U(-.02,.02),z+d/2,w-.04,.24,d-.04,.015)
            x+=w
        z+=d
    F_.append(b.go('fl',st,.03));F_.append(mesh('un',[(-9,-.13,-13),(9,-.13,-13),(9,-.13,12),(-9,-.13,12)],[(0,1,2,3)],sand))
    for i in range(22):
        s=1 if i%2 else -1;q=U(-9.5,9.5)
        if abs(q-.4)<2.9:continue
        F_.append(lump((s*U(4.6,6.9),-.06,q),U(.6,1.4),sand,(1,.13,U(.8,1.5)),.12,4))
    for x,z,r in PITS:
        disc(x,z,r,dark,.012,48,0);F_.append(lathe([(.0,r*1.12),(.09,r*1.12),(.09,r*.98),(.0,r*.98)],x,z,st2,40))
        for i in range(30):a,e=R()*6.3,r*math.sqrt(R())*.86;p=(x+cos(a)*e,.0,z+sin(a)*e);F_.append(cone(p,(p[0]+U(-.05,.05),U(.3,.5),p[2]+U(-.05,.05)),.075,gold if R()<.55 else bone))
        for q in range(2):F_+=skull(x+U(-.6,.6),.1,z+U(-.6,.6),.8,R()*6)
    stones(st2,.012);boxes([(s*(X+.02),1.15,q,.62,2.3,.95)for s,q in POSTS],st,.04);boxes([(s*(X+.0),2.42,q,.72,.26,1.08)for s,q in POSTS],red,.03)
    L=[];G2=[]
    for s in(-1,1):# ανάγλυφα
        z=-9.6
        while z<9.6:
            if all(abs(z-q)>.7 for _,q in POSTS):
                k=int(U(0,5));xx=s*(X+.05)
                if k==0:L+=[(xx,1.25,z,.08,.5,.08),(xx,1.35,z,.08,.08,.3),(xx,1.6,z,.08,.2,.2)]
                elif k==1:L+=[(xx,1.2,z,.08,.1,.42),(xx,1.4,z,.08,.1,.42),(xx,1.6,z,.08,.1,.42)]
                elif k==2:L+=[(xx,1.4,z,.08,.42,.14),(xx,1.62,z+.12,.08,.12,.2)]
                elif k==3:G2.append((xx,1.45,z,.08,.34,.34))
                else:L+=[(xx,1.3,z-.1,.08,.4,.09),(xx,1.3,z+.1,.08,.4,.09)]
            z+=.62
        for x in(2.9,3.5,4.1,4.7,5.3,5.9,6.5):
            for y in(1.1,1.9,2.7,3.5):
                if R()<.8:L.append((s*x,y,-Z-.18,U(.1,.34),U(.12,.4),.07))
    boxes(L,lap,.015,j=0);boxes(G2,gold,.03,j=0);boxes([(s*(X+.06),q,-.2,.1,.08,22)for s in(-1,1)for q in(.92,1.86)]+[(s*4.9,4.2,-Z-.2,6,.12,.1)for s in(-1,1)],gold,.01,j=0)
    door(st,'#ffc070',1.8);W_.append(ball((0,3.9,-Z+.02),.3,gold,(1,1,.3)));boxes([(s*.75,3.88,-Z+.02,1.0,.2,.08)for s in(-1,1)],gold,.03)
    for x,z in PIL_:
        boxes([(x,.14,z,1.75,.28,1.75),(x,2.98,z,1.7,.26,1.7)],st2,.04);W_.append(lathe([(.28,.7),(.6,.6),(1.4,.56),(2.1,.53),(2.35,.56)],x,z,st,32,.05));W_.append(lathe([(2.35,.56),(2.6,.64),(2.86,.82)],x,z,lap,24,.06))
        for y in(.75,1.3,1.95):W_.append(lathe([(y-.05,.625),(y+.05,.62)],x,z,gold if y<1.8 else red,32))
    boxes([(0,.14,Z-.7,4.2,.27,2.0)],st2,.04);boxes([(0,.42,Z-.45,2.9,.28,1.05)],gold,.12);boxes([(k*.5,.57,Z-.45,.16,.03,1.0)for k in range(-2,3)],lap,.01)
if RM==7:
    mar=mat('mar','#77736c','#cfcac0',.45,1.1,.35,18,0,0,.5);mar2=mat('mar2','#5c5a58','#a8a49c',.6,1.4,.6);ivy=mat('ivy','#12240e','#3c6228',.8,3,.4,30);coal=mat('coal','#0c0605','#2a1410',.9,4,.9,18);emb=mat('emb','#ff3a00','#ffb030',.6,5,.3,8,0,3.);TE,TC=300,(1,.5,.2);MOON=(2000,(.55,.7,1));WORLD=((.09,.12,.2,1),.6);red=mat('red7','#4a1410','#8a2c20',.7,4,.3)
    b=Boxes();c=Boxes();z=-Z-1.2;i=0
    while z<Z+1:
        x=-X-.6;j_=0
        while x<X+.6:(c if(i+j_)%7==3 else b).add(x+.7,-.12+U(-.018,.012),z+.7,1.36,.24,1.36,.012);x+=1.4;j_+=1
        z+=1.4;i+=1
    F_.append(b.go('fl',mar,.03));F_.append(c.go('fl2',mar2,.03));F_.append(mesh('un',[(-9,-.13,-13),(9,-.13,-13),(9,-.13,12),(-9,-.13,12)],[(0,1,2,3)],dark))
    for k in range(30):# μαίανδρος στο κέντρο
        z=-9+k*.62
        for s in(-1,1):boxes([(s*1.75,.01,z,.09,.03,.5),(s*1.95,.01,z+.2,.4,.03,.09),(s*2.1,.01,z,.09,.03,.3)],red,.005,F_,0)
    for x,z,r in PITS:
        disc(x,z,r,coal,.02,40,0);F_.append(lathe([(0,r*1.16),(.16,r*1.16),(.16,r),(.0,r)],x,z,mar2,40));light(x,.9,z,190,(1,.36,.08),.7)
        for i in range(70):a,e=R()*6.3,r*math.sqrt(R())*.92;F_.append(lump((x+cos(a)*e,.06,z+sin(a)*e),U(.08,.17),emb if R()<.45 else coal,(1,.7,1),.3,2))
    b=Boxes()
    for s in(-1,1):# μισογκρεμισμένος τοίχος
        z=-Z-1.2
        while z<Z+1:
            w=U(1.0,1.7);n=int(2.2+1.9*abs(sin(z*.8+s)))
            for r in range(min(4,n)):b.add(s*(X+.66),r*.52+.26,z+w/2,1.15,.5,w-.04,.03)
            z+=w
    for r in range(8):
        x=-X-1.2+(r%2)*.5
        while x<X+1.2:
            w=U(.9,1.6);q=x+w/2
            if(abs(q)>1.75+w*.32 or r*.55>2.7)and not(r>5 and abs(q)>4+U(0,2)):b.add(q,r*.55+.27,-Z-.75,w-.04,.52,1.1,.025)
            x+=w
    W_.append(b.go('w',mar2,.05))
    def col(x,z,r,h,cap=1,br=0):
        W_.append(lathe([(0,r*1.18),(.12,r*1.18),(.13,r*1.02),(h*.4,r*.98),(h*.8,r*.86),(h-.3,r*.84)],x,z,mar,40,r*.09))
        if cap:W_.append(lathe([(h-.3,r*.86),(h-.2,r*1.2),(h-.16,r*1.25)],x,z,mar,30));boxes([(x,h-.08,z,r*2.6,.16,r*2.6)],mar,.03)
    for s,q in POSTS:col(s*(X-.0),q,.3,2.5)
    for x,z in PIL_:col(x,z,.62,3.1)
    for s in(-1,1):col(s*1.95,-Z-.4,.36,3.1,1)
    boxes([(0,3.3,-Z-.4,4.7,.35,1.0),(0,3.65,-Z-.4,4.9,.28,1.05)],mar,.03);door(mar,'#ffd090',1.8,0)
    for i in range(46):
        s=1 if R()<.5 else -1;z=U(-9.6,9.6);y=U(.7,1.9)
        for k in range(7):W_.append(ball((s*(X+.06),y-.13*k+U(-.05,.05),z+U(-.12,.12)),U(.07,.13),ivy,(.5,1,1),7))
    boxes([(0,.14,Z-.7,4.3,.28,2.1),(0,.42,Z-.45,2.6,.28,1.2)],mar,.04)
    for i in range(14):s=1 if i%2 else -1;boxes([(s*U(5.4,6.7),.1,U(-9,9),U(.2,.5),U(.15,.3),U(.2,.5),R()*3)],mar2,.05,F_)
if RM==8:
    gra=mat('gra','#4a4a48','#8e8c84',.95,30,.9,90);slab=mat('slab','#2e3236','#6a7074',.75,1.6,.7);lac=mat('lac','#5a0c08','#b0201a',.3,2,.15,14,0,0,.6);blk=mat('blk','#08080a','#1c1c22',.35,3,.2);pla=mat('pla','#7c7466','#c4baa4',.9,1.5,.3,30);wd=mat('wd','#20140c','#4a3220',.6,4,.5,40);water=mat('water','#020c10','#0a3034',.04,1.6,.15,7,0,0,.9);lotus=mat('lotus','#c06a86','#f2c0cc',.6);lf=mat('lf','#143018','#3a6a34',.6,3,.3);map_=mat('map','#7a1408','#d4441a',.8,3,.2);paper=mat('paper','#ffb060','#ffe0a8',1,2,0,1,0,3.4);TE,TC=280,(1,.52,.2);MOON=(1700,(.55,.7,1));WORLD=((.08,.10,.17,1),.6)
    n,mz=140,40;V=[];Q=[]
    for i in range(201):
        for j in range(n+1):
            x,z=-7.4+14.8*j/n,-11.2+21.8*i/200;y=.022*sin((x+.25*sin(z*.7))*19)
            for px,pz,r in PITS:
                d=math.hypot(x-px,z-pz)
                if d<r*1.9:t=max(0,min(1,(d-r*1.3)/(r*.6)));y=.022*(sin(d*19)*(1-t))+y*t
                if d<r*1.05:y-=.4
            V.append((x,y-.03,z))
    for i in range(200):
        for j in range(n):a=i*(n+1)+j;Q.append((a,a+1,a+n+2,a+n+1))
    F_.append(mesh('gravel',V,Q,gra,0,True))
    z=-10.3
    while z<9.5:
        for x in(-.85,.0,.85):boxes([(x+U(-.05,.05),.0,z+U(-.05,.05),U(.7,.82),.12,U(.7,.85),U(-.08,.08))],slab,.06,F_)
        z+=.92
    for x,z,r in PITS:
        disc(x,z,r*1.05,water,-.1)
        for i in range(24):a=2*pi*i/24;e=r*1.08;F_.append(lump((x+cos(a)*e,.0,z+sin(a)*e),U(.18,.27),slab,(1,.6,1),.2,2))
        for i in range(8):a,e=R()*6.3,r*math.sqrt(R())*.75;p=(x+cos(a)*e,-.08,z+sin(a)*e);F_.append(ball(p,U(.14,.26),lf,(1,.07,1),14));
        for i in range(3):
            a,e=R()*6.3,r*U(.1,.6);p=(x+cos(a)*e,-.04,z+sin(a)*e)
            for k in range(8):F_.append(ball((p[0]+.09*cos(k*.785),p[1]+.05,p[2]+.09*sin(k*.785)),.075,lotus,(.6,1.2,.6),8))
        for i in range(3):a=R()*6.3;q=(x+cos(a)*r*.45,-.095,z+sin(a)*r*.45);F_.append(ball(q,.13,map_ if i else pla,(1,.15,2.2),10))
    V=[];Q=[]
    for i in range(520):
        s=1 if R()<.5 else -1;x,z,a,r=s*(6.8-5*R()*R()),U(-10,10),R()*6.3,U(.05,.1);y=U(.03,.07);k0=len(V)
        for k in range(10):e=r*(1.5 if k%2 else .55);V.append((x+cos(a+k*.628)*e,y,z+sin(a+k*.628)*e))
        Q.append(tuple(range(k0,k0+10)))
    F_.append(mesh('lv',V,Q,map_))
    boxes([(s*(X+.66),.95,-.2,.9,1.9,22.6)for s in(-1,1)],pla,.02,j=0);boxes([(s*(X+.63),y,-.2,1.06,.16,22.6)for s in(-1,1)for y in(.1,1.0,1.98)],wd,.03,j=0)
    boxes([(s*(X+.2),1.0,z,.12,1.9,.14)for s in(-1,1)for z in[k*1.25-9.6 for k in range(17)]],wd,.02,j=0);boxes([(s*(X-.02),1.2,q,.46,2.4,.46)for s,q in POSTS],lac,.06,j=0);boxes([(s*(X-.02),2.45,q,.7,.2,.8)for s,q in POSTS],blk,.04,j=0)
    boxes([(s*5.1,1.9,-Z-.85,6.4,3.8,.8)for s in(-1,1)],pla,.02,j=0);boxes([(s*x,2,-Z-.42,.22,4,.16)for s in(-1,1)for x in(2.5,3.9,5.3,6.7)]+[(s*4.9,y,-Z-.42,6.2,.18,.18)for s in(-1,1)for y in(.12,1.3,2.9)],wd,.03,j=0);boxes([(s*5.1,4.1,-Z-.6,6.8,.45,1.15)for s in(-1,1)],blk,.12,j=0)
    for s in(-1,1):boxes([(s*x,2.1,-Z-.44,1.15,1.35,.06)for x in(3.2,4.6,6.0)],mat('shoji%d'%s,'#ffb868','#ffdca0',1,2,0,1,0,1.3),.01,j=0);boxes([(s*x+d,2.1,-Z-.4,.05,1.35,.05)for x in(3.2,4.6,6.0)for d in(-.3,0,.3)],wd,.005,j=0)
    for s in(-1,1):W_.append(lathe([(0,.33),(.25,.33),(.26,.25),(3.0,.21)],s*1.86,-Z-.35,lac,24));W_.append(lathe([(0,.36),(.3,.34)],s*1.86,-Z-.35,blk,24))
    boxes([(0,2.75,-Z-.35,4.4,.26,.36),(0,3.55,-Z-.35,4.6,.36,.5)],lac,.04,j=0);boxes([(0,3.85,-Z-.35,4.7,.22,.62)],blk,.05,j=0);boxes([(0,3.12,-Z-.3,.5,.55,.2)],gold,.03);door(lac,'#ffc880',1.7,0)
    for x,z in PIL_:W_.append(lathe([(0,.84),(.3,.8),(.42,.66)],x,z,slab,24));W_.append(lathe([(.42,.58),(2.7,.56)],x,z,lac,32));W_.append(lathe([(2.6,.62),(2.8,.66),(2.86,.8)],x,z,blk,24));W_.append(lathe([(.6,.6),(.8,.6)],x,z,gold,32));boxes([(x,2.98,z,1.65,.25,1.65)],blk,.05,j=0)
    boxes([(0,.14,Z-.7,4.3,.27,2.1)],blk,.05,j=0);boxes([(0,.42,Z-.45,3.0,.26,1.4)],lac,.05,j=0)
if RM==9:
    dirt=mat('dirt','#2a2014','#5e4a30',.95,1.3,.9,18);cob=mat('cob','#3a3a3e','#7c7a7a',.8,1.8,.7);grass=mat('grass','#1a260e','#3e5522',.95,4,.9,50);wd=mat('wd','#2a1a10','#5a3a22',.75,4,.6,40);hay=mat('hay','#7a5a20','#c9a24a',.95,9,.9,70);sto=mat('sto','#3f3c3a','#847c74',.85,1.6,.9);plas=mat('plas','#6a6256','#b0a48e',.9,1.5,.4,30);tile=mat('tile','#4a1a10','#9a4428',.8,3,.5);leaf=mat('leaf','#1a2a10','#48682a',.8,2,.4,30);TE,TC=300,(1,.5,.18);MOON=(1900,(.55,.7,1));WORLD=((.09,.11,.18,1),.6)
    ground(dirt,.05,100)
    b=Boxes()
    for i in range(560):
        a=R()
        if a<.62:x,z=U(-1.7,1.7)+.5*sin(i),U(-10.4,9.8)
        else:q,e=R()*6.3,3.3*math.sqrt(R());x,z=cos(q)*e,1+sin(q)*e
        if abs(x)>1.9 and math.hypot(x,z-1)>3.4:continue
        b.add(x,-.02,z,U(.28,.46),.12,U(.28,.46),.03,R()*3)
    F_.append(b.go('cob',cob,.05))
    for i in range(60):s=1 if R()<.5 else -1;F_.append(lump((s*U(3.4,6.9),-.05,U(-9.8,9.8)),U(.3,.9),grass,(1,.12,U(.7,1.2)),.2,3))
    for i in range(500):s=1 if R()<.5 else -1;x,z=s*U(3.6,6.9),U(-9.8,9.8);F_.append(cone((x,0,z),(x+U(-.08,.08),U(.1,.24),z+U(-.08,.08)),.018,grass))if i<260 else None
    b=Boxes()
    for s in(-1,1):# ξερολιθιά
        for r in range(4):
            z=-11.4
            while z<10.4:w=U(.35,.8);b.add(s*(X+.62+U(-.06,.06)),r*.36+.18,z+w/2,1.0,.35,w-.02,.05);z+=w
    W_.append(b.go('dw',sto,.06))
    for s in(-1,1):
        for i in range(16):W_.append(lump((s*(X+.75),1.62,U(-10,10)),U(.35,.55),leaf,(.9,.8,1),.5,3,3))
    boxes([(s*(X-.02),1.2,q,.3,2.4,.3)for s,q in POSTS]+[(s*(X-.02),2.42,q,.62,.16,.62)for s,q in POSTS],wd,.03)
    b=Boxes()
    for s in(-1,1):
        x=1.8
        while x<8.4:h=U(3.2,3.7);b.add(s*x,h/2,-Z-.7,.34,h,.36,.02);x+=.36
    W_.append(b.go('pal',wd,.05));boxes([(s*5,y,-Z-.45,6.6,.2,.16)for s in(-1,1)for y in(1,2.6)],wd,.03);boxes([(s*1.85,1.7,-Z-.4,.55,3.4,.7)for s in(-1,1)]+[(0,3.4,-Z-.4,4.6,.4,.7),(0,3.95,-Z-.4,3.2,.7,.14)],wd,.05);door(wd,'#8fb0ff',1.0,0)
    for s in(-1,1):W_.append(lump((s*1.2,.3,Z-.6),.55,hay,(1.2,.7,.9),.15,4))
    boxes([(0,.2,Z-.6,2.4,.12,1.2)],wd,.02)
if RM==10:
    fl=mat('fl','#26262c','#5c5c62',.7,1.5,.8);wl=mat('wl','#34343a','#747278',.8,1.6,.9);dk_=mat('dk_','#1c1c22','#44444c',.85,2,.6);wd=mat('wd','#2a1a10','#5a3a22',.75,4,.6,40);red=mat('red','#4a0a0e','#8a1a1e',.9,6,.5,60);gol=mat('gol','#7a5518','#c9973a',.35,8,.3,30,1);grass=mat('grass','#1a260e','#3e5522',.95,4,.9,50)
    ground(dk_,.02,40);b=Boxes();z=-11.2;i=0
    while z<10.6:
        d=U(.85,1.15);x=-7.2-(i%2)*.4
        while x<7.4:w=U(.8,1.35);b.add(x+w/2,-.06+U(-.012,.018),z+d/2,w-.05,.16,d-.05,.02);x+=w
        z+=d;i+=1
    F_.append(b.go('fl',fl,.035))
    for i in range(34):s=1 if R()<.5 else -1;F_.append(lump((s*U(3.4,6.8),-.04,U(-9.8,9.8)),U(.12,.35),grass,(1,.14,U(.7,1.2)),.2,3))
    b=Boxes()
    for s in(-1,1):
        for r in range(6):
            z=-11.4-(r%2)*.4
            while z<10.4:w=U(.8,1.3);b.add(s*(X+.6),r*.46+.23,z+w/2,1.0+U(-.05,.05),.45,w-.03,.03);z+=w
        z=-10.6
        while z<10:b.add(s*(X+.45),3.05,z,.75,.6,.75,.03);z+=1.45
    for r in range(8):
        x=-8.6-(r%2)*.5
        while x<8.6:
            w=U(.9,1.4);c=x+w/2
            if abs(c)-w/2>1.75 or r*.46>3.0:b.add(c,r*.46+.23,-Z-.8,w-.03,.45,.95,.02)
            x+=w
    for i in range(12):b.add(-8+i*1.45,3.95,-Z-.75,.8,.62,.85,.03)
    W_.append(b.go('wl',wl,.05))
    boxes([(s*1.85,1.55,-Z-.3,.5,3.1,.6)for s in(-1,1)]+[(0,3.25,-Z-.3,4.3,.45,.62)],dk_,.05);door(wd,'#8fb0ff',1.0,0)
    for s in(-1,1):
        boxes([(s*4.1,2.0,-Z-.28,1.1,2.4,.05)],red,.01);boxes([(s*4.1,3.25,-Z-.25,1.4,.1,.12)],gol,.02);boxes([(s*4.1,2.1,-Z-.24,.5,.1,.04),(s*4.1,2.1,-Z-.24,.1,.7,.04)],gol,.01)
    boxes([(s*(X-.02),1.2,q,.3,2.4,.3)for s,q in POSTS]+[(s*(X-.02),2.42,q,.62,.16,.62)for s,q in POSTS],dk_,.03)
    boxes([(0,.18,Z-.6,2.6,.3,1.2)],dk_,.05)
if RM==11:
    mar=mat('mar','#5e5a56','#b8b2a6',.4,1.1,.35,18,0,0,.5);mar2=mat('mar2','#2c2a30','#5a565e',.6,1.4,.6);gol=mat('gol','#7a5518','#d8a83a',.3,8,.3,30,1);voi=mat('voi','#030308','#0a0a14',.95);red=mat('red','#2a0406','#5a0a0e',.3,3,.5,20)
    F_.append(mesh('un',[(-9,-.6,-13),(9,-.6,-13),(9,-.6,12),(-9,-.6,12)],[(0,1,2,3)],voi))
    b=Boxes();c=Boxes();z=-Z-1.2;i=0
    while z<Z+1:
        x=-X-1.4;j_=0
        while x<X+1.4:
            cx,cz=x+.55,z+.55;e=max(abs(cx)-X-.1+.5*sin(cz*1.9),abs(cz)-Z-.0+.4*sin(cx*2.3))
            if e<0:
                r=math.hypot(cx,cz);(c if 3.1<r<4.2 or(i+j_)%9==4 else b).add(cx,-.12+U(-.02,.014),cz,1.07,.26,1.07,.014)
            elif e<.7 and R()<.6:b.add(cx+U(-.2,.2),-.3-U(0,.2),cz,U(.5,.9),.25,U(.5,.9),.05,R())
            x+=1.1;j_+=1
        z+=1.1;i+=1
    F_.append(b.go('fl',mar,.04));F_.append(c.go('fl2',mar2,.04))
    for r_ in(2.95,4.35):boxes([(r_*cos(a),.015,r_*sin(a),.09,.03,.09)for a in[i/220*6.283 for i in range(220)]],gol,.004,F_,0)
    for k in range(9):a=k/9*6.283;boxes([(3.65*cos(a),.02,3.65*sin(a),.5,.03,.5)],gol,.01,F_,0)
    for k in range(40):# ρωγμές
        a=R()*6.28;r=U(1,8);x,z=cos(a)*min(r,6),sin(a)*r;boxes([(x,.012,z,U(.02,.05),.012,U(.4,1.4))],voi,.002,F_,0)
torch()
def area(loc,to,size,e,col):
    l=bpy.data.lights.new('a','AREA');l.size=size;l.energy=e;l.color=col;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);A=Vector((loc[0],-loc[2],loc[1]));B=Vector((to[0],-to[2],to[1]));o.location=A;o.rotation_euler=(B-A).to_track_quat('-Z','Y').to_euler()
area((-6,15,-8),(0,0,0),5,*MOON);area((0,2.2,-Z-1.1),(0,0,-3),2.6,*DL);area((0,14,6),(0,0,0),9,340,(.7,.66,.92))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value,w.node_tree.nodes['Background'].inputs[1].default_value=WORLD
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
tail=src[src.index("if MODE=='floor':"):].replace("else: # από","else:\n    for o in floorO:o.visible_camera=False\n    # από");exec(tail)
