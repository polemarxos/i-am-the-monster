s=open('rb3.py').read()
i=s.index('    for rb in')
b=s[:i].replace("__tick(.04)}__inp.b=null","const w=JSON.stringify([m.hp|0,m.act&&m.act.k,G.t|0]);__tick(.04);window.__q=[w,m.hp|0,G.dead,G.win,live().length,G.B.filter(b=>!b.dead).map(b=>b.k).join(),document.getElementById('msg')&&document.getElementById('msg').textContent,G.why||0]}__inp.b=null")
s=b+'''    for k in range(40):
        g.evaluate("()=>{sv.wm=11;sv.wt=Date.now();sv.wr={};__menu();document.getElementById('wmob').click();document.querySelector('.wmn[data-i=\\"10\\"]').click();document.getElementById('wmg').click()}");g.wait_for_timeout(300)
        r=g.evaluate(BOT);print(r,end=" ",flush=True)
        if not r[0]:print(g.evaluate("JSON.stringify(__q)"));break
run(f,(393,780),1,'index.html')
'''
open('rb6.py','w').write(s) if 0 else exec(s)
