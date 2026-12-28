# δέκατο ένατο στάδιο: παγίδες μόνο στο μπουντρούμι, κομμένα χέρια, νέο μενού
r("TR[k].visible=hud0&&!!G.n[k]","TR[k].visible=hud0&&!!G.n[k]&&(k=='bat'||!G.gd&&!G.vil&&!G.cine)")
r("if(G.n.spike){G.spT-=dt;","if(G.n.spike&&!G.vil&&!G.gd){G.spT-=dt;")
r("(G.n.oil&&h.z<-3?","(G.n.oil&&!G.vil&&!G.gd&&h.z<-3?")
r("const f=q.fl[i];if(f.rest)continue;","const f=q.fl[i];if(f.rest){f.rt=(f.rt||0)+dt;if(f.rt>1.6){f.o.position.y-=dt*1.1;if(f.rt<3.4&&R()<.5)part(f.o.position.x+(R()-.5)*2,.2,f.o.position.z+(R()-.5)*2,0,1.2,0,.6,1.4,pick(BC),14,1);if(f.rt>4.5){f.o.visible=false;q.fl.splice(i,1)}}continue}")
r("gfling(q,['lh','lg'],c,[-2.6,2.5],.9);","q.o.lg.matrix.copy(q.o.lh.matrix);q.o.lg.matrixWorldNeedsUpdate=true;gfling(q,['lh','lg'],c,[1.4,1.2],.9);")
r("if(p==3){const c=q.o.gf.","if(p==4&&G.gd.k=='typh'){const c=q.o.rh.localToWorld(q.w.r.d.clone());q.o.rg.matrix.copy(q.o.rh.matrix);q.o.rg.matrixWorldNeedsUpdate=true;gfling(q,['rh','rg'],c,[-1.4,1.2],.9);gblood(c.x,c.y,c.z,260,12)}\n   if(p==3){const c=q.o.gf.")
# ---------- νέο μενού και κοινή εμφάνιση
import re as _re
def sub(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
_I={'bone':'M6.2 3.2a2.7 2.7 0 0 1 3 3.7l7.9 7.9a2.7 2.7 0 1 1 1.900 4.200 2.700 2.700 0 1 1-4.200-1.900L6.900 9.200a2.700 2.700 0 1 1-1.900-4.200 2.700 2.700 0 0 1 1.200-1.800z','skull':'M12 2.500c-5 0-8.500 3.500-8.500 8 0 3 1.500 5 3.500 6.200V20h2.500v-2h1.500v2h2v-2h1.500v2H17v-3.300c2-1.200 3.500-3.200 3.500-6.200 0-4.500-3.500-8-8.500-8zM8.500 13a2 2 0 1 1 0-4 2 2 0 0 1 0 4zm7 0a2 2 0 1 1 0-4 2 2 0 0 1 0 4z','gear':'M10.300 2h3.400l.5 2.600 1.700.8 2.300-1.500 2.400 2.400-1.500 2.300.8 1.700 2.600.5v3.400l-2.600.5-.8 1.700 1.500 2.300-2.400 2.400-2.300-1.500-1.700.8-.5 2.600h-3.400l-.5-2.600-1.700-.8-2.300 1.500-2.400-2.400 1.500-2.300-.8-1.700L1.500 14.200v-3.400l2.600-.5.8-1.700-1.500-2.300 2.400-2.400 2.300 1.500 1.700-.8zM12 8.800a3.700 3.700 0 1 0 0 7.400 3.700 3.700 0 0 0 0-7.400z','back':'M15.500 3.500 7 12l8.500 8.500 2-2L11 12l6.500-6.500z','next':'M8.500 3.500 17 12l-8.500 8.500-2-2L13 12 6.500 5.500z','paw':'M12 11c3 0 6 3.300 6 6.300 0 2-1.300 3.200-3 3.200-1.200 0-2-.6-3-.6s-1.800.6-3 .6c-1.700 0-3-1.200-3-3.200C6 14.300 9 11 12 11zM4.300 8.500c1.200 0 2.200 1.300 2.200 2.800S5.500 14 4.300 14 2 12.800 2 11.300s1-2.800 2.300-2.800zm15.400 0c1.300 0 2.300 1.300 2.300 2.800S21 14 19.700 14s-2.200-1.200-2.200-2.700 1-2.800 2.200-2.800zM8.800 3.500c1.300 0 2.300 1.400 2.300 3s-1 3-2.300 3-2.300-1.300-2.300-3 1-3 2.300-3zm6.400 0c1.300 0 2.300 1.400 2.300 3s-1 3-2.300 3-2.300-1.300-2.300-3 1-3 2.300-3z','tree':'M10 2h4v5h-1v3h5v4h1v5h-5v-5h2v-2H8v2h2v5H5v-5h1v-4h5V7h-1z','lair':'M2 21V13C2 7 6.500 3 12 3s10 4 10 10v8h-5v-6c0-3-2-5-5-5s-5 2-5 5v6z','list':'M5 2h14v20l-3.500-2L12 22l-3.500-2L5 22zM8 7v2h8V7zm0 4.500v2h8v-2z','map':'M9 3 2 5.500v16L9 19l6 2.500 7-2.500V3l-7 2.500zm0 2.500 6 2.400v11L9 16.500z','gate':'M12 2C7 2 4 5.500 4 10v12h2.500v-6H9v6h2v-6h2v6h2v-6h2.500v6H20V10c0-4.500-3-8-8-8zM9 13.500H6.500V10c0-1.600.8-3 2.500-4zm4 0h-2V5h2zm4.500 0H15V6c1.700 1 2.500 2.400 2.500 4z','book':'M3 4c3.500-.8 6.500-.3 9 1.500C14.500 3.700 17.500 3.200 21 4v15c-3.500-.8-6.500-.3-9 1.500C9.500 18.700 6.500 18.200 3 19zm8 3.600C9.300 6.500 7.300 6 5 6.200v10.600c2.200-.1 4.200.3 6 1.200zm2 10.400c1.800-.9 3.800-1.300 6-1.200V6.200c-2.300-.2-4.300.3-6 1.400z','info':'M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm-1.300 4.500h2.600v2.600h-2.600zm0 4.300h2.600V18h-2.600z','lock':'M7 10V8a5 5 0 0 1 10 0v2h1.500v11h-13V10zm2.400 0h5.200V8a2.600 2.600 0 0 0-5.200 0z','pause':'M6 4h4.500v16H6zm7.500 0H18v16h-4.500z'}
ic=lambda k:f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="{_I[k]}"/></svg>'
hd=lambda bid,t,x='':f'<div class="hd"><button class="bk" id="{bid}" aria-label="Πίσω">{ic("back")}</button>{t}{x}</div>'
sub('<div class="scr on" id="menu">','<div class="scr" id="nest">',f'''<div class="scr on" id="menu">
 <div class="tb"><h1>Εγώ είμαι το τέρας</h1><span class="cur" id="mb"></span><button id="setb" aria-label="Ρυθμίσεις">{ic('gear')}</button></div>
 <button id="updm" hidden></button>
 <div id="stg"><button id="prv" aria-label="Προηγούμενο τέρας">{ic('back')}</button><button id="nxt" aria-label="Επόμενο τέρας">{ic('next')}</button></div>
 <div class="dk"><button id="mythb"><span id="mland"></span>{ic('info')}</button><div id="lvl"></div><button id="stb"></button>
 <button class="pl m" id="wmob"></button><div class="pr"><button class="pl" id="start"></button><button class="pl" id="stob"></button></div><button id="tyb"></button>
 <div class="nv"><button id="monb">{ic('paw')}<span>Τέρατα</span></button><button id="lvb">{ic('tree')}<span>Ικανότητες</span><em></em></button><button id="nestb">{ic('lair')}<span>Φωλιά</span></button><button id="missb">{ic('list')}<span>Αποστολές</span></button></div></div>
 <button id="vilb" hidden style="display:none"></button>
</div>
<div class="scr p" id="ros">{hd('rox','<h2>Τέρατα</h2>','<b class="cn" id="roc"></b>')}<div id="mons"></div></div>
<div class="scr p" id="sett">{hd('sex','<h2>Ρυθμίσεις</h2>')}<div class="bd"><button class="tg" data-t="snd">Ήχος<i></i></button><button class="tg" data-t="voi">Φωνές<i></i></button><button class="tg" data-t="gore">Αίμα<i></i></button><button id="lang">English</button><button class="tg" id="tutb">Μάθημα από την αρχή{ic('next')}</button>
 <p id="how"></p></div></div>
''')
r('<div class="scr" id="nest"><div class="paper lair"><div class="lh"><h2>Η φωλιά σου</h2><b id="nb"></b></div><div id="nl"></div><button class="go" id="nx">Πίσω</button></div></div>',f'<div class="scr p" id="nest">{hd("nx","<h2>Η φωλιά σου</h2>",chr(60)+"span class=cur id=nb></span>")}<div class="bd" id="nl"></div></div>')
r('<div class="scr" id="tree"><div class="in"><div class="th"><div class="lh"><h2 id="trn"></h2><b id="trp"></b></div><div id="tabs"></div></div><div id="trl"></div><div class="two"><button class="go" id="trx">Πίσω</button><button class="go alt" id="trr">Από την αρχή</button></div></div></div>',f'<div class="scr p" id="tree">{hd("trx",chr(60)+"h2 id=trn></h2>",chr(60)+"b class=cn id=trp></b>")}<div class="tbs" id="tabs"></div><div class="bd"><div id="trl"></div><button id="trr" class="gh">Πάρε πίσω τους πόντους</button></div></div>')
r('<div class="scr" id="miss"><div class="paper"><div class="lh"><h2>Αποστολές</h2><b id="msb"></b></div><div id="msl"></div><button class="go" id="msx" style="color:#fff;margin-top:14px">Πίσω</button></div></div>',f'<div class="scr p" id="miss">{hd("msx","<h2>Αποστολές</h2>",chr(60)+"span class=cur id=msb></span>")}<div class="bd" id="msl"></div></div>')
r('<div class="scr" id="myth"><div class="paper"><h2 id="myn"></h2><p id="myt"></p><div id="mys"></div><button class="go" id="myx" style="color:#fff">Πίσω</button></div></div>',f'<div class="scr p" id="myth">{hd("myx",chr(60)+"h2 id=myn></h2>")}<div class="bd"><div id="myi"></div><p id="mdesc"></p><div id="mya"></div><h3>Ο μύθος</h3><p id="myt"></p><h3>Στην οργή</h3><div id="mys"></div></div></div>')
r('<div class="scr" id="story"><div class="paper"><div class="lh"><h2 id="syn"></h2><b id="syc"></b></div><div id="syl"></div><button class="go" id="syx" style="color:#fff;margin-top:14px">Πίσω</button></div></div>',f'<div class="scr p" id="story">{hd("syx",chr(60)+"h2 id=syn></h2>",chr(60)+"b class=cn id=syc></b>")}<div class="bd" id="syl"></div></div>')
r('<div class="scr" id="dung"><div class="paper lair"><div class="lh"><h2>Μπουντρούμια</h2><b id="dgc"></b></div><p>Εδώ έρχονται εκείνοι σε σένα: 8 παρέες, η μία πιο δυνατή από την άλλη. Κάθε μπουντρούμι κρατάει φυλακισμένα τέρατα.</p>',f'<div class="scr p" id="dung">{hd("dgx","<h2>Μπουντρούμια</h2>",chr(60)+"b class=cn id=dgc></b>")}<div class="bd">')
r('<div id="dgl"></div><button class="go" id="dgx">Πίσω</button></div></div>','<div id="dgl"></div></div></div>')
r('<div id="wmt"><button id="wmx">Πίσω</button><b id="wmk"></b></div>',f'<div id="wmt" class="hd"><button class="bk" id="wmx" aria-label="Πίσω">{ic("back")}</button><h2>Χάρτης</h2><b class="cn" id="wmk"></b></div>')
r('<button id="pz">Παύση</button>',f'<button id="pz" aria-label="Παύση">{ic("pause")}</button>')
r("'wmap','dung','star'])$(k)","'wmap','dung','star','ros','sett'])$(k)")
# κώδικας
r("const show=id=>",f"const I_={{{','.join(k+':'+chr(39)+ic(k)+chr(39) for k in('bone','skull','lock','map','gate','book'))}}},cur=()=>`<span aria-label=\"${{bones(sv.bones)}}\">${{I_.bone}}${{sv.bones}}</span><span aria-label=\"${{skN(sv.sk||0)}}\">${{I_.skull}}${{sv.sk||0}}</span>`;\nconst show=id=>")
r("$('nb').innerHTML=bones(sv.bones)+'<br>'+skN(sv.sk||0);","$('nb').innerHTML=cur();")
r("$('msb').textContent=bones(sv.bones);","$('msb').innerHTML=cur();")
r(">${p||'Τέλειο'}${q?`<small>${skN(q)}</small>`:''}</button>",">${p?I_.bone+p:'Τέλειο'}${q?`<small>${I_.skull}${q}</small>`:''}</button>")
r(">${fp||'Γέμισε'}</button>",">${fp?I_.bone+fp:'Γέμισε'}</button>")
r("""let h=`<h3>Τάισμα</h3><div class="nu">""","""let h=`<div class="nu"><i class="po" data-p="${fk}"></i>""")
r("<br>Ανεβαίνει ένα επίπεδο</span>","<br>Τάισμα: ανεβαίνει ένα επίπεδο</span>")
r(" needR(()=>$('nl')"," pors($('nl'));needR(()=>$('nl')")
r("h+=`<h2 style=\"margin-top:18px\">Επιτεύγματα ${dn}/${A_.length}</h2>`","h+=`<h3>Επιτεύγματα <small>${dn} από ${A_.length}</small></h3>`")
r("show('myth')};$('myx').onclick","const M=MON[look];$('mdesc').innerHTML=M.d+' '+(M.p||'')+(sv.own[look]?'':` <b class=\"rg\">Το ελευθερώνεις εδώ: ${dgWhere(look)}.</b>`);$('myi').innerHTML=`<i class=\"po\" data-p=\"${look}\"></i><span><b>${M.land}</b>${starOf(look)?`<i class=\"srs\">${'★'.repeat(starOf(look))}</i>`:''}${sv.own[look]?'Επίπεδο '+lvOf((sv.xp||{})[look]||0):'Φυλακισμένο'}</span>`;pors($('myi'));$('mya').innerHTML=AK.map(a=>`<span style=\"--c:var(--${a})\"><svg viewBox=\"0 0 24 24\">${IC[M.at[a].ic]||''}</svg>${M.at[a].n}</span>`).join('');show('myth')};$('myx').onclick")
r("$('dgn').innerHTML=MON[k].n","$('dgn').innerHTML='<i class=\"po\" data-p=\"'+k+'\"></i><b>'+MON[k].n")
r("':'')+'<small>Επίπεδο '+lvOf((sv.xp||{})[k]||0)+'</small>';\n const mv=s=>()=>{look=sv.mon=own","':'')+'</b><small>Επίπεδο '+lvOf((sv.xp||{})[k]||0)+'</small>';pors($('dgn'));\n const mv=s=>()=>{look=sv.mon=own")
r("<div class=\"two\"><p>Κοστίζει <b>${bones(SRB[S])}</b> και <b>${skN(n)}</b>. Έχεις ${sv.bones} και ${skN(sv.sk||0)}.</p><button class=\"go\" id=\"srx\">Πίσω</button><button","<div class=\"two\"><p>Κοστίζει <b>${bones(SRB[S])}</b> και <b>${skN(n)}</b>. Έχεις ${sv.bones} και ${skN(sv.sk||0)}.</p><button class=\"gh\" id=\"srx\">Πίσω</button><button")
r("""<span>${MON[k].n}${starOf(k)?' <i class="srs">'+'★'.repeat(starOf(k))+'</i>':''}<small>Επίπεδο ${lv}</small></span>""","""<span><i class="po" data-p="${k}"></i><b>${MON[k].n}${starOf(k)?' <i class="srs">'+'★'.repeat(starOf(k))+'</i>':''}</b><small>Επίπεδο ${lv}</small></span>""")
r("const mv=s=>()=>{sv.mon=look=own[(own","pors($('wmc'));const mv=s=>()=>{sv.mon=look=own[(own")
i=s.index("function menu(){stP=null;");j=s.index("let lrQ=null;",i)
s=s[:i]+"""const MV={};
function menu(){stP=null;show('menu');const k=look,M=MON[k],own=sv.own[k],S=starOf(k),x=(sv.xp||{})[k]||0,l=lvOf(x),p=ptsOf(k),d=(sv.sy||{})[k]||0,wr=Object.keys(sv.wr||{}).length;A=M.at;setMon(k);missions();
 const pl=(e,i,t,u)=>{$(e).innerHTML=`${I_[i]}<span><b>${t}</b><small>${u}</small></span>`};
 $('mb').innerHTML=cur();$('mland').innerHTML=`<b>${M.n}</b>${S?' <i class="srs">'+'★'.repeat(S)+'</i>':''}<small>${M.land}</small>`;
 $('lvl').innerHTML=own?`<span>Επίπεδο ${l}</span><u><i style="width:${l>19?100:(x-LVX[l-1])/(LVX[l]-LVX[l-1])*100}%"></i></u>`:`${I_.lock}<span>Το ελευθερώνεις εδώ: <b>${dgWhere(k)}</b></span>`;$('lvl').className=own?'':'lk';
 {const e=$('stb'),q=own&&S<5&&l>19;e.style.display=q?'':'none';e.innerHTML=q?`<b>${'★'.repeat(S+1)}</b> Μεταμόρφωση`:''}
 pl('wmob','map','Χάρτης του κόσμου',wr?'Εξέγερση! Σε περιμένουν':Math.min(28,sv.wm||0)+' από 28 κατακτήσεις');$('wmob').classList.toggle('al',wr>0);pl('start','gate','Μπουντρούμια',Object.keys(sv.dc||{}).length+' από 9');pl('stob','book','Ιστορία',d+' από 5');
 {const n=godsN(),e=$('tyb');e.style.display=n?'':'none';e.className=n>8?'rd':'';e.innerHTML=n>8?(sv.ty?'Ο Τυφώνας <span>'+Object.keys(sv.ty).length+' από 24</span>':'Ο Τυφώνας ξύπνησε'):'Κάτι ξυπνάει κάτω από το βουνό <span>'+n+' από 9 θεούς</span>'}
 for(const e of['start','stob','tyb','lvb'])$(e).style.opacity=own?1:.4;{const e=$('lvb').querySelector('em');e.textContent=p;e.hidden=!own||p<1}
 const O=Object.keys(MON).filter(q=>sv.own[q]);$('prv').hidden=$('nxt').hidden=own&&O.length<2;$('roc').textContent=O.length+' από '+Object.keys(MON).length;
 $('mons').innerHTML=Object.keys(MON).map(q=>{const o=sv.own[q],t=starOf(q);return`<button data-m="${q}" class="${q==k?'on':''} ${o?'':'lk'}" aria-label="${MON[q].n}${o?'':', φυλακισμένο'}"><i class="po" data-p="${q}"></i>${o?`<em>${lvOf((sv.xp||{})[q]||0)}</em>`:I_.lock}${t?`<s>${'★'.repeat(t)}</s>`:''}<b class="${MON[q].n.length>11&&!MON[q].n.includes(' ')?'ln':''}">${MON[q].n.replace(/^Το /,'')}</b></button>`}).join('');
 $('mons').querySelectorAll('button').forEach(b=>b.onclick=()=>{look=b.dataset.m;if(sv.own[look]){sv.mon=look;save()}menu()})}
let porQ=null;function pors(e){const f=()=>e.querySelectorAll('i[data-p]').forEach(i=>{i.style.backgroundImage=`url(${PORI[i.dataset.p]})`});if(window.PORI)return f();if(porQ)return porQ.push(f);porQ=[f];const c=document.createElement('script');c.src='art/por.js';c.onload=()=>{const L=porQ;porQ=null;L.forEach(f=>f())};c.onerror=()=>{porQ=null};document.head.append(c)}
const mvM=s=>{const O=Object.keys(MON).filter(q=>sv.own[q]),i=O.indexOf(look);look=sv.mon=O[i<0?0:(i+s+O.length)%O.length];save();menu()};$('prv').onclick=()=>mvM(-1);$('nxt').onclick=()=>mvM(1);
{let x0=null,id=0;const g=$('stg');g.addEventListener('pointerdown',e=>{if(e.target==g){x0=e.clientX;id=e.pointerId}});addEventListener('pointerup',e=>{if(x0==null||e.pointerId!=id)return;const d=e.clientX-x0;x0=null;if(Math.abs(d)>45)mvM(d<0?1:-1)});addEventListener('pointercancel',()=>{x0=null})}
$('monb').onclick=()=>{show('ros');pors($('mons'))};$('rox').onclick=()=>menu();
const setD=()=>document.querySelectorAll('#sett [data-t]').forEach(b=>{const v={snd:!mute,voi:!!sv.vo,gore:!!sv.gore}[b.dataset.t];b.classList.toggle('on',v);b.setAttribute('aria-pressed',v)});document.querySelectorAll('#sett [data-t]').forEach(b=>b.onclick=()=>{$(b.dataset.t).click();setD()});$('setb').onclick=()=>{setD();show('sett')};$('sex').onclick=()=>menu();
"""+s[j:]
# κάμερα: το τέρας χωράει ολόκληρο στον ελεύθερο χώρο
i=s.index("if(menu){const k=POR?1:.8;");j=s.index("return}",i)+7
s=s[:i]+"""if(menu){const st=$('star').classList.contains('on'),e=$('stg').getBoundingClientRect(),R_=st?{l:0,t:10,w:VW,h:VH*.4-10}:e.height>9?{l:e.left,t:e.top,w:e.width,h:e.height}:null;if(R_)MV.r=R_;const q=MV.r||{l:0,t:60,w:VW,h:VH*.45};
 if(mp&&mp.root&&(MV.n=(MV.n||0)+1)%12==1){const b=new THREE.Box3().setFromObject(mp.root),y1=Math.min(5.4,b.max.y);if(isFinite(y1)&&y1>.5)MV.m=[y1,Math.min(4.3,b.max.x-b.min.x),Math.min(3,Math.max(0,b.max.z+4.4))]}
 const m=MV.m||[3.3,3.4,1],o=MV.s=MV.s||[...m],w=Math.min(1,dt*7);if(MV.k!=curM){MV.k=curM;MV.n=0;MV.j=3}if(MV.j>0){MV.j--;o[0]=m[0];o[1]=m[1];o[2]=m[2]}o[0]+=(m[0]-o[0])*w;o[1]+=(m[1]-o[1])*w;o[2]+=(m[2]-o[2])*w;const H=fit.h*1.539,D=H*Math.max(o[0]*1.17/q.h,o[1]*.86/q.w)+o[2]*.75,cy=o[0]*.54;
 cam.setViewOffset(VW,fit.h,VW/2-(q.l+q.w/2),fit.h/2-(q.t+q.h/2),VW,VH);cam.updateProjectionMatrix();camT.set(0,cy,-4.4);cam.position.set(D*.07,cy+D*.1,-4.4+D);cam.lookAt(camT);camP.copy(cam.position);return}"""+s[j:]
r('#nx,#dgx,#syx,#msx,#myx{position:sticky;bottom:10px;z-index:3;color:#fff;box-shadow:0 0 0 10px #efe3c4,0 24px 0 10px #efe3c4,0 -14px 14px 4px #efe3c4}','')
CSS=open('gui.css').read()
_i=s.rindex('</style>\n<div class="scr on"');s=s[:_i]+CSS+s[_i:]
