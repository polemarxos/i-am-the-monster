from shot import run
def f(g):
    print(g.evaluate("""async()=>{const r=[];for(const c of['war','arc']){r.push(await new Promise(r=>{const s=document.createElement('script');s.src='art/v_'+c+'.js';s.onload=()=>r('ok');s.onerror=()=>r('err');document.head.append(s);setTimeout(()=>r('time'),5000)}))}return[r,typeof VO,Object.keys(window.VO||{}),performance.now()|0]}"""),flush=True)
run(f)
