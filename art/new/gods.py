# εννιά θεοί, γίγαντες από τη μέση και πάνω, με κομμάτια που κόβονται. python3 gods.py [ονόματα] -> glite/<θεός>.json
import sys,os,json,random,math,bpy,numpy as np
from math import *
from mathutils import Vector,Matrix
import chars,mon,real
from chars import P,rgb,fromO,tube,lathe,ell,box,put
from real import sdf,man,fem,girlh,ogre,beard,spike,hair,teeth,S1,finish,snakeh,horn
from mon import At,curve,O3
ct=real.ct2 if 0 else mon.ct
def bolt(q,x,z,y0=.2,n=5,c='#fff2a0',c2='#ffc83a'):
    for off,w,col in((0,.075,c),(.01,.12,c2)):
        A=[(x,y0,z,w*.3)]
        for i in range(n):A.append((x+(.16 if i%2 else -.16),y0+.42*(i+1),z+.12*(i+1)*.6,w*(1-abs(i-n/2)/n)))
        A.append((x,y0+.42*(n+1.2),z+.08*n+.08,.004));tube(q,'glow',c if off==0 else c2,A if off==0 else [(a,b,c_-.05,r)for a,b,c_,r in A],5)
def toga(c,trim,ch=.62):
    lathe('b','cloth',c,[(.35,.86),(.7,.72),(1.0,.62),(1.22,.58)],n=40,flat=.86,fold=.09);lathe('b','cloth',trim,[(1.12,.605),(1.22,.595)],n=40,flat=.86,fold=.05)
    ct('b','cloth',c,[(.56,1.25,.3,.13),(.2,1.55,.47,.15),(-.3,1.95,.4,.15),(-.62,2.16,.05,.16),(-.5,1.9,-.34,.15),(.1,1.5,-.42,.15),(.5,1.25,-.25,.12)],26,9);ct('b','cloth',trim,[(.6,1.16,.32,.035),(.22,1.44,.56,.035),(-.32,1.86,.52,.035),(-.66,2.08,.12,.035)],22,6)
def hairb(c,n=110,l=.34,y=.12):
    random.seed(3)
    for i in range(n):a=2.4*i;u=i/n;spike('h','fur',c if i%3 else '#d8d4cc'if c[1]in'def'else c,(.2*cos(a),y+.14-.34*u,-.07+.18*sin(a)*(1 if sin(a)<0 else .35)),(cos(a)*1.1,.5-1.1*u,-.7),l*random.uniform(.7,1.2),.07,(0,-.16,0),6)
def zeus():
    c='#b98a66';pv=man(c,'skin',.78,.62,.52,.04,arm=.25,leg=.2,cl='#d8c8a8',fl=.27);toga('#e2dccb','#c99a3a')
    with At((0,2.44,.18),O3,1.28):
        ogre(c,eye='#bfe8ff',brow='#f0ece4',old=True);beard('#efeae0',130,.46);hairb('#efeae0',150,.36)
        for s in S1:
            for i in range(9):t=i/8;a=.3+t*1.9;spike('h','metal','#d8a83a',(s*.215*sin(a),.19,.215*cos(a)-.03),(s*cos(a)*.6+s*.5,.9,-sin(a)*.7),.15,.035,n=5)
    bolt('r',1.0,.62,.1);return pv
def pose():
    c='#5f8f8a';pv=man(c,'skin',.78,.62,.54,.05,arm=.25,leg=.2,cl='#d8e0c8',fl=.28)
    lathe('b','cloth','#1f4a52',[(.35,.84),(.7,.72),(1.0,.62),(1.2,.57)],n=40,flat=.86,fold=.1)
    random.seed(6)
    for i in range(60):a=random.random()*6.28;y=random.uniform(.9,1.25);spike('b','fur',random.choice(('#2f5a34','#3f7040','#1f4028')),(.62*cos(a),y,.53*sin(a)+.04),(cos(a)*.4,-1,sin(a)*.4),random.uniform(.2,.5),.05,(0,-.05,0),5)
    with At((0,2.44,.18),O3,1.28):
        ogre(c,eye='#7affea',brow='#2f5a44',old=True);beard('#3a6a50',140,.52);hairb('#3a6a50',150,.42)
        for i in range(9):a=-1.4+2.8*i/8;h=.34-.1*abs(i-4)/4;B=[(.2*sin(a),.18,.2*cos(a)-.03,.03),(.26*sin(a),.18+h*.6,.22*cos(a)-.03,.022),(.3*sin(a),.18+h,.2*cos(a)-.03,.006)];ct('h','metal','#d8785a',B,8,6);ct('h','metal','#d8785a',[(.26*sin(a),.18+h*.6,.22*cos(a)-.03,.016),(.34*sin(a),.18+h*.8,.2*cos(a)-.03,.004)],5,5)
    x,z=1.0,.62;tube('r','metal','#b8963a',[(x,-.4,z-.35,.045),(x,2.5,z+.55,.045)],10);tube('r','metal','#d8b64a',[(x-.3,2.55,z+.56,.04),(x,2.42,z+.53,.06),(x+.3,2.55,z+.56,.04)],8)
    for k in(-1,0,1):spike('r','metal','#e8d48a',(x+.3*k,2.5,z+.56),(0,1,.3),.62 if k==0 else .5,.055,n=6)
    return pv
