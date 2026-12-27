# Οι ήρωες στη νέα εμφάνιση. python3 heroes.py -> heroes.json
import sys,json,random,math,bpy,numpy as np
import chars,mon,real
from chars import *
from real import sdf,S1,At,curve,card,eyes as _e,spike as rspike
C0='#c98d66'
def hum(c=C0,y=1.5,beard=None,brow='#2a1a12',fem=0,sc=.86,old=0,kind='skinf'):
    n=len(P)
    E=[((0,.07,-.03),(.158,.17,.172)),((0,-.03,.045),(.122-.01*fem,.155,.115)),('c',(0,.04,.145),(0,-.045,.198),.02,.026-.006*fem),((0,-.15,.1),(.06-.012*fem,.04,.045)),('c',(0,-.12,-.02),(0,-.3,-.04),.085-.012*fem,.085),((0,-.095,.13),(.052,.03,.045)),((.155,-.0,-.02),(.018,.045,.03)),((-.155,-.0,-.02),(.018,.045,.03)),((0,.1,.1),(.11,.05,.07))]
    for s in S1:E+=[((s*.075,-.03,.1),(.045,.035,.045)),('-',(s*.058,.022,.17),(.034,.022,.03)),('c',(s*.11,-.09,.02),(s*.035,-.15,.09),.036,.03)]
    with At((0,y,0),(0,0,0),1.0*sc/.86):
        sdf('hd',kind,c,E,.0215,.024,dec=.42)
        for s in S1:
            ell('hd','wet','#d8cfc0',(s*.057,.022,.142),(.027,.02,.02),seg=8);ell('hd','wet','#1a100a',(s*.056,.022,.16),(.011,.012,.006),seg=6)
            if brow:tube('hd','matte',brow,[(s*.022,.05,.166,.006),(s*.06,.064,.158,.011),(s*.1,.052,.13,.005)],5)
        tube('hd','matte','#6a2c26',[(-.036,-.092,.155,.004),(0,-.097,.176,.008),(.036,-.092,.155,.004)],5)
        if beard:
            random.seed(4)
            for i in range(44):a=pi*random.random();u=random.random();rspike('hd','fur',beard,(cos(a)*.115*(1-.2*u),-.1-.05*u+.05*(1-sin(a)),.02+.12*sin(a)*(1-.3*u)),(cos(a)*.4,-1,.25*sin(a)),(.13+.12*old)*random.uniform(.7,1.2),.036,(0,0,-.02),5)
chars.face=lambda c=C0,beard=None,y=1.5:hum(c,y)
def hand(q,s,c=C0):ell(q,'skinf',c,(s*.4,.73,.12),(.06,.07,.075),seg=10)
def robe(c,trim,top=.1,fold=.12,w=.42):lathe('b','matte',c,[(.04,w),(.2,w*.87),(.5,.28),(.8,.215),(1.05,.225),(1.24,.19),(1.34,top)],n=36,flat=.85,fold=fold);lathe('b','matte',trim,[(.05,w+.01),(.1,w-.01)],n=36,flat=.85,fold=fold)
def sleeves(c,glove=None):
    for s,q in((1,'a'),(-1,'o')):x=s*.34;tube(q,'matte',c,[(x*.95,1.22,0,.11),(x+s*.05,1.0,.01,.115),(x+s*.06,.84,.07,.14)],14);ell(q,'matte','#140c10',(x+s*.06,.83,.08),(.12,.03,.12),seg=10);ell(q,'skinf'if not glove else'matte',glove or C0,(x+s*.06,.75,.12),(.06,.075,.07),seg=10)
def war2():
    chars.war();O=chars.OUT.pop('war');return O
