s=open('index.html').read()
s=s.replace("window.__tick=tick;","window.__tick=tick;window.__prog=()=>ren.info.programs.length;window.__last=n=>ren.info.programs.slice(-n).map(p=>p.name+':'+p.cacheKey.slice(0,95)+'…'+p.cacheKey.slice(-90)).join(' || ');window.__mem=()=>ren.info.memory.geometries+'/'+ren.info.memory.textures;",1)
i=s.index("function events(");j=s.index("{",i)+1;s=s[:j]+"window.__evs=G.ev.map(e=>e.k);"+s[j:];open('jk.html','w').write(s)
