from shot import run,SET
def f(g):
    g.evaluate("for(let i=0;i<3;i++)__tick(.03)");g.wait_for_timeout(1200);g.evaluate("__tick(.03)");g.wait_for_timeout(200);g.screenshot(path='l.png')
    g.evaluate("document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'))")
    W=['war','war','war','war','mag','mag','arc','arc','heal','scr'];g.evaluate(SET,['drak',6,W,{},[(i%5*1.6-3,-i//5*1.5)for i in range(10)],0]);g.wait_for_timeout(1000);print(g.evaluate("(()=>{__tick(.03);const r=__inf();return[r.calls,r.triangles]})()"))
run(f,(915,412))
