const s0=require('fs').readFileSync('index.html','utf8'),s=[...s0.matchAll(/<script>([\s\S]*?)<\/script>/g)][0][1];
new Function(s+`;let t=0,k_=0;for(const k in NEST){let q=0,g=[];sv.nest={};for(let l=0;l<NEST[k][2];l++){sv.nest[k]=l;g.push(price(k));q+=price(k);k_+=pSk(k)}t+=q;console.log(k,q,g.join(' '))}console.log('σύνολο',t,'κρανία',k_)`)();
