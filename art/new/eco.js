const s0=require('fs').readFileSync('index.html','utf8'),s=[...s0.matchAll(/<script>([\s\S]*?)<\/script>/g)][0][1];
new Function(s+`
let t=0;for(const k in NEST){let q=0;for(let l=0;l<NEST[k][2];l++){sv.nest[k]=l;q+=price(k)}t+=q}
let f=0;for(let l=1;l<20;l++)f+=40+25*l;let m=0;for(let i=0;i<28;i++)m+=30+9*i+(WM[i][0]=='c'?60:WM[i][0]=='g'?300:0);
console.log('φωλιά',t,'ένα τέρας 1-20',f,'24 τέρατα',f*24,'χάρτης αμοιβές',m,'ιστορία ανά τέρας',[0,1,2,3,4].reduce((a,i)=>a+30+25*i,100),'θεός 300','ώρα φόρος 28/ω', 'LVX20',LVX[19]);
for(const k in NEST)console.log(k,NEST[k].slice(0,4).join('|'));`)();
