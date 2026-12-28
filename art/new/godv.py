import sys
from shot import run
from PIL import Image
ims=[]
def f(g):
    for k in sys.argv[2].split(','):
        for hide in (['gl','gr','lg','rg','gc','gi','gf','gn'],['lh','lg','rg','gn','gr']):
            g.evaluate("""async([k,H])=>{window.ARTG=window.ARTG||{};if(!ARTG[k]&&!(window.GVW||{})[k])await new Promise(r=>{const e=document.createElement('script');e.src='art/g_'+k+'.js';e.onload=r;document.head.append(e)});__gview(k,H)}""",[k,hide]);g.wait_for_timeout(1200);g.evaluate("__gview()");g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
run(f,(760,620),1.2)
w,h=ims[0].size;C=6;o=Image.new('RGB',(C*w,-(-len(ims)//C)*h))
for i,m in enumerate(ims):o.paste(m,(i%C*w,i//C*h))
if o.width>2000:o=o.resize((2000,o.height*2000//o.width))
o.save(sys.argv[1],quality=88)
