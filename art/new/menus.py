import sys
from shot import run
from PIL import Image
ims=[]
def f(g):
    def sh():g.evaluate("for(let i=0;i<3;i++)__tick(.03)");g.wait_for_timeout(300);g.evaluate("__tick(.03)");g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
    g.wait_for_timeout(500);sh()
    g.evaluate("sv.bones=700;sv.own.hydra=1")
    for k in sys.argv[3].split(','):
        g.evaluate("k=>{document.querySelector('[data-m='+k+']').click()}",k);g.wait_for_timeout(1500);sh()
    g.evaluate("document.getElementById('mythb').click()");sh()
run(f,(int(sys.argv[1]),int(sys.argv[2])),1.4)
w,h=ims[0].size;C=5 if h>w else 3;o=Image.new('RGB',(C*w,-(-len(ims)//C)*h))
for i,m in enumerate(ims):o.paste(m,(i%C*w,i//C*h))
if o.width>2300:o=o.resize((2300,o.height*2300//o.width))
o.save(sys.argv[4]);print(o.size)