def heal():
    legs('#d8cfbd','#6b4a33');robe('#8d8472','#8f1d1d');sleeves('#8d8472');lathe('b','matte','#8f1d1d',[(.82,.225),(.89,.225)],flat=.88);box('b','matte','#8f1d1d',(0,.62,.255),(.075,.34,.02),(-.15,0,0));box('b','matte','#8f1d1d',(0,.68,.25),(.22,.075,.02),(-.15,0,0))
    hum('#d9a785',1.5,brow='#4a2c1a',fem=1);blob('hd','matte','#958c79',[((0,1.56,-.05),(.2,.215,.2)),((0,1.33,-.1),(.21,.13,.15)),((.155,1.46,-.02),(.05,.17,.12)),((-.155,1.46,-.02),(.05,.17,.12)),((0,1.69,.03),(.13,.06,.14))],.03,.4,3)
    x,z=.4,.12;tube('a','matte','#5b3a20',[(x,.02,z,.022),(x,.7,z,.026),(x,1.5,z,.024)],8)
    for r in range(12):a=r/12*2*pi;b=a+2*pi/12;tube('a','metal',GD,[(x+.1*cos(a),1.6+.1*sin(a),z,.014),(x+.1*cos(b),1.6+.1*sin(b),z,.014)],5)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.055,location=(x,1.6,z));fromO(bpy.context.object,'a','glow','#7dffa0',False);box('b','matte','#5a3a22',(-.24,.72,.12),(.12,.16,.12),(0,-.4,.1))
def scr():
    legs('#4a3524','#2f2018');robe('#5f4329','#2f2018',w=.38);sleeves('#5f4329');lathe('b','matte','#c9b88f',[(.8,.222),(.84,.222)],flat=.88);hum('#d6a584',1.5,'#8f8a80',old=0)
    lathe('hd','matte','#3a1d1d',[(1.6,.17),(1.63,.215),(1.7,.21),(1.74,.1)],n=20);tube('hd','matte','#e6e0d0',[(.17,1.66,.0,.008),(.22,1.85,-.05,.03),(.2,2.05,-.12,.004)],6)
    for s in S1:
        for r in range(10):a=r/10*2*pi;b=a+2*pi/10;tube('hd','metal','#b98a35',[(s*.06+.045*cos(a),1.52+.04*sin(a),.178,.006),(s*.06+.045*cos(b),1.52+.04*sin(b),.178,.006)],4)
    box('o','matte','#5a1f1a',(-.36,.8,.24),(.32,.04,.26),(.5,0,.05));box('o','matte','#e9dfc4',(-.36,.83,.235),(.29,.03,.23),(.5,0,.05))
    for i in range(4):box('o','matte','#4a3a2a',(-.36,.8+.03*i+.02,.29-.05*i),(.2,.004,.012),(.5,0,.05),.001)
    tube('a','matte','#ece6d6',[(.4,.74,.16,.006),(.42,.95,.1,.022),(.4,1.08,.05,.003)],6);ell('b','matte','#14101c',(.2,.76,.17),(.05,.06,.05),seg=8)
