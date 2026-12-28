import sys
from shot import run
from PIL import Image,ImageDraw
I=[]
def f(g):
    g.evaluate("window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;for(const k in GOF)sv.own[k]=1;for(const k of['spike','oil','door'])sv.nest[k]=3;sv.xp={}")
    for mon,k in[x for x in(('drak','zeus'),('mino','pose'),('medu','athe'),('hydra','hera'),('cerb','hade'),('fenr','odin'),('ammit','ra'),('golem','peru'),('nian','kuku'),('drak','typh')) if x[1] in O]:
        import time;t0=time.time();g.evaluate("([m,k])=>{sv.mon=m;for(const q in GOF){sv.gd=sv.gd||{};sv.gd[q]=1}G.on=false;__menu();document.querySelector('[data-m='+m+']').click();if(k=='typh')document.getElementById('tyb').click();else{sv.sy={[m]:5};__menu();document.querySelector('[data-m='+m+']').click();document.getElementById('stob').click();document.querySelector('.gd button').click()}}",[mon,k])
        if k!='typh':
            pass
        for _ in range(100):
            g.wait_for_timeout(120);g.evaluate("G.m.hp=G.m.max;__tick(.001)")
            if g.evaluate("m=>!!ARTM[m]&&__room()==11&&!!__god()",mon):break
        print(k,time.time()-t0,flush=True)
        for ph,s in((2,'l'),(3,'l')):
            g.evaluate("([ph,s])=>{const g=G.gd,m=G.m;const go=n=>{for(let i=0;i<n;i++){m.hp=m.max;__tick(.04)}};go(20);while(g.ph<ph){g.hp=g.max*(g.k=='typh'?[.79,.59,.39,.19]:[.74,.49,.24])[g.ph];hurtG({x:0,z:-3,k:'gh'},1);go(120)}g.hnd&&(g.hnd.dead=true);g.hnd=null;g.bow=0;G.Z=[];m.x=s=='l'?-2:2;m.z=0;const b={id:G.id++,r:11,k:'gh',x:m.x,z:0,a:0,hp:1e9,max:1e9,rad:1.55,t:9,q:s};G.B.push(b);g.act=null;g.hnd=b;m.x*=-1;go(25);document.getElementById('btns').style.opacity=0}",[ph,s])
            g.evaluate("document.getElementById('msg').style.opacity=0;window.__nr=0;__tick(.02);window.__nr=1");g.wait_for_timeout(200);g.screenshot(path='tmp.png');m=Image.open('tmp.png').convert('RGB');ImageDraw.Draw(m).text((120,120),f'{k} {ph}{s}',fill='yellow',font_size=26);I.append(m)
O=sys.argv[1].split(',')
run(f,(360,740),1,'index.html')
o=Image.new('RGB',(720*3,1480))
for i,m in enumerate(I):o.paste(m.crop((0,330,360,700)).resize((720,740)),(i//2*720,i%2*740))
o.save('/tmp/hand2.jpg',quality=88)