def hade():
    c='#8a8f96';pv=man(c,'skin',.78,.58,.48,.03,arm=.22,leg=.2,cl='#141218',fl=.33)
    lathe('b','cloth','#15121a',[(.35,.9),(.7,.76),(1.0,.64),(1.25,.58)],n=40,flat=.86,fold=.12);lathe('b','cloth','#15121a',[(1.72,.66),(1.95,.76),(2.12,.62),(2.28,.3)],n=36,flat=.7,fold=.08,cap=False)
    for i in range(24):a=i/24*6.28;spike('b','cloth','#201a28',(.74*cos(a),1.8,.5*sin(a)),(cos(a)*.7,-.8,sin(a)*.7),.4,.09,n=5)
    with At((0,2.44,.18),O3,1.28):
        ogre(c,eye='#4aa8ff',brow='#0c0a10',old=True);beard('#0f0d14',130,.5);hairb('#0f0d14',150,.5)
        for i in range(11):a=i/11*6.28;spike('h','metal','#3a3c46',(.215*cos(a),.2,.205*sin(a)-.03),(cos(a)*.35,1,sin(a)*.35),.4 if i%2 else .26,.04,n=5)
        for i in range(7):a=i/7*6.28;spike('h','glow','#4a9aff',(.17*cos(a),.24,.16*sin(a)-.03),(cos(a)*.2,1,sin(a)*.2),.26,.045,n=5)
    x,z=1.0,.62;tube('r','metal','#2a2a32',[(x,-.4,z-.35,.045),(x,2.35,z+.5,.045)],10)
    for k in S1:ct('r','metal','#4a4c58',[(x,2.3,z+.48,.05),(x+.26*k,2.5,z+.55,.05),(x+.22*k,3.05,z+.72,.006)],10,7)
    return pv
def odin():
    c='#a88468';pv=man(c,'skin',.78,.62,.52,.04,arm=.25,leg=.2,cl='#3a2e24',fl=.27)
    lathe('b','cloth','#2a3444',[(.35,.88),(.7,.74),(1.0,.64),(1.3,.58)],n=40,flat=.86,fold=.1);sdf('b','metal','#5a626c',[((0,1.7,-.0),(.66,.44,.37)),((0,1.35,.04),(.56,.3,.4))],.045,.04,dec=.4)
    random.seed(4)
    for i in range(150):a=random.random()*6.28;spike('b','fur',random.choice(('#3a342e','#524a40','#241f1b')),(.78*cos(a),2.02+.1*random.random(),.36*sin(a)-.02),(cos(a)*.9,-.5,sin(a)*.9),random.uniform(.3,.5),.08,(0,-.08,0),5)
    with At((0,2.44,.18),O3,1.28):
        ogre(c,eye='#9adcff',brow='#c8c8c8',old=True);beard('#bfc0c2',140,.6);hairb('#bfc0c2',120,.4,.06);ell('h','cloth','#0d0b0a',(.08,.055,.215),(.07,.055,.05),seg=12);ct('h','cloth','#0d0b0a',[(.2,.16,.05,.02),(.08,.09,.25,.022),(-.08,.17,.23,.02),(-.2,.2,.0,.02)],14,6)
        lathe('h','metal','#6a7078',[(.13,.235),(.2,.23),(.32,.17),(.4,.04)],(0,0,-.03),26);lathe('h','metal','#c9a040',[(.12,.242),(.17,.24)],(0,0,-.03),26,cap=False)
        for s in S1:
            for i in range(6):spike('h','tooth','#cfd4d8',(s*.22,.2+.02*i,-.02),(s*(.5+.02*i),1,-.5),.52-.05*i,.05,(s*.04,0,-.04*i),5)
    x,z=1.0,.62;tube('r','wood','#4a3020',[(x,-.4,z-.35,.045),(x,2.5,z+.55,.04)],10);spike('r','metal','#d8e4ee',(x,2.45,z+.53),(0,1,.32),.85,.12,n=6)
    for i in range(5):tube('r','glow','#8ad0ff',[(x-.05,.9+.28*i,z+.12+.085*i,.02),(x+.05,1.0+.28*i,z+.15+.085*i,.02)],5)
    for s in S1:
        ell('b','fur','#0b0b10',(s*.72,2.32,-.02),(.11,.14,.22),(-.5,0,0),12);ell('b','fur','#0b0b10',(s*.72,2.47,.12),(.08,.08,.09),seg=10);spike('b','horn','#2a2a2e',(s*.72,2.46,.19),(0,-.15,1),.14,.03,n=5);ell('b','glow','#ff3a20',(s*.72+.05,2.49,.17),(.014,.014,.014),seg=6);ell('b','glow','#ff3a20',(s*.72-.05,2.49,.17),(.014,.014,.014),seg=6);spike('b','fur','#0b0b10',(s*.72,2.24,-.15),(0,-.4,-1),.3,.09,n=5)
    return pv