def doc():
    legs('#1c181b','#120f10');lathe('b','matte','#1d191d',[(.04,.46),(.2,.4),(.5,.31),(.8,.235),(1.05,.245),(1.24,.21),(1.36,.12)],n=36,flat=.85,fold=.12);lathe('b','matte','#2a2326',[(1.0,.36),(1.12,.33),(1.26,.25),(1.38,.13)],n=30,flat=.85,fold=.06);sleeves('#1d191d','#3a2c22');lathe('b','matte','#4a2f1d',[(.8,.245),(.88,.245)],flat=.88);box('b','matte','#8f1d1d',(0,.95,.285),(.06,.3,.02));box('b','matte','#8f1d1d',(0,1.0,.285),(.2,.065,.02))
    with At((0,1.5,0)):
        sdf('hd','matte','#8a7350',[((0,.05,-.02),(.17,.19,.18)),((0,-.04,.05),(.13,.15,.13)),('c',(0,-.0,.12),(0,-.06,.36),.095,.055),('c',(0,-.06,.36),(0,-.17,.52),.055,.012),('-',(.07,.04,.17),(.045,.045,.03)),('-',(-.07,.04,.17),(.045,.045,.03))],.02,.03)
        for s in S1:
            ell('hd','glow','#8dffa0',(s*.07,.04,.142),(.032,.032,.012),seg=10)
            for r in range(10):a=r/10*2*pi;b=a+2*pi/10;tube('hd','metal','#b98a35',[(s*.07+.045*cos(a),.04+.045*sin(a),.165,.01),(s*.07+.045*cos(b),.04+.045*sin(b),.165,.01)],5)
        lathe('hd','matte','#171316',[(.16,.38),(.185,.385),(.2,.2),(.42,.17),(.46,.15)],n=28);lathe('hd','matte','#5a1f1a',[(.205,.203),(.26,.196)],n=28)
    x,z=.4,.14;tube('a','metal','#4a4a50',[(x,.72,z,.012),(x,.6,z,.012)],5);lathe('a','metal','#4a4a50',[(.3,.07),(.33,.09),(.36,.02)],at=(x,.02,z),n=10);lathe('a','metal','#4a4a50',[(.54,.03),(.56,.09),(.6,.02)],at=(x,.02,z),n=10);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.075,location=(x,.47,z));fromO(bpy.context.object,'a','glow','#7dffa0',False)
    for i in range(4):a=i*pi/2+.4;tube('a','metal','#4a4a50',[(x+.08*cos(a),.34,z+.08*sin(a),.007),(x+.08*cos(a),.6,z+.08*sin(a),.007)],4)
    tube('o','metal','#a9b0b8',[(-.4,.72,.14,.012),(-.41,.72,.42,.012)],5);box('o','metal','#c9d0d8',(-.41,.71,.5),(.012,.07,.2))
def plate(c,trim,cape=None,big=0):
    legs(DK,c,True);sdf('b','metal',c,[((0,1.1,.02),(.26,.2,.18)),((0,.93,0),(.21,.17,.155)),((.12,1.13,.13),(.13,.11,.07)),((-.12,1.13,.13),(.13,.11,.07))],.035,.04);arms(DK,c,True,c)
    for s,q in((1,'a'),(-1,'o')):
        for i in range(3):ell(q,'metal',c if i%2==0 else trim,(s*(.35+.035*i),1.27-.075*i,0),(.16-.012*i,.088,.165-.01*i),(0,0,-s*.45))
        rspike(q,'metal',trim,(s*.42,1.33,0),(s*.7,1,0),.2,.035)
    lathe('b','matte',cape or'#28528f',[(.5,.31),(.66,.28),(.8,.235),(.92,.22)],n=28,flat=.8,fold=.09);lathe('b','metal',trim,[(.84,.235),(.9,.235)],n=20,flat=.85)
    if cape:
        V=[];F=[];n,m=9,8
        for i in range(m+1):
            t=i/m
            for j in range(n+1):u=j/n*2-1;V.append((u*(.24+.2*t),1.34-1.24*t,-.16-.16*t-.05*cos(u*9)*t))
        for i in range(m):
            for j in range(n):a=i*(n+1)+j;F+=[(a,a+1,a+n+2,a+n+1)]
        k=len(V);V+=[(x,y,z-.02)for x,y,z in V];F+=[tuple(k+x for x in f)[::-1]for f in F];me=bpy.data.meshes.new('cape');me.from_pydata(V,[],F);put('b','matte',cape,me)
