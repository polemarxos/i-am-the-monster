from shot import run,SET
from PIL import Image
def f(g):
    ims=[]
    for w,k in (('sno','yeti'),('sto','skyl'),('fog','baba'),('san','mant')):
        g.evaluate("k=>{sv.own[k]=1;sv.mon=k;window.__nr=1;begin()}",k)
        for _ in range(60):
            g.wait_for_timeout(150);g.evaluate("__tick(.001)")
            if g.evaluate("k=>!!ARTM[k]&&__room()==HOME[k]",k):break
        g.evaluate(SET,[k,1,['war','arc'],{},[(-2.6,-1.5),(2.6,-1.6)],0]);g.evaluate("w=>{document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'));__wx(w);window.__nr=0;for(let i=0;i<14;i++){G.m.hp=G.m.max;G.H.forEach(h=>h.cd=5);__tick(.1)}}",w)
        g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
    w,h=ims[0].size;o=Image.new('RGB',(4*w,h))
    for i,m in enumerate(ims):o.paste(m,(i*w,0))
    o.save('/tmp/w1.jpg')
run(f,(400,800),1)