def ra():
    c='#8a5530';pv=man(c,'skin',.78,.6,.47,.03,arm=.23,leg=.2,cl='#c99a3a',fl=.27)
    lathe('b','cloth','#e6dcc0',[(.35,.8),(.7,.68),(1.0,.58),(1.2,.52)],n=40,flat=.86,fold=.12);lathe('b','metal','#d8a83a',[(1.08,.56),(1.2,.54)],n=36,flat=.86)
    for k in range(5):lathe('b','metal'if k%2==0 else'cloth',('#d8a83a','#1f5a9a','#d8a83a','#b03a24','#d8a83a')[k],[(1.72+.075*k,.72-.06*k),(1.79+.075*k,.68-.06*k)],n=36,flat=.66,cap=False)
    with At((0,2.46,.16),O3,1.3):
        sdf('h','fur','#6a4526',[((0,.07,-.02),(.2,.2,.22)),((0,-.02,.12),(.13,.13,.14)),('c',(0,-.1,-.04),(0,-.34,-.06),.16,.18)],.018,.03);sdf('h','fur','#e0d2b0',[((.09,-.04,.13),(.07,.09,.08)),((-.09,-.04,.13),(.07,.09,.08))],.018,.02);ct('h','horn','#2a2622',[(0,.06,.2,.075),(0,.05,.33,.055),(0,-.03,.41,.03),(0,-.12,.4,.004)],12,9);ct('j','horn','#1c1816',[(0,-.05,.18,.05),(0,-.07,.32,.02)],6,8);real.eyes('h',.075,.185,.1,.045,'#ffd23a',.1,'#0a0604');
        for s in S1:ct('h','wet','#0a0606',[(s*.07,.02,.235,.014),(s*.13,-.02,.2,.012),(s*.12,-.13,.16,.008)],8,5)
        for s in S1:
            for i in range(16):t=i/15;spike('h','cloth',('#1f4a8a','#d8a83a')[i%2],(s*(.17+.05*sin(t*3)),.17-.4*t,-.06),(s*.5,-1,-.1),.2,.07,(0,0,0),5)
        ell('h','glow','#ff9a2a',(0,.52,-.04),(.3,.3,.055),seg=26);lathe('h','metal','#e8bc4a',[(-.05,.33),(.05,.33)],at=(0,.52,-.04),n=36,rot=(pi/2,0,0),cap=False);ct('h','metal','#d8a83a',[(0,.24,.16,.03),(0,.36,.24,.04),(0,.45,.19,.04),(0,.45,.27,.02)],10,7)
    x,z=1.0,.62;tube('r','metal','#d8a83a',[(x,-.4,z-.35,.04),(x,2.3,z+.48,.04)],10);lathe('r','metal','#e8bc4a',[(-.05,.2),(.05,.2)],at=(x,2.62,z+.56),n=20,rot=(pi/2+.3,0,0),cap=False);ell('r','glow','#ffb040',(x,2.62,z+.56),(.13,.13,.05),seg=14);return pv