def boss():
    plate('#c79a3e','#f0d27a','#7d1420')
    lathe('hd','metal','#c79a3e',[(1.3,.17),(1.42,.195),(1.58,.2),(1.68,.165),(1.74,.09),(1.76,.02)],n=24);box('hd','matte','#050506',(0,1.53,.185),(.26,.04,.05),bv=.005);box('hd','metal','#f0d27a',(0,1.5,.2),(.035,.36,.03),bv=.006)
    for s in S1:ell('hd','glow','#fff0b0',(s*.065,1.53,.205),(.022,.01,.01),seg=8);chars.tube('hd','metal','#f0d27a',[(*p[:3],p[3])for p in curve([(s*.17,1.6,0,.045),(s*.36,1.68,-.02,.04),(s*.44,1.86,.0,.025),(s*.38,2.02,.04,.004)],10)],8)
    for i in range(9):a=i/9*2*pi;rspike('hd','metal','#f0d27a',(.19*cos(a),1.63,.19*sin(a)),(cos(a)*.3,1,sin(a)*.3),.18,.03)
    x,y,z=.4,.72,.12;box('w','metal','#dfe6ee',(x,y+.75,z),(.13,1.2,.028),bv=.012);rspike('w','metal','#dfe6ee',(x,y+1.34,z),(0,1,0),.2,.06);box('w','metal','#f0d27a',(x,y+.15,z),(.42,.07,.08));tube('w','matte',LE,[(x,y-.14,z,.032),(x,y+.14,z,.032)]);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.055,location=(x,y+.15,z+.04));fromO(bpy.context.object,'w','glow','#ff5030',False)
def kni():
    plate('#6f7885','#a83a45','#5d1622')
    for q in P: # πόδια γύρω από τη σέλα
        if q['p']in'lr':
            s=-1 if q['p']=='l'else 1
            for v in q['V']:v.x+=s*.17*min(1,max(0,(.76-v.y)/.3));v.z+=.1*min(1,max(0,(.76-v.y)/.5))
    lathe('hd','metal','#6f7885',[(1.3,.17),(1.42,.195),(1.58,.2),(1.68,.165),(1.74,.09),(1.76,.02)],n=24);sdf('hd','metal','#5f6874',[('c',(0,1.52,.12),(0,1.5,.27),.14,.02)],.02,.03);box('hd','matte','#050506',(0,1.575,.17),(.25,.022,.06),bv=.004)
    for i in range(16):t=i/15;rspike('hd','fur','#a8182a',(0,1.72-.02*t,.05-.14*t),(0,.6-.9*t,-1),.42,.07,(0,-.12,-.06),5)
    x=.4;tube('a','matte','#8f7a55',[(x,.78,-.7,.028),(x,.78,.5,.034),(x,.78,1.9,.018)],8);lathe('a','metal','#a83a45',[(0,.03),(.12,.11),(.16,.12)],at=(x,.78,.34),n=12,rot=(-pi/2,0,0));rspike('a','metal','#dfe6ee',(x,.78,1.86),(0,0,1),.32,.045)
    n0=len(P);h=1.22;pv=real.quad('#b8a88f',h,.62,.3,'fur',leg=.1,hoof=True,cl='#2a1d15',ch=1.02);HP={'l':'q0','r':'q1','fl':'q2','fr':'q3','b':'q'}
    for q in P[n0:]:q['p']=HP[q['p']]
    with At((0,h+.62,1.0),(.5,0,0),1.0):
        sdf('q','fur','#b8a88f',[('c',(0,.02,-.02),(0,-.03,.42),.13,.075),((0,-.03,.45),(.085,.08,.08)),((.07,.03,.08),(.06,.09,.1)),((-.07,.03,.08),(.06,.09,.1)),('c',(0,-.1,-.12),(0,-.5,-.3),.17,.25)],.028,.04)
        for s in S1:real.ear('q','fur','#b8a88f',s*.07,.1,-.06,s,.17,.07);ell('q','wet','#0a0604',(s*.112,.045,.14),(.018,.026,.03),seg=8);ell('q','matte','#1a0f0c',(s*.045,-.02,.525),(.016,.02,.012),seg=6)
        box('q','metal','#6f7885',(0,.1,.2),(.12,.03,.34),(.12,0,0))
    for i in range(34):t=i/33;rspike('q','fur','#3a271b',(0,h+.72-.5*t,.92-.55*t),(.7*(-1)**i,.25,-.5),.36,.075,(0,-.28,0),5)
    for i in range(16):rspike('q','fur','#3a271b',(.02*(i%5-2),h+.22,-.78),(.06*(i%5-2),.1,-1),.75,.09,(0,-.5,0),5)
    lathe('q','matte','#5d1622',[(-.36,.36),(-.1,.355),(.2,.31),(.34,.12)],at=(0,h+.02,-.05),n=28,flat=1.55,fold=.08,cap=False);sdf('q','matte','#4a2f1d',[((0,h+.36,-.05),(.16,.06,.24)),((0,h+.42,-.26),(.14,.07,.05))],.03,.04)
    p=dict(PV);p.update({'q':(0,0,0),**{HP[k]:pv[k]for k in('l','r','fl','fr')}});return p
