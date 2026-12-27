// γρήγορος έλεγχος ισορροπίας: node sim3.js N file [τέρατα]
const fs=require('fs'),src=fs.readFileSync(__dirname+'/sim.js','utf8');let b=src.split('new Function(')[1];b=src.slice(src.indexOf('`')+1,src.indexOf('const full={}'));
const s0=fs.readFileSync(process.argv[3],'utf8'),s=[...s0.matchAll(/<script>([\s\S]*?)<\/script>/g)][0][1];b=b.replace('G.ev.length=0;react','G.ev.length=0;if(G.rage>=100&&live().length>2)berserk();react');const only=(process.argv[4]||'').split(',').filter(Boolean);
new Function('N','only',s+b+`const full={};for(const k in NEST)full[k]=NEST[k][2];for(const o in MON)if(!only.length||only.includes(o)){row(o+' '+MON[o].cost,o,0,AK,1,mid);row(o+' r10 full',o,10,AK,1,good,full)}`)(+process.argv[2],only);
