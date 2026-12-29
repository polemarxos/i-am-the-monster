s=open('rb3.py').read()
i=s.index('    for rb in')
s=s[:i]+'''    print(g.evaluate("(()=>{const o=ev;window.__L=[];ev=(k,e)=>{__L.push(k+':'+(G.t|0)+':'+(G.m?G.m.hp|0:0));if(__L.length>60)__L.shift();return o(k,e)};return typeof o})()"))
    for k in range(9):
        g.evaluate("()=>{__L.length=0;sv.wm=11;sv.wt=Date.now();sv.wr={};__menu();document.getElementById('wmob').click();document.querySelector('.wmn[data-i=\\"10\\"]').click();document.getElementById('wmg').click()}");g.wait_for_timeout(300)
        r=g.evaluate(BOT);print(r,flush=True)
        if not r[0]:print(g.evaluate("__L.slice(-25).join(' ')"));break
run(f,(393,780),1,'index.html')
'''
open('rb5.py','w').write(s)
