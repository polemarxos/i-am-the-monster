import sys
from shot import run
from PIL import Image
ims=[]
def f(g):
    def sh():g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("()=>{sv.runs=9;sv.own.mino=1;sv.own.harp=1;window.__nr=1;menu()}");g.wait_for_timeout(200);sh()
    g.evaluate("document.getElementById('wmob').click()");g.wait_for_timeout(1500);sh()
    for d,rb in((7,{}),(17,{'3':1,'14':1}),(27,{}),(28,{})):
        g.evaluate("([d,r])=>{sv.wm=d;sv.wr=r;sv.wq=Date.now()+9e6;sv.wt=Date.now()-36e6;wmap()}",[d,rb]);g.wait_for_timeout(500);sh()
    g.evaluate("()=>{sv.wm=9;sv.wr={};wmap(8)}");g.wait_for_timeout(1300);sh();g.wait_for_timeout(1500);sh()
run(f,(360,780),1,sys.argv[2])
w,h=ims[0].size;o=Image.new('RGB',(len(ims)*w,h))
for i,m in enumerate(ims):o.paste(m,(i*w,0))
o=o.resize((2300,h*2300//o.width),3);o.save(sys.argv[1],quality=88)
