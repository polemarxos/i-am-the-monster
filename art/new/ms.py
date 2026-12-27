import sys
from shot import run,SET
from PIL import Image,ImageDraw
K=sys.argv[2].split(',');rows=[]
W=['war','war','arc','bar','kam']
def f(g):
    g.evaluate("window.__nr=1;for(let i=0;i<3;i++)__tick(.03)")
    for k in K:
        ims=[]
        def sh():g.wait_for_timeout(60);g.screenshot(path='tmp_m.png');ims.append(Image.open('tmp_m.png').convert('RGB'))
        g.evaluate("k=>{for(const q in MON)sv.own[q]=1;sv.mon=k;window.__nr=1;begin()}",k)
        for _ in range(60):
            g.wait_for_timeout(100)
            if g.evaluate("k=>!!ARTM[k]",k):break
        g.evaluate("document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'))")
        for a in('claw','fire','stomp','charge'):
            g.evaluate(SET,[k,{'claw':1,'fire':4,'stomp':7,'charge':1}[a],W,{},[(-1.2,1.4),(1.4,1.2),(-1.8,-1),(2,-1),(.1,.3)],0])
            g.evaluate("""([a])=>{window.__nr=1;for(let i=0;i<10;i++){G.m.hp=G.m.max;G.H.forEach(h=>h.cd=5);__tick(.02)}attack(a);const D=A[a];const q={eat:.45,swing:.45,carry:.6,dash:.2,leap:.25,rock:.45,volley:.32,pull:.3,trap:.5,pool:.6,guard:.7,spin:.6}[D.kind]||(D.hit||.2)+.06;const n=Math.ceil(q/.03);for(let i=0;i<n;i++){if(i==n-1)window.__nr=0;G.m.hp=G.m.max;__tick(.03)}}""",[a]);sh()
        rows.append((k,ims))
run(f,(430,430),1.0)
w,h=rows[0][1][0].size;C=2;o=Image.new('RGB',(C*4*w//1,-(-len(rows)//C)*h));d=ImageDraw.Draw(o)
for i,(k,I) in enumerate(rows):
    for j,m in enumerate(I):o.paste(m,((i%C)*4*w+j*w,i//C*h))
    d.text(((i%C)*4*w+6,i//C*h+100),k,fill='yellow')
o=o.resize((o.width*2//3,o.height*2//3),Image.LANCZOS);o.save(sys.argv[1]);print(o.size)
