from shot import run
from PIL import Image
def f(g):
    ims=[]
    def sh():g.evaluate("window.__nr=0;for(let i=0;i<4;i++)__tick(.03);window.__nr=1");g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("window.__nr=1;delete sv.tut;sv.runs=0;document.getElementById('start').click()");g.wait_for_timeout(2500)
    for _ in range(10):
        q=g.evaluate("({i:G.tu&&G.tu.i,t:document.getElementById('tut').textContent})");print(q)
        if q['i'] is None:break
        g.evaluate("for(let i=0;i<14;i++)__tick(.03)");sh()
        g.evaluate("""()=>{if(!G.tu)return;const j=G.tu.i;const K=['claw','fire','stomp','charge'];for(let n=0;n<400&&G.tu&&G.tu.i==j;n++){const t=near(),i=__inp;i.b=null;if(j==0){i.x=1;i.z=0}else if(t){const a=t.x-G.m.x,b=t.z-G.m.z,d=Math.hypot(a,b)||.01;i.x=a/d*(d>1.5?1:.05);i.z=b/d*(d>1.5?1:.05);if(j<5)i.b=K[j-1];else if(j<7)i.b=n%9<5?'claw':null;else if(n==5)berserk()}__tick(.03)}__inp.b=null;__inp.x=__inp.z=0}""")
        g.wait_for_timeout(200)
    g.wait_for_timeout(2200);print('μετά',g.evaluate("[!!G.tu,G.wave,G.H.length,sv.tut]"));sh()
    w,h=ims[0].size;o=Image.new('RGB',(len(ims)*w,h))
    for i,m in enumerate(ims):o.paste(m,(i*w,0))
    o.save('/tmp/tut.jpg')
run(f,(390,780),.7)
