from shot import run
s=open('index.html').read();s=s.replace("camP.copy(cam.position);return}","camP.copy(cam.position);window.__D=JSON.stringify([q,m,o,D,cam.position.toArray(),fit.h,VW,cam.view]);return}",1);open('port.html','w').write(s)
def f(g):
    g.evaluate("window.__nr=1;__menu()");g.wait_for_timeout(1500);g.evaluate("for(let i=0;i<20;i++)__tick(.03)");print(g.evaluate("window.__D"))
run(f,(393,780),1,'port.html')
