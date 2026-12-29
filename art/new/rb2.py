import re
s=open('rb.py').read()
bot=s[s.index('BOT="""'):s.index('def f(g)')]
open('rb3.py','w').write('''from shot import run
'''+bot+'''
def f(g):
    g.evaluate("window.__nr=1;window.__stop=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.xp={drak:LVX[14]};sv.wq=Date.now()+9e6")
    for rb in(0,1):
        for n in(10,10,10,2,5):
            g.evaluate("([n,rb])=>{sv.wm=11;sv.wt=Date.now();sv.wr=rb?{[n]:1}:{};__menu();document.getElementById('wmob').click();document.querySelector(`.wmn[data-i=\\"${n}\\"]`).click();document.getElementById('wmg').click()}",[n,rb]);g.wait_for_timeout(300)
            r=g.evaluate(BOT);print(rb,n,r,g.evaluate("JSON.stringify({hp:G.m.hp,t:G.t,st:G.st&&Object.fromEntries(Object.entries(G.st).filter(e=>typeof e[1]!='object')),live:live().length,rv:G.H.filter(h=>h.rv).map(h=>[h.hp|0,h.dead])})"),flush=True)
run(f,(393,780),1,'index.html')
''')
