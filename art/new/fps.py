# μέσος χρόνος js ανά καρέ (χωρίς ζωγραφική)
from shot import run
def f(g):
    g.evaluate("sv.mon='drak';window.__nr=1;sv.tut=1;begin()");g.wait_for_timeout(2500)
    print(g.evaluate("()=>{G.wave=6;const t=performance.now();let n=0;while(n++<400&&G.on){G.m.hp=G.m.max;__tick(.016)}return[(performance.now()-t)/n,n,G.H.length]}"))
run(f,(390,780),1)