def peru():
    c='#b07a5a';pv=man(c,'skin',.82,.66,.58,.07,arm=.27,leg=.2,cl='#3a2a20',fl=.27)
    lathe('b','cloth','#7a2418',[(.35,.9),(.7,.78),(1.0,.68),(1.2,.62)],n=40,flat=.86,fold=.08);lathe('b','cloth','#3a2416',[(1.08,.68),(1.22,.64)],n=36,flat=.86);ell('b','metal','#c9a040',(0,1.15,.57),(.14,.12,.05),seg=16)
    random.seed(4)
    for i in range(140):a=random.random()*6.28;spike('b','fur',random.choice(('#5a3a22','#3a2414','#7a5434')),(.8*cos(a),2.0+.1*random.random(),.38*sin(a)-.02),(cos(a)*.9,-.5,sin(a)*.9),random.uniform(.3,.5),.08,(0,-.08,0),5)
    with At((0,2.44,.2),O3,1.3):
        ogre(c,eye='#ffe27a',brow='#8a3014',old=True);beard('#a8401a',150,.5);hairb('#a8401a',120,.36,.04)
        for s in S1:ct('j','fur','#a8401a',[(s*.05,-.26,.18,.05),(s*.08,-.5,.24,.05),(s*.07,-.72,.22,.035),(s*.07,-.84,.2,.005)],16,7);lathe('j','metal','#d0a040',[(-.03,.05),(.03,.05)],at=(s*.07,-.7,.22),n=10)
        lathe('h','metal','#7a7f88',[(.12,.24),(.2,.235),(.34,.16),(.5,.02)],(0,0,-.03),26);lathe('h','metal','#c9a040',[(.11,.247),(.16,.245)],(0,0,-.03),26,cap=False);box('h','metal','#7a7f88',(0,.06,.27),(.045,.17,.03),bv=.01)
    x,z=1.0,.62;tube('r','wood','#4a2e1a',[(x,-.1,z-.25,.055),(x,2.2,z+.45,.05)],10)
    for s in S1:sdf('r','metal','#8f979f',[('c',(x,2.0,z+.4),(x+s*.34,2.05,z+.42),.09,.05),((x+s*.42,2.05,z+.42),(.1,.42,.035))],.03,.03,dec=.4)
    for i in range(3):tube('r','glow','#bfe4ff',[(x-.3+.2*i,1.8,z+.46,.012),(x-.2+.2*i,2.05,z+.47,.014),(x-.32+.2*i,2.3,z+.48,.004)],4)
    return pv
def lady(c,cl,dress,arm,kind,eye,cap,lip):
    with At((0,-.95,0),O3,1.55):
        lathe('b','cloth',dress,[(.8,.46),(1.05,.36),(1.3,.27),(1.5,.2)],n=40,flat=.86,fold=.12);fem(c,arm,k2=kind,y=1.38,cl=cl)
    with At((0,2.68,.06),O3,1.75):girlh(c,eye,lip=lip,fang=False,cap=cap)
    return dict(b=O3,h=(0,2.42,0),j=(0,2.45,.1),l=(-.46,2.3,0),r=(.46,2.3,0),fl=O3,fr=O3)
def athe():
    pv=lady('#b89070','#c9b890','#d8d0bc','#c99a3a','metal','#8ae0ff','#3a2418','#7a3028')
    with At((0,2.68,.06),O3,1.75):
        lathe('h','metal','#c99a3a',[(.02,.2),(.12,.195),(.24,.14),(.29,.02)],(0,0,-.04),28,.98)
        for s in S1:sdf('h','metal','#c99a3a',[('c',(s*.15,.04,.03),(s*.12,-.12,.09),.045,.03)],.016,.02)
        for i in range(34):t=i/33;a=-.5+t*3.0;spike('h','fur','#8a1a20'if i%3 else'#e8e0d0',(0,.12+.19*cos(a-.2),-.04-.19*sin(a-.25)),(0,cos(a-.2),-sin(a-.2)),.26,.045,(0,0,-.05),5)
    for i in range(16):a=i/16*6.28;spike('b','scale','#5a7a4a',(.5*cos(a),2.12,.3*sin(a)),(cos(a),-.7,sin(a)),.36,.08,n=5)
    ell('b','metal','#d8b04a',(0,1.95,.36),(.17,.17,.06),seg=18);ell('b','glow','#8affc0',(-.055,1.98,.42),(.02,.015,.01),seg=6);ell('b','glow','#8affc0',(.055,1.98,.42),(.02,.015,.01),seg=6)
    x,z=.75,.78;tube('r','wood','#5a3a22',[(x,-.5,z-.35,.035),(x,2.5,z+.55,.035)],10);spike('r','metal','#e8eef4',(x,2.45,z+.53),(0,1,.32),.7,.09,n=6)
    lathe('l','metal','#c99a3a',[(0,.62),(.06,.61),(.14,.36),(.17,.04)],at=(-.8,1.25,.84),n=36,rot=(pi/2,0,-.1));lathe('l','metal','#8a1a20',[(.03,.52),(.1,.44)],at=(-.8,1.25,.85),n=36,rot=(pi/2,0,-.1),cap=False);return pv
