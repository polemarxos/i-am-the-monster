# ένατο στάδιο: η ιστορία κάθε τέρατος, πέντε κεφάλαια από τον μύθο του
import json
SY=json.load(open('story.json'))
r("const CNAMES=","const STORY="+json.dumps(SY,ensure_ascii=False,separators=(',',':'))+""";
// στόχοι: k όλοι κάτω, b ο αρχηγός, n κανείς δεν φεύγει, xN εκτελέσεις, pN σπασίματα, tN άντεξε, qN μέσα σε N δευτ., aΘΕΣΗN με αυτή την επίθεση
function goal(t){const[g,w]=t.split(' '),k=g[0],q={k,n:+(g.match(/\\d+/)||[0])[0],w:w?w.slice(2):'',c:0};if(k=='a')q.a=g.match(/[a-z]+/)[0].slice(1);return q}
function gText(q,mon){const A_=MON[mon].at;return{k:'Μην αφήσεις κανέναν όρθιο',b:'Φάε τον αρχηγό τους',n:'Να μην ξεφύγει πάνω από ένας',x:'Κάνε '+q.n+' εκτελέσεις',p:'Σπάσε '+q.n+' πράγματα',t:'Άντεξε '+q.n+' δευτερόλεπτα',q:'Τελείωσέ τους σε '+q.n+' δευτερόλεπτα',a:q.a?'Φάε '+q.n+' με: '+A_[q.a].n:''}[q.k]}
function story(mon,i){fresh(mon,0);const S=STORY[mon][i];G.st_=Object.assign(goal(S[3]),{i});G.rank=0;G.wave=[0,1,2,4,5][i];AK.forEach(a=>G.know[a]=0);G.next={list:S[2].map(c=>c=='X'?MYB[mon]||'boss':c),gear:{},ri:-1};if(!i)G.next.list.push('arc','war');if(i>1)S[2].forEach((c,j)=>{if(j%3==1&&['war','arc','hun'].includes(c))G.next.gear[j]=AK[(i+j)%4]});wave()}
function stEnd(w){G.on=false;G.win=w;ev('sto',{w})}
function stStep(){const q=G.st_;if(q.k=='t'&&G.wt>=q.n)return stEnd(true);if(q.k=='q'&&G.wt>q.n)return stEnd(false);if(q.k=='n'&&G.esc>1)return stEnd(false);if((q.k=='x'||q.k=='a'||q.k=='p')&&q.c>=q.n&&!q.ok){q.ok=1;ev('stok')}
 if(!live().length&&'xap'.includes(q.k)&&q.c<q.n&&(q.rf=q.rf||0)<3){q.rf++;for(const c of['war','war','arc'])G.H.push(Object.assign(mkh(c),{x:0,z:-Z-1.2,wait:.3+R(),raised:0}));ev('more');return}
 if(!live().length)stEnd(!('xap'.includes(q.k)&&q.c<q.n))}
const CNAMES=""")
r("const n=G.wave,hm=HOME[G.mon],r=","const n=G.wave,hm=HOME[G.mon],r=G.st_?hm:")
r("if(G.wxf)G.wx=G.wxf;","if(G.st_)G.wx=G.st_.w;if(G.wxf)G.wx=G.wxf;")
r(" if(G.on&&G.vil)vstep(dt);"," if(G.on&&G.st_)stStep();else if(G.on&&G.vil)vstep(dt);")
r("const a=h.exec?'claw':h.la;","const a=h.exec?'claw':h.la;if(G.st_){const z=G.st_;if(z.k=='x'&&h.exec||z.k=='a'&&a==z.a&&!h.exec||z.k=='a'&&z.a=='claw'&&h.exec)z.c++}")
r("b.dead=true;st('brk');ev('brk',{b});","b.dead=true;st('brk');if(G.st_&&G.st_.k=='p')G.st_.c++;ev('brk',{b});")
r("function vow(h){if(G.vil)return;","function vow(h){if(G.vil||G.st_)return;")
r("function bankV(){","""function bankS(){if(G.banked)return;G.banked=true;const o=G.mon,i=G.st_.i;sv.sy=sv.sy||{};const d=sv.sy[o]||0,nw=G.win&&i==d;if(nw){sv.sy[o]=i+1;G.bones+=30+25*i;st('sy');if(i==4){G.bones+=100;st('syf')}}sv.xp=sv.xp||{};const x=sv.xp[o]||0,g=Math.round(G.tot*3+(nw?50+30*i:G.win?10:0));G.lv0=lvOf(x);sv.xp[o]=Math.min(LVX[19],x+g);G.lv1=lvOf(sv.xp[o]);G.nw=nw;const b=Math.round(G.bones);sv.bones+=b;return b}
function bankV(){""")
r("['xp','tr','sm',","['xp','tr','sm','sy',")
r("cas:[['Πολιορκία του ενός'","sy:[['Μια φορά κι έναν καιρό','Τελείωσε ένα κεφάλαιο',1,30],['Παραμυθάς','Τελείωσε 40 κεφάλαια',40,300]],syf:[['Ο μύθος όπως έγινε','Τελείωσε την ιστορία ενός τέρατος',1,120],['Όλοι οι μύθοι ανάποδα','Τελείωσε και τις 24 ιστορίες',24,1500]],cas:[['Πολιορκία του ενός'")
# ---------- σελίδα
r('<div class="scr" id="pause">','<div class="scr" id="story"><div class="paper"><div class="lh"><h2 id="syn"></h2><b id="syc"></b></div><div id="syl"></div><button class="go" id="syx" style="color:#fff;margin-top:14px">Πίσω</button></div></div>\n<div class="scr" id="pause">')
r('<button class="go vb" id="vilb">','<button class="go sb" id="stob">Ιστορία</button><button class="go vb" id="vilb">')
r("</style>","#menu .two{grid-template-columns:1fr 1fr}#menu .two .go{min-height:48px;padding-top:9px;padding-bottom:9px}#menu .two .sb{background:#5b3f86;color:#fff}#menu .two .go span{font-size:15px;font-weight:600}.ch{border-top:1px solid #0003;padding:11px 0;display:grid;grid-template-columns:1fr auto;gap:4px 12px;align-items:center;font:400 15px 'Sofia Sans',sans-serif}.ch h3{margin:0;font:900 21px 'Sofia Sans Extra Condensed',sans-serif}.ch p{margin:0;grid-column:1/3;line-height:1.35}.ch em{font-style:normal;font-weight:800;color:#a01c1c}.ch button{min-height:44px;padding:0 16px;border:0;border-radius:7px;background:var(--red);color:#fff;font:800 16px 'Sofia Sans',sans-serif}.ch button.re{background:#2c2238}.ch.lk{opacity:.45}\n</style>")
r("function beginV(){","""function beginS(i){show();clean();gm=0;look=sv.mon;setMon(sv.mon);const S=STORY[sv.mon][i];if(S[2].includes('X')){needH(MYB[sv.mon]||'boss');needV(MYB[sv.mon]||'boss')}story(sv.mon,i);bts();inp.b=null;inp.q=null;for(const b of bubs)b.d.remove();bubs=[]}
function stories(){const k=look,d=(sv.sy||{})[k]||0;$('syn').textContent=MON[k].n;$('syc').textContent=d+' από 5';
 $('syl').innerHTML=STORY[k].map((S,i)=>`<div class="ch ${i>d?'lk':''}"><h3>${i+1}. ${S[0]}</h3>${i<=d?`<button data-i="${i}" class="${i<d?'re':''}">${i<d?'Ξανά':'Παίξε'}</button><p>${S[1]}</p><p><em>${gText(goal(S[3]),k)}.</em> ${i<d?'':bones(30+25*i+(i==4?100:0))}</p>`:'<span></span>'}</div>`).join('');show('story');$('syl').querySelectorAll('button').forEach(b=>b.onclick=()=>{sv.mon=k;try{ac=ac||new(window.AudioContext||webkitAudioContext);ac.resume();initS();loadR(sv.mon)}catch(e){}beginS(+b.dataset.i)})}
function overS(){const b=bankS(),q=G.st_,S=STORY[G.mon][q.i],w=G.win;save();
 $('pap').innerHTML=`<header>${MON[G.mon].n}</header><h2>${w?(q.i==4?'Τέλος της ιστορίας':'Τέλος κεφαλαίου'):'Δεν έγινε έτσι'}</h2><p><b>${q.i+1}. ${S[0]}.</b> ${w?(q.i==4?'Αλλιώς τα γράφουν τα βιβλία. Εσύ ήσουν εκεί.':'Το επόμενο κεφάλαιο άνοιξε.'):'Ο στόχος ήταν: '+gText(q,G.mon)+'. Πάμε πάλι από την αρχή του κεφαλαίου.'}</p>
 <p style="font-size:20px"><b>+${bones(b)}</b> για τη φωλιά. Έχεις ${sv.bones}.</p>${G.lv1>G.lv0?`<p><b>Επίπεδο ${G.lv1}!</b> Έχεις ${ptsOf(G.mon)==1?'έναν πόντο':ptsOf(G.mon)+' πόντους'} για ικανότητες.</p>`:''}
 <div class="pick">${w&&q.i==4?'':`<button class="go" id="ov1" style="text-align:center;background:var(--red)">${w?'Επόμενο κεφάλαιο':'Πάλι'}</button>`}<button id="ov2"><b>Πίσω στις ιστορίες</b><span>${MON[G.mon].n}</span></button></div>`;
 show('news');const at=performance.now(),ok=f=>()=>{if(performance.now()-at>350)f()};if($('ov1'))$('ov1').onclick=ok(()=>beginS(w?q.i+1:q.i));$('ov2').onclick=ok(()=>{look=G.mon;menu();stories()})}
function beginV(){""")
r("if(G.vil)return overV();","if(G.vil)return overV();if(G.st_)return overS();")
r("$('vilb').onclick=()=>{","$('syx').onclick=()=>menu();$('stob').onclick=()=>{if(!sv.own[look])return toast('Ξύπνα πρώτα αυτό το τέρας');stories()};$('vilb').onclick=()=>{")
r("$('vilb').innerHTML=isC","$('stob').innerHTML='Ιστορία <span>'+((sv.sy||{})[k]||0)+'/5</span>';$('stob').style.opacity=own?1:.5;$('how').hidden=sv.runs>2;$('vilb').innerHTML=isC")
r(" case'wx':"," case'sto':msg(e.w?'Τα κατάφερες!':'Δεν έγινε έτσι',1700);if(e.w){sfx('roar',1,1);slm=1}setTimeout(over,e.w?1900:1500);break;\n case'more':msg('Έρχονται κι άλλοι!',1100);break;\n case'stok':msg('Ο στόχος έγινε!',1300);snd(500,900,.3,.14,'triangle');break;\n case'wx':")
r("'Παρέα '+Math.min(8,G.wave+1)+'/8';","G.st_?'Κεφάλαιο '+(G.st_.i+1):'Παρέα '+Math.min(8,G.wave+1)+'/8';")
r("$('obs').textContent=G.on&&G.vil?","$('obs').textContent=G.on&&G.st_&&!fl?({x:'Εκτελέσεις ',p:'Σπασμένα ',a:G.st_.a?A[G.st_.a].n+' ':''}[G.st_.k]!==undefined?{x:'Εκτελέσεις ',p:'Σπασμένα ',a:G.st_.a?A[G.st_.a].n+' ':''}[G.st_.k]+G.st_.c+'/'+G.st_.n:'tq'.includes(G.st_.k)?Math.max(0,Math.ceil(G.st_.n-G.wt))+' δευτ.':L.length==1?'Μένει 1':'Μένουν '+L.length):G.on&&G.vil?")
r("(e.nr?ROOMS[G.room].n:","(G.st_?STORY[G.mon][G.st_.i][0]:e.nr?ROOMS[G.room].n:")
r("{2:'Ο Σερ Καλπάκης!',","G.st_?STORY[G.mon][G.st_.i][0]:{2:'Ο Σερ Καλπάκης!',")
r("'myth','miss','tree'])","'myth','miss','tree','story'])")
# κύλιση: τα κουμπιά έκοβαν το σύρσιμο, και τα κάτω κουμπιά στο δέντρο μένουν πάντα στην οθόνη
r("</style>",".scr button{touch-action:pan-y}#mons,#mons button{touch-action:pan-x pan-y!important}#tree{padding-bottom:0}#tree .in{padding-bottom:0}#tree .two{position:sticky;bottom:0;z-index:2;background:#0d0911;margin-top:12px;padding:10px 0 14px}\n</style>")
