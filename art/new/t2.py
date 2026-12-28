from shot import run
def f(g):
    g.evaluate("window.__nr=1;delete sv.tut;sv.runs=0;sv.own={drak:1};sv.mon='drak';__menu()");print(g.evaluate("document.getElementById('start').disabled"))
    g.evaluate("document.getElementById('start').click()");g.wait_for_timeout(800);print(g.evaluate("[typeof G,G&&!!G.tu,sv.tut,sv.runs,[...document.querySelectorAll('.scr.on')].map(e=>e.id).join()]"))
run(f,(390,780),.7)