def hera():
    pv=lady('#c29a80','#6a1a3a','#4a1f5a','#d0a040','metal','#d8a0ff','#1c0f12','#8a1a3a')
    with At((0,2.68,.06),O3,1.75):
        lathe('h','metal','#e0b84a',[(.13,.175),(.17,.18)],(0,0,-.04),28,cap=False)
        for i in range(9):a=-1.35+2.7*i/8;spike('h','metal','#e0b84a',(.175*sin(a),.16,.175*cos(a)-.04),(sin(a)*.3,1,cos(a)*.3),.22-.02*abs(i-4),.03,n=5);ell('h','glow','#c86aff',(.18*sin(a),.17,.18*cos(a)-.035),(.014,.018,.01),seg=6)
    for i in range(15):
        a=-1.25+2.5*i/14;d=Vector((sin(a),cos(a)*.9+.15,-.22));o=Vector((0,1.7,-.32));B=[(*(o+d*t),.05*(1-t*.55))for t in(0,.6,1.2,1.75)];ct('b','cloth','#1f6a5a',B,8,5);e=o+d*1.82
        for r,cc in((.19,'#2a8a5a'),(.13,'#c9a040'),(.085,'#1f4ab0')):ell('b','cloth'if r>.1 else'glow',cc,e+Vector((0,0,.05*(.2-r)*5)),(r,r*1.25,.03),seg=12)
    x,z=.75,.78;tube('r','metal','#d8b04a',[(x,-.5,z-.35,.035),(x,2.3,z+.48,.035)],10);ell('r','metal','#e8c45a',(x,2.42,z+.52),(.13,.13,.13),seg=14);ell('r','glow','#d07aff',(x,2.66,z+.58),(.09,.12,.09),seg=12);return pv
def kuku():
    c='#2f7a4a';tube('b','scale',c,[(.2,.2,-.7,.5),(0,.7,-.45,.52),(0,1.3,-.1,.5),(0,1.85,.0,.42),(0,2.2,.05,.36)],22)
    ct('b','scale','#d8c47a',[(0,.4,-.2,.3),(0,.9,.0,.36),(0,1.4,.28,.32),(0,1.95,.3,.24)],16,12);random.seed(5);C=('#1f9a7a','#2ac08a','#c8303a','#e0a030','#2a6ac0')
    for i in range(150):a=random.uniform(.6,5.7)-pi/2-pi*.0;y=random.uniform(.6,2.25);r=.48-.06*(y-1);spike('b','fur',random.choice(C),(r*cos(a+pi*.5),y,r*sin(a+pi*.5)-.1),(cos(a+pi*.5),.2,sin(a+pi*.5)-.3),random.uniform(.35,.6),.08,(0,-.12,0),5)
    with At((0,2.42,.2),(.12,0,0),2.5):snakeh(c,'h','j',eye='#ffb020')
    for i in range(30):a=-1.7+3.4*i/29;spike('h','fur',C[i%5],(.36*sin(a),2.55+.22*cos(a),-.05),(sin(a)*1.0,cos(a)*.95+.2,-.55),.85+.25*cos(a),.1,(0,0,-.1),6)
    for s,q in((-1,'l'),(1,'r')):
        ct(q,'scale',c,[(s*.42,1.8,0,.22),(s*.8,1.75,.05,.18),(s*1.0,1.35,.2,.14),(s*1.0,.98,.4,.11)],16,16);H,T=real.handE(s*1.0,.86,.48,s,.2,.3,3);sdf(q,'scale',c,H,.024,.025);real.claws(q,T,'#d8d0b0')
        for i in range(26):t=i/25;p=Vector((s*(.45+.55*min(1,t*1.4)),1.85-.75*max(0,t-.35),-.05+.3*t));spike(q,'fur',C[i%5],p,(s*.7,-.55+.5*(1-t),-.6),.95-.35*t,.1,(0,-.15,0),6)
    return dict(b=O3,h=(0,2.2,.1),j=(0,2.25,.25),l=(-.42,1.85,0),r=(.42,1.85,0),fl=O3,fr=O3)
