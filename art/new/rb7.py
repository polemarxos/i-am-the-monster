s=open('rb3.py').read()
i=s.index('    for rb in')
b=s[:i]
s=b+'''    for rb,n in((1,17),(1,26),(1,8)):
        g.evaluate("([n,rb])=>{sv.wm=28;sv.wt=Date.now();sv.wr=rb?{[n]:1}:{};__menu();document.getElementById('wmob').click();document.querySelector(`.wmn[data-i=\\"${n}\\"]`).click();document.getElementById('wmg').click()}",[n,rb]);g.wait_for_timeout(300)
        r=g.evaluate(BOT);print(rb,n,r,g.evaluate("JSON.stringify({c:G.vil.city,king:G.vil.king,go:G.vil.go,m:[G.m.x,G.m.z],B:G.B.filter(b=>!b.dead&&b.hp).map(b=>[b.k,b.x,b.z,b.hp|0]),H:live().map(h=>[h.c,h.x.toFixed(1),h.z.toFixed(1),h.hp|0,h.wait.toFixed(1),h.flee?1:0,h.rv?1:0])})"),flush=True);g.wait_for_timeout(9000)
run(f,(393,780),1,'index.html')
'''
exec(s)
