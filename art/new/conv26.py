# το μενού δεν κληρονομεί τίποτα από την τελευταία μάχη: στάση, ζάλη, βέλη, ξόρκια
r("function draw(dt,T){const m=G.m;","function draw(dt,T){let m=G.m;")
r("hud0=!menu;","hud0=!menu;if(menu)m=Object.assign({},m,{x:0,y:0,z:-4.4,dir:0,hp:1,max:1,act:null,sup:null,stun:0,mv:false,hid:0,rg:0});")
r("if(G.dead){mp.b.rotation.x=-1.2;","if(G.dead&&!menu){mp.b.rotation.x=-1.2;")
r("mon.visible=!(G.dead&&T%1>2);","mon.visible=true;")
for q in 'PQS':
    v={'P':'p','Q':'q','S':'p'}[q]
    a=f"for(const {v} of G.{q}){{let v={q}V.get";r(a,a.replace(f"of G.{q})",f"of menu?[]:G.{q})"))
    a=f"of {q}V)if(!G.{q}.some(";r(a,f"of {q}V)if(menu||!G.{q}.some(")