def typh():
    c='#4a3630';pv=man(c,'skin',.86,.66,.58,.06,arm=.29,leg=.2,cl='#2a1410',fl=.3);random.seed(11)
    # από τη μέση και κάτω φίδια
    lathe('b','scale','#2c3a2a',[(.2,1.0),(.6,.86),(.95,.68),(1.22,.58)],n=40,flat=.9,fold=.12)
    for i in range(9):
        a=i*.7;ct('b','scale',('#33452f','#40331f','#2a3830')[i%3],[(.5*cos(a),1.15,.42*sin(a),.13),(.85*cos(a+.3),.75,.75*sin(a+.3)+.05,.16),(1.1*cos(a+.7),.3,.95*sin(a+.7)+.1,.15),(1.25*cos(a+1.0),-.1,1.1*sin(a+1.0),.1)],16,9)
    def snk(p,base,mid,end,r,col,e='#ffb020'):
        b,m,z=Vector(base),Vector(mid),Vector(end);w=Vector((random.uniform(-.12,.12),random.uniform(-.1,.12),.05));ct(p,'scale',col,[(*b,r*1.15),(*(b.lerp(m,.55)+w),r),(*m,r*.9),(*(m.lerp(z,.6)-w*.6),r*.75),(*z,r*.7)],18,9);d=(z-m).normalized();f=(d+Vector((0,-.25,.75))).normalized();h=z+f*r*1.1
        ell(p,'scale',col,h,(r*1.05,r*.78,r*1.35),seg=12);ell(p,'scale',col,h+f*r*1.3+Vector((0,-.12*r,0)),(r*.72,r*.45,r*.95),seg=10);ell(p,'wet','#5a0a0c',h+f*r*1.55+Vector((0,-.55*r,0)),(r*.6,r*.18,r*.8),seg=8)
        sd=f.cross(Vector((0,1,0)));sd=sd.normalized()if sd.length>.05 else Vector((1,0,0))
        for q in S1:ell(p,'glow',e,h+sd*q*r*.72+Vector((0,r*.45,0))+f*r*.55,(r*.2,r*.2,r*.2),seg=6);spike(p,'tooth','#d8d0b0',h+f*r*1.95+sd*q*r*.38+Vector((0,-.2*r,0)),(f.x*.2,-1,f.z*.2),r*.9,r*.13,n=5)
    G=('#3d5236','#55401f','#2f463c','#5a2e22')
    for k in S1:
        for i in range(4):snk('b',(k*(.42+.12*i),2.12-.05*i,-.22),(k*(.78+.3*i),2.72-.2*i+.12*(i%2),-.38),(k*(1.0+.34*i),2.98-.42*i,.12+.1*i),.115-.008*i,G[i])
        # φτερά
        B=[(k*.35,2.05,-.38,.09),(k*1.15,2.95,-.75,.075),(k*2.15,3.35,-.85,.05),(k*2.95,3.0,-.75,.015)];ct('b','horn','#1c1412',B,20,8)
        for i in range(34):
            t=i/33;x=.45+2.45*t;y=2.1+1.28*sin(min(1,t*1.25)*1.5)-.35*max(0,t-.75);spike('b','fur',('#17100e','#241613','#3a1a12')[i%3],(k*x,y,-.5-.32*sin(t*3)),(k*(.15+.5*t),-1,-.12),1.75-.75*t,.15,(0,-.12,0),5)
        # σπασμένες αλυσίδες στους καρπούς
        q='l'if k<0 else'r'
        for j in range(3):lathe(q,'metal','#5a5148',[(-.03,.17),(.03,.17)],(k*1.02,1.0+.06*j,.36),14,cap=False)
        for j in range(5):ell(q,'metal','#5a5148',(k*1.13,.86-.13*j,.36+.03*j),(.045,.075,.02)if j%2 else(.02,.075,.045),seg=8)
    with At((0,2.44,.18),O3,1.34):
        ogre(c,eye='#ff8a1a',brow='#120a08',old=True)
        for i in range(70):a=random.uniform(-1.15,1.15);y=random.uniform(-.24,-.1);spike('h','glow'if i%3 else'fur',('#ff7a1a','#ffb040','#1a0e0a')[i%3 if i%3 else 2],(.17*sin(a),y,.17*cos(a)+.02),(sin(a)*.5,-1,.35),random.uniform(.2,.44),.035,(0,.06,0),5)
        for i in range(17):
            a=-1.9+3.8*i/16;y=.24+.05*cos(a);snk('h',(.17*sin(a),y-.06,-.02-.08*abs(sin(a))),(.32*sin(a)+.05*sin(i*2.),y+.22+.1*(i%3),-.1),(.52*sin(a),y+.34+.16*cos(a)+.08*(i%2),.1+.08*(i%3)),.042,G[i%4],'#ff5a20')
        for k in S1:horn('h','#241a16',[(k*.17,.18,.04,.06),(k*.36,.4,.0,.05),(k*.42,.72,.12,.03),(k*.3,.95,.3,.004)])if 0 else ct('h','horn','#2a1e18',[(k*.17,.18,.04,.062),(k*.38,.38,-.02,.052),(k*.46,.72,.08,.034),(k*.34,.98,.26,.004)],16,9)
    # ρωγμές με φωτιά στο στήθος
    for i in range(11):
        x=random.uniform(-.45,.45);y=random.uniform(1.4,2.0);z=.52-.45*x*x-.1*abs(y-1.7);A=[(x,y,z,.012)]
        for j in range(4):x+=random.uniform(-.09,.09);y-=random.uniform(.05,.12);A.append((x,y,.53-.45*x*x-.12*abs(y-1.7),.014 if j<3 else .003))
        tube('b','glow','#ff6a18',A,5)
    return pv
