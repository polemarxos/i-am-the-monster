from shot import run
def f(g):
    g.evaluate("sv.own={drak:1,mino:1,medu:1,cycl:1}")
    for m in('drak','mino','medu','cycl'):
        g.evaluate("m=>{sv.mon=m;window.__nr=1;begin()}",m);g.wait_for_timeout(1500);print(m,g.evaluate("document.getElementById('btns').innerText.replace(/\\n+/g,' | ')"))
run(f)