def gear():
    # ασπίδα με καρφιά
    lathe('gfire','wood','#5a3a22',[(0,.5),(.05,.49),(.09,.3),(.11,.02)],at=(-.08,.74,.42),n=28,rot=(pi/2,0,0));lathe('gfire','metal','#8a929e',[(-.02,.53),(.06,.53),(.07,.47)],at=(-.08,.74,.42),n=28,rot=(pi/2,0,0),cap=False)
    ell('gfire','metal','#aab2be',(-.08,.74,.54),(.15,.15,.07));rspike('gfire','metal','#c9d0d8',(-.08,.74,.56),(0,0,1),.26,.05)
    for i in range(8):a=i/8*2*pi;rspike('gfire','metal','#c9d0d8',(-.08+.34*cos(a),.74+.34*sin(a),.47),(cos(a)*.3,sin(a)*.3,1),.2,.035)
    c='#5b626c';sdf('gclaw','metal',c,[((0,1.06,.02),(.3,.23,.22)),((0,.86,0),(.26,.17,.2)),((.36,1.24,0),(.17,.12,.17)),((-.36,1.24,0),(.17,.12,.17)),('-',(0,1.36,0),(.17,.14,.16))],.035,.03)
    for s in S1:
        for a in(-.5,.1,.7):rspike('gclaw','metal','#aab2be',(s*.42,1.3,.12*a),(s*.7,1,a),.24,.04)
    for i in range(7):a=i/7*2*pi;rspike('gclaw','metal','#aab2be',(.27*cos(a),.98,.02+.2*sin(a)),(cos(a),.1,sin(a)),.17,.03)
    for s in S1:
        q=[(s*.16+.1*cos(t*2*pi*3.5),-.31+.33*t,.02+.1*sin(t*2*pi*3.5),.021)for t in[i/34 for i in range(35)]];tube('gstomp','metal','#d8b23a',q,6);box('gstomp','metal','#6b5320',(s*.16,-.31,.04),(.24,.03,.34));box('gstomp','metal','#6b5320',(s*.16,.02,.04),(.2,.03,.3))
    tube('gcharge','wood','#7a5230',[(.28,.72,-.7,.028),(.28,.86,.7,.032),(.28,1.0,2.0,.022)],8);rspike('gcharge','metal','#dfe6ee',(.28,.995,1.96),(0,.1,1),.42,.065);box('gcharge','metal','#a83a45',(.28,.98,1.92),(.2,.04,.05))
    return{k:(0,0,0)for k in('gfire','gclaw','gstomp','gcharge')}
D={}
SKN={rgb(h).tobytes()for h in(C0,)}
def fin(n,pv):
    for q in P:
        if q['k']=='glow':continue
        m=q['c'].mean();q['c']=(q['c']*.86+m*.14)*(.72 if q['k']!='skinf'else .8)
        if'C'in q:q['C']=[c*.75 for c in q['C']]
        if q['k']=='matte'and len(q['V'])>40:q['k']='cloth'
    real.finish(n,pv,D,0)
for n in('war','arc','mag','heal','scr','doc','boss','kni','gear'):
    bpy.ops.wm.read_factory_settings(use_empty=True);random.seed(3);P.clear();mon.BASE[0]=0
    f=globals().get(n)or getattr(chars,n);keep=chars.finish
    if n in('war','arc','mag'):
        G=f.__globals__;kf=G['finish'];G['finish']=lambda *a:None;f();G['finish']=kf;pv=PV
    else:pv=f()or PV
    fin(n,pv)
json.dump(D,open('heroes.json','w'),separators=(',',':'))
