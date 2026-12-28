from shot import run
def f(g):
    g.evaluate("window.__nr=1;sv.runs=9;sv.tut=1;__menu()")
    for b in('nestb','missb'):
        g.evaluate("b=>document.getElementById(b).click()",b);g.wait_for_timeout(300);print(b,g.evaluate("(()=>{const e=document.querySelector('.scr.on'),h=e.querySelector('.hd');return JSON.stringify([e.id,h.getBoundingClientRect().top,e.scrollTop,getComputedStyle(h).margin,getComputedStyle(e).alignItems,e.scrollHeight,e.clientHeight,h.nextElementSibling.offsetHeight])})()"));g.evaluate("__menu()")
run(f,(393,780),1)