# κομμάτια που φαίνονται όταν κόβεται κάτι
def gore(n,pv):
    M='#8a0c10';D='#4a0508';B='#d8cca8';ladyq=n in('athe','hera');W={}
    for s,q in((-1,'l'),(1,'r')):
        X=[v for p in P if p['p']==q and p['k']in('skin','skinf','scale')for v in p['V']];lo=min(v.y for v in X) if not ladyq else 0
        if ladyq:zc=max(v.z for v in X)-.42;f=lambda v,zc=zc:v.z>zc;C=[v for v in X if abs(v.z-zc)<.07]
        else:yc=lo+.52;f=lambda v,yc=yc:v.y<yc;C=[v for v in X if abs(v.y-yc)<.07]
        o=sum(C,Vector())/len(C);W[q]=o
        for p in[p for p in P if p['p']==q]:
            if p['k']not in('skin','skinf','scale')or len(p['V'])<60:
                m=sum(p['V'],Vector())/len(p['V'])
                if p['k']in('horn','claw','metal','glow','wood')or f(m):p['p']=q+'h'
                continue
            keep=[];cut=[]
            for F in p['F']:(cut if f(sum((p['V'][i]for i in F),Vector())/len(F))else keep).append(F)
            if not cut:continue
            def sub(Fs):
                ix={};V=[];G=[]
                for F in Fs:
                    g=[]
                    for i in F:
                        if i not in ix:ix[i]=len(V);V.append(p['V'][i])
                        g.append(ix[i])
                    G.append(tuple(g))
                return V,G
            V,G=sub(cut);e=dict(p);e.update(p=q+'h',V=V,F=G);P.append(e);V,G=sub(keep);p['V']=V;p['F']=G
        for part in('g'+q,q+'g'):# κόλλημα στο μπράτσο και στο κομμένο χέρι
            ell(part,'wet',M,o,(.15,.09,.15)if not ladyq else(.09,.09,.07),seg=14);random.seed(5);dn=Vector((0,-1,0))if not ladyq else Vector((0,-.2,1));
            if part[0]=='q'or part==q+'g':dn=-dn
            tube(part,'tooth',B,[(*(o-dn*.05),.05),(*(o+dn*.17),.055),(*(o+dn*.22),.03)],8);tube(part,'tooth',B,[(*(o+Vector((.07,0,.03))),.035),(*(o+dn*.12+Vector((.07,0,.03))),.03)],7)
            for i in range(9):a=i*.7;d=Vector((cos(a)*.11,0,sin(a)*.11));L=random.uniform(.14,.42);tube(part,'wet',D if i%2 else M,[(*(o+d),.022),(*(o+d*1.2+Vector((0,-L*.5,0))),.014),(*(o+d*1.25+Vector((0,-L,0))),.004)],5)
    # ανοιχτό στήθος με πλευρά και καρδιά
    y=1.72 if not ladyq else 1.62;z=max((v.z for p in P if p['p']=='b'and p['k']!='fur'for v in p['V']if abs(v.x+.2)<.16 and abs(v.y-y)<.12),default=.45);x0=-.2
    sdf('gc','wet',M,[((x0,y,z-.03),(.25,.3,.075)),((x0+.14,y+.16,z-.03),(.12,.1,.06)),((x0-.1,y-.24,z-.04),(.12,.13,.06))],.024,.03,rough=.0);ell('gc','wet','#1c0204',(x0,y,z+.02),(.18,.22,.045),seg=16)
    for i in range(4):yy=y+.15-.1*i;tube('gc','tooth',B,[(x0-.22,yy+.03,z-.01,.024),(x0-.09,yy,z+.085,.026),(x0+.07,yy-.02,z+.085,.024),(x0+.2,yy-.0,z+.0,.02)],7)
    ell('gc','glow','#ff3a20',(x0+.03,y-.0,z+.035),(.075,.09,.04),seg=12);random.seed(8)
    for i in range(14):a=random.uniform(-.24,.24);l=random.uniform(.15,.5);tube('gc','wet',D if i%2 else M,[(x0+a,y-.2,z+.02,.02),(x0+a,y-.2-l*.6,z+.03,.013),(x0+a,y-.2-l,z+.02,.005)],5)
    # έντερα
    yb=1.22 if not ladyq else 1.05;zb=z+.05;A=[];random.seed(3)
    for i in range(34):t=i/33;A.append((.22*sin(t*17)*(1-.3*t)+.05,yb-.95*t+.05*cos(t*23),zb+.07+.09*cos(t*17),.062-.02*t))
    tube('gi','wet','#9a3a40',curve(A,60),8);sdf('gi','wet',M,[((.05,yb+.02,zb-.03),(.3,.13,.08))],.026,.03)
    # μισό πρόσωπο: κρανίο
    hy,hz,k=(2.44,.18,1.28)if not ladyq else(2.68,.06,1.75)
    if n=='kuku':hy,hz,k=2.5,.35,1.5
    if ladyq:k=1.35
    with At((0,hy,hz),O3,k):
        sdf('gf','tooth',B,[((-.1,.07,.1),(.125,.15,.13)),((-.09,-.08,.14),(.085,.07,.08)),('-',(-.08,.055,.24),(.055,.045,.08)),('-',(-.02,-.04,.27),(.03,.045,.05))],.016,.015);ell('gf','wet','#120204',(-.08,.055,.17),(.05,.045,.035),seg=12);sdf('gf','wet',M,[('c',(.02,.24,.1),(.03,.0,.26),.03,.035),('c',(.03,.0,.26),(.0,-.16,.2),.03,.03),((-.2,-.08,.05),(.05,.12,.08))],.018,.015)
        for i in range(6):spike('gf','tooth',B,(-.02-.025*i,-.13,.22-.015*i),(0,-1,.05),.055,.013,n=6)
        for i in range(8):l=.1+.05*(i%4);tube('gf','wet',D,[(-.02-.025*i,.0-.02*i,.24-.02*i,.012),(-.02-.028*i,-.03*i-l,.24-.02*i,.004)],5)
    # λαιμός χωρίς κεφάλι
    ny=2.16 if not ladyq else 2.3;ell('gn','wet',M,(0,ny+.02,.04),(.24,.1,.22),seg=18);ell('gn','wet',D,(0,ny+.08,.08),(.1,.05,.09),seg=12)
    for i in range(6):ell('gn','tooth',B,(0,ny+.08+.085*i,-.03-.02*i),(.075-.006*i,.036,.075-.006*i),seg=10);[spike('gn','tooth',B,(0,ny+.08+.085*i,-.03-.02*i),d,.13,.022,n=5)for d in((1,.1,-.3),(-1,.1,-.3),(0,-.2,-1))]
    for i in range(12):a=i*.52;tube('gn','wet',M if i%2 else D,[(.2*cos(a),ny,.04+.19*sin(a),.035),(.28*cos(a),ny+.12,.04+.26*sin(a),.022),(.36*cos(a),ny+.02,.04+.34*sin(a),.005)],5)
    r=dict(pv);r.update(lh=pv['l'],rh=pv['r'],gl=pv['l'],gr=pv['r'],lg=pv['l'],rg=pv['r'],gc=pv['b'],gi=pv['b'],gf=pv['h'],gn=pv['b'],wl=tuple(W['l']),wr=tuple(W['r']));return r
ALL=['zeus','pose','hade','odin','ra','peru','athe','hera','kuku']
os.makedirs('glite',exist_ok=True)
for n in sys.argv[1:]or ALL:
    bpy.ops.wm.read_factory_settings(use_empty=True);random.seed(3);P.clear();mon.BASE[0]=0;O={}
    pv=globals()[n]();P[:]=[q for q in P if q['p']not in('fl','fr')];pv=gore(n,pv);P[:]=[q for q in P if len(q['V'])]
    for q in P:
        if q['k']=='glow'or q['p'][0]=='g'or q['p']in('lg','rg'):continue
        k=.62;q['c']=(q['c']*.86+q['c'].mean()*.14)*k
        if'C'in q:q['C']=[c*.8 for c in q['C']]
        if q['k']=='matte':q['k']='cloth'
    finish(n,pv,O,.0);json.dump(O[n],open(f'glite/{n}.json','w'),separators=(',',':'))
