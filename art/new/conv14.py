# δέκατο τρίτο στάδιο: μπουντρούμια, πόλεις, τέρατα που ελευθερώνεις, δυσκολία που ανεβαίνει σε κάθε βήμα
import json as _j
_k=_j.load(open('xk.json'))
# ---- κανόνες
r("function map_(n,mon){","""// [όνομα, κανόνας, αίθουσα, καιρός, ενισχύσεις, αρχηγοί, τέρατα (το πρώτο με τη νίκη, το δεύτερο στην 5η παρέα)]
const DG=[['Το μπουντρούμι σου','Εδώ ξέρεις κάθε γωνιά. Κανένα κόλπο, μόνο εσύ και αυτοί.',0,'',['war'],['boss'],['golem']],
['Η κρύπτη','Τα κεριά σβήνουν. Τρομάζουν πιο εύκολα, αλλά φέρνουν μάγους.',1,'dar',['mag'],['her'],['cerb']],
['Το στοιχειωμένο δάσος','Ομίχλη. Κυνηγοί με δίχτυα σε ψάχνουν μέσα στα δέντρα.',5,'fog',['hun'],['iva'],['hydra','baba']],
['Ο τάφος','Αμμοθύελλα. Θέλουν να ανατινάξουν την πόρτα, με σένα μέσα.',6,'san',['kam'],['stn'],['mant']],
['Ο λαβύρινθος','Κάθε φυγάς μετράει για δύο. Μη βρει κανείς την έξοδο.',7,'',['thf','war'],['the'],['mino']],
['Το πλοίο φάντασμα','Κεραυνοί στο κατάστρωμα. Χτυπάνε όποιον βρουν, κι εσένα.',4,'sto',['thf','bar'],['ody'],['skyl','krak']],
['Η σπηλιά της λάβας','Ανάμεσα στις παρέες γιατρεύεσαι μισό.',2,'',['kam','mag'],['hei'],['groot']],
['Το παγωμένο πέρασμα','Χιονοθύελλα, και ιππότες σε κάθε δεύτερη παρέα.',3,'sno',['hun','heal'],['vid'],['fenr']],
['Το ιερό','Από την τρίτη παρέα έρχεται ένας ήρωας των μύθων σε κάθε παρέα.',8,'rai_',['mag','hun','war'],['rai','mom'],['oni','joro']]],
DK="""+_j.dumps(_k['dk'])+""",XK="""+_j.dumps(_k['xk'])+""",dgOpen=d=>!d||(sv.wm||0)>=3*d+3,dgLv=d=>d?2*d+2:1,
// ποιον ελευθερώνει κάθε μάχη του χάρτη
WMM={2:'kali',5:'harp',8:'chup',11:'ammit',13:'cycl',14:'nemea',17:'talos',20:'medu',22:'yeti',23:'kram',26:'nian'},
whereM=k=>{for(let d=0;d<9;d++)if(DG[d][6].includes(k))return[0,d];for(const n in WMM)if(WMM[n]==k)return[1,+n]},
// ό,τι ελευθερώνεις έρχεται ήδη μεγαλωμένο, στο επίπεδο του τόπου
free_=(k,l)=>{if(sv.own[k])return;sv.own[k]=1;sv.xp=sv.xp||{};sv.xp[k]=Math.max(sv.xp[k]||0,LVX[clamp(l-1,0,19)]);(G.fr=G.fr||[]).push(k);st('free')},
dgList=(d,n)=>{const D=DG[d],e=D[4];if(n==7)return[...D[5],...(d>3?['kni']:[]),...WAVES[7].slice(1)];let k=0;const L=WAVES[n].map((c,i)=>c=='war'&&d&&i%2?e[k++%e.length]:c);if(d>2&&n>1)L.push(e[n%e.length]);if(d>5&&n>3)L.push('war');if(d==7&&n%2&&!L.includes('kni'))L.unshift('kni');if(d==8&&n>1&&n<7)L.unshift(ALLB[R()*ALLB.length|0]);return L},
xk=()=>G.xk||0;
// πόλεις: τείχη, αγορά, παλάτι. Η ζωή δεν γεμίζει ανάμεσα
const CSN=['τα τείχη','η αγορά','το παλάτι'],CHAMP=['bru','ody','zho'];
function city_(q){const o=G.vil,V=G.vil={lv:o.lv,par:o.par||0,nx:q?5:7,bell:q==1?12:99,cas:q==1?0:1,city:q,ci:o.ci,nm:o.nm,wall:!q};G.room=q==1?VR:10;PIL=[];G.H=[];G.Z=[];G.P=[];G.S=[];G.Q=[];const m=G.m;m.x=0;m.z=q==1?6.4:7;m.act=null;m.sup=null;m.stun=m.net=0;m.y=0;G.B=[];
 const f=(1+.045*(V.lv-1))*(VBF[G.mon]||2)*(1+.1*xk()),L=q==0?[['cto',-5,1.6,0,110,1.15],['cto',5,1.6,0,110,1.15],['cwa',-2.95,1.6,0,70,1.15],['cwa',2.95,1.6,0,70,1.15],['cga',0,1.6,0,110,1.25],['cto',-5,-5.8,0,110,1.15],['cto',5,-5.8,0,110,1.15],['cwa',-2.95,-5.8,0,70,1.15],['cwa',2.95,-5.8,0,70,1.15],['cga',0,-5.8,0,110,1.25]]:
 q==1?[['hal',0,-5.2,0,250,1.75],['hse',-4.9,-6,.25,105,1.35],['hsf',4.9,-5.9,-.2,105,1.35],['hsf',-5,-2.2,.4,105,1.35],['hse',5,-1.9,-.45,105,1.35],['hse',-5,1.7,.7,105,1.35],['hsf',5,2.1,-.6,105,1.35],['hsf',-4.8,5.6,1,105,1.35],['hse',4.8,6,-.9,105,1.35],['hse',-1.5,-.6,.15,105,1.35],['hsf',2,.2,-.2,105,1.35],['bel',-1.7,3.2,.3,85,.85]]:
 [['cto',-5,-.6,0,115,1.15],['cto',5,-.6,0,115,1.15],['cto',-5,-6.6,.4,115,1.15],['cto',5,-6.6,-.4,115,1.15],['cwa',-2.9,-3.4,0,75,1.15],['cwa',2.9,-3.4,0,75,1.15],['cga',0,-3.4,0,110,1.25],['cke',0,-7,0,330,1.9]];
 const rm=G.room;for(const[k,x,z,a,h,rd]of L)G.B.push({id:G.id++,r:rm,k,x,z,a,hp:h*f,max:h*f,rad:rd,cd:2+R()*2});
 for(const[k,x,z]of[['meat',3.3,4.6],['tnt',-2.4,q==1?-3.2:3.6],['pot',-3.4,q==1?4:4.2],['tnt',2.4,q==1?-3:-1],['meat',-1,q==1?-2.8:-.4]])G.B.push({id:G.id++,r:rm,k,x,z,a:R()*6});V.nb=L.length;
 if(q==1)for(let i=0;i<8;i++)put_(i%2?'vig':'vil',{x:(R()-.5)*6,z:-4+R()*7});else for(let i=0;i<4;i++)put_(i<2?'war':'arc',{x:-3+i*2,z:q?1.6:-1.5});if(q==2)put_(CHAMP[V.ci],{x:0,z:-1});
 G.on=true;ev('vil')}
function map_(n,mon){""")
r("if(G.vil&&W[0]!='f'&&W[0]!='b'){G.mp={n};G.vil.nm=W[1];G.rank=rb;","if(G.vil&&W[0]!='f'&&W[0]!='b'){G.mp={n};G.vil.nm=W[1];G.rank=rb;G.xk=XK[n];for(const h of G.H){h.max*=1+.17*xk();h.hp=h.max}for(const b of G.B)if(b.max){b.max*=1+.1*xk();b.hp=b.max}if(W[0]=='c'){G.vil.ci=(r-2)/3;city_(0)}")
r("if(W[0]=='g'){god_(mon);G.mp={n};return}","if(W[0]=='g'){god_(mon);G.mp={n};G.xk=XK[27];G.gd.hp=G.gd.max=Math.round(G.gd.max*(1+.1*XK[27]));return}")
r("G.rank=Math.min(10,Math.floor(r/3)+rb);","G.xk=XK[n];G.rank=rb;")
# η δύναμη του τόπου
s=s.replace("(1+.17*G.rank)","(1+.17*(G.rank+xk()))").replace("(1+.055*G.rank)","(1+.055*(G.rank+xk()))")
r("isV({c})?1:HPK*(1.1+.05*Math.min(8,V.par)))","isV({c})?1:HPK*(1.1+.05*Math.min(8,V.par)))*(1+.17*xk())")
r("function plan(){const n=G.wave,list=WAVES[n].map(","function plan(){const n=G.wave,list=(G.dg===undefined?WAVES[n]:dgList(G.dg,n)).map(")
r("r=G.st_?(G.st_.rm!==undefined?G.st_.rm:hm):","r=G.dg!==undefined?DG[G.dg][2]:G.st_?(G.st_.rm!==undefined?G.st_.rm:hm):")
r("if(G.st_)G.wx=G.st_.w;","if(G.dg!==undefined)G.wx=n&&(n%2||n==6)||G.dg==1?DG[G.dg][3]:'';if(G.st_)G.wx=G.st_.w;")
r("G.know[a]+(G.esc>=3?2:1)+","G.know[a]+(G.esc>=3||G.dg==4?2:1)+")
r("heal(G.m.max*(rk(5)?.14:.28));","heal(G.m.max*(rk(5)||G.dg==6?.14:.28));if(G.dg!==undefined&&G.wave>=5&&DG[G.dg][6][1])free_(DG[G.dg][6][1],dgLv(G.dg));")
# φρουρά πόλης: πιο βαριά
r("if(V.lv>3)l.push('war');","if(V.city!==undefined){if(n%2)l.unshift('kni');l.push(['hun','bar','mag'][n%3])}if(V.lv>3)l.push('war');")
r("function vstep(dt){const V=G.vil;","function vstep(dt){const V=G.vil;if(V.go>0){if((V.go-=dt)<=0)city_(V.city+1);return}")
r("&&!(V.cas&&live().some(h=>h.c=='bas'))){","&&!(V.cas&&live().some(h=>h.c=='bas'||V.city==2&&FB(h.c)&&h.c==CHAMP[V.ci]))){if(V.city<2){V.go=2.2;for(const h of live())if(!h.flee){h.flee=true;h.wind=0}ev('cgo',{q:V.city+1});return}")
# κέρδη
r("if(nw){sv.wm=n+1;","if(w&&WMM[n])free_(WMM[n],wmLv(n));if(nw){sv.wm=n+1;")
r("wmLv=n=>1+wmL(n)*2","wmLv=n=>1+Math.floor(n*.7)")
r("+(nw?40+11*n:w?20+4*n:8));","+(nw?40+11*n:w?20+4*n:8)*(lvOf(sv.xp[o]||0)<wmLv(n)?2:1));")
r("(1+.12*G.rank));G.xp=g;","(1+.12*G.rank+.1*(G.dg||0))*(G.dg&&lvOf(x)<dgLv(G.dg)?1.6:1));G.xp=g;")
r("if(G.win&&G.rank>=(sv.rank[o]||0)){","if(G.win&&G.dg!==undefined){sv.dc=sv.dc||{};if(!sv.dc[G.dg]){G.dn1=1;sv.dc[G.dg]=1;st('dg');sv.bones+=40+30*G.dg}for(const k of DG[G.dg][6])free_(k,dgLv(G.dg))}if(G.win&&G.rank>=(sv.rank[o]||0)){")
# όσα έχεις κάνει ήδη μετράνε
r("sv.own.drak=1;if(!sv.own[sv.mon]","sv.own.drak=1;if(!sv.v12&&sv.runs){sv.v12=1;for(const n in WMM)if(+n<(sv.wm||0)&&!sv.own[WMM[n]]){sv.own[WMM[n]]=1;sv.xp=sv.xp||{};sv.xp[WMM[n]]=Math.max(sv.xp[WMM[n]]||0,LVX[wmLv(+n)-1])}if(Object.values(sv.rank||{}).some(q=>q>0)){sv.dc=Object.assign({0:1},sv.dc);sv.own.golem=1}}if(!sv.own[sv.mon]")
# κείμενα χάρτη
for a,b in [("['c','Το κάστρο του βάλτου','Ο βασιλιάς το έχτισε εδώ γιατί το οικόπεδο ήταν φτηνό.']","['c','Βαλτόπολη','Η πρώτη μεγάλη πόλη. Την έχτισαν εδώ γιατί το οικόπεδο ήταν φτηνό.']"),("['c','Το κάστρο του λιμανιού','Οι πύργοι κοιτάνε τη θάλασσα. Εσύ έρχεσαι από πίσω.']","['c','Λιμανούπολη','Τα τείχη κοιτάνε τη θάλασσα. Εσύ έρχεσαι από πίσω.']"),("['c','Το παλάτι','Ο βασιλιάς έχει ήδη φτιάξει βαλίτσες.']","['c','Βασιλεύουσα','Η πιο μεγάλη πόλη του κόσμου. Ο βασιλιάς έχει ήδη φτιάξει βαλίτσες.']")]:r(a,b)
s=s.replace("c:'Γκρέμισε το κάστρο και φάε τον βασιλιά'","c:'Πέρνα τα τείχη, κάψε την αγορά, φάε τον βασιλιά'")
r("wm:[['Πρώτη στάχτη'","free:[['Σπασμένες αλυσίδες','Ελευθέρωσε ένα τέρας',1,40],['Όλοι έξω','Ελευθέρωσε 20 τέρατα',20,500]],dg:[['Φύλακας','Κράτησε 3 μπουντρούμια',3,150],['Αφέντης του σκοταδιού','Κράτησε και τα 9 μπουντρούμια',9,800]],wm:[['Πρώτη στάχτη'")
# ---- εικόνα
r("msg((G.vil.nm||tName(G.vil.lv))+'!',1900);","msg(G.vil.city!==undefined?G.vil.nm+': '+CSN[G.vil.city]:(G.vil.nm||tName(G.vil.lv))+'!',1900);if(G.vil.cas){needV('bas');needV('kni')}")
r(" case'vil':"," case'cgo':msg(e.q==1?'Τα τείχη έπεσαν!':'Η αγορά καίγεται!',2000);sfx('roar',1,1);slm=.7;break;\n case'vil':")
r("(G.vil.cas?'Κάστρο ':'Σπίτια ')+G.B.filter(b=>HB(b)&&b.dead).length+'/8'","(G.vil.city!==undefined?['Τείχη ','Αγορά ','Παλάτι '][G.vil.city]:G.vil.cas?'Κάστρο ':'Σπίτια ')+G.B.filter(b=>HB(b)&&b.dead).length+'/'+(G.vil.nb||8)")
r("if(W[0]=='c'){needS(()=>{});needH('bas');needV('bas')}if(W[0]=='g')","if(W[0]=='c'){needP(VR,()=>{});needS(()=>{});const c=CHAMP[(r-2)/3];needH('bas');needV('bas');needH(c);needV(c)}if(W[0]=='g')")
r("if(G.wave<3)needP(HOME[G.mon],()=>{});","if(G.dg===undefined&&G.wave<3)needP(HOME[G.mon],()=>{});if(G.dg!==undefined)for(const c of DG[G.dg][5]){needH(c);needV(c)}")
r("fresh(sv.mon,rsel(sv.mon));bts();","fresh(sv.mon,rsel(sv.mon));G.dg=dgOpen(sv.dn||0)?sv.dn||0:0;G.xk=DK[G.dg];needP(DG[G.dg][2],()=>{});bts();")
r("Παρέα '+Math.min(8,G.wave+1)+'/8'","Παρέα '+Math.min(8,G.wave+1)+'/8'")
r("e.nr?ROOMS[G.room].n:'Παρέα '","G.wave==0&&G.dg!==undefined?DG[G.dg][0]:'Παρέα '")
FR="${G.fr?G.fr.map(k=>`<p class=\"fr\">Ελευθέρωσες: <b>${MON[k].n}</b>, επίπεδο ${lvOf(sv.xp[k]||0)}</p>`).join(''):''}"
r("${mem.length?`Το χωριό θα θυμάται:","${G.dn1?`<b>Το κράτησες: ${DG[G.dg][0]}.</b> ${bones(40+30*G.dg)} παραπάνω για την πρώτη φορά. `:''}${mem.length?`Το χωριό θα θυμάται:")
r("${G.newRank?`<p><b>Άνοιξε ο βαθμός",FR+"${G.newRank?`<p><b>Άνοιξε ο βαθμός")
r('<button id="ov2"><b>Φωλιά και τέρατα</b><span>Ξόδεψε τα κόκαλά σου</span></button>','<button id="ov2"><b>Μπουντρούμια</b><span>Διάλεξε άλλο μέρος ή άλλο τέρας</span></button>')
r("$('ov2').onclick=ok(()=>{menu();nest()})","$('ov2').onclick=ok(()=>{look=G.mon;menu();dung()})")
r("${stg(G.lv1)>stg(G.lv0)?'<p><b>Το τέρας σου μεγάλωσε!</b></p>':''}",FR+"${stg(G.lv1)>stg(G.lv0)?'<p><b>Το τέρας σου μεγάλωσε!</b></p>':''}")
# μενού
r("'story','wmap']","'story','wmap','dung']")
r('<div class="scr" id="wmap">','<div class="scr" id="dung"><div class="paper lair"><div class="lh"><h2>Μπουντρούμια</h2><b id="dgc"></b></div><p>Εδώ έρχονται εκείνοι σε σένα: 8 παρέες, η μία πιο δυνατή από την άλλη. Κάθε μπουντρούμι κρατάει φυλακισμένα τέρατα.</p><div class="wmm dgm"><button id="dgp" aria-label="Προηγούμενο τέρας">‹</button><span id="dgn"></span><button id="dgq" aria-label="Επόμενο τέρας">›</button></div><div id="dgr"></div><div id="dgl"></div><button class="go" id="dgx">Πίσω</button></div></div>\n<div class="scr" id="wmap">')
_i=s.index('<div id="rankb">');_e=s.index('</div>',_i)+6;_rb=s[_i:_e];s=s[:_i]+s[_e:]
_i=s.index('<p id="memo"></p>');s=s.replace('<p id="memo"></p>','',1)
r('<div id="dgr"></div>',_rb+'<p id="memo"></p>')
r("</style>","""#dung #rankb{background:#2a1d33;color:#fff;border-radius:8px;margin:10px 0}#dung #memo{font-size:15px;opacity:.85;color:inherit}.dgm{grid-template-columns:48px 1fr 48px!important;margin-top:10px}.dg{position:relative;border-radius:9px;overflow:hidden;background:#15101a;color:#fff;margin:0 0 12px;font:400 15px/1.35 'Sofia Sans',sans-serif}.dg i{display:block;height:104px;background-size:cover;background-position:center}.dg.lk i{filter:grayscale(1) brightness(.4)}.dg h3{position:absolute;left:12px;top:66px;margin:0;font:900 27px/1 'Sofia Sans Extra Condensed',sans-serif;text-shadow:0 2px 0 #000,0 0 14px #000}.dg>div{padding:9px 12px 12px;display:grid;grid-template-columns:1fr auto;gap:6px 12px;align-items:center}.dg p{margin:0}.dg p.w{grid-column:1/3}.dg em{font-style:normal;font-weight:800;color:#ff8a70}.dg b.y{color:#9be08a}.dg button{min-height:46px;padding:0 20px;border:0;border-radius:8px;background:var(--red);color:#fff;font:800 19px 'Sofia Sans',sans-serif}.dg small{font-size:14px;opacity:.8}.fr{background:#a01c1c;color:#fff;padding:8px 12px;border-radius:6px;font-size:18px}
</style>""")
r("function menu(){show('menu');","""const dgWhere=k=>{const w=whereM(k);return!w?'':w[0]?WM[w[1]][1]+', στον χάρτη':DG[w[1]][0]};
function dung(){show('dung');const k=look=sv.own[look]?look:sv.mon,own=Object.keys(MON).filter(q=>sv.own[q]),r=rsel(k),c=sv.dc||{};sv.mon=k;$('dgc').textContent=Object.keys(c).length+' από 9';$('dgn').innerHTML=MON[k].n+'<small>Επίπεδο '+lvOf((sv.xp||{})[k]||0)+'</small>';
 const mv=s=>()=>{look=sv.mon=own[(own.indexOf(k)+s+own.length)%own.length];save();const y=$('dung').scrollTop;dung();$('dung').scrollTop=y};$('dgp').onclick=mv(-1);$('dgq').onclick=mv(1);$('dgp').disabled=$('dgq').disabled=own.length<2;
 $('rankb').style.display='';$('rt').innerHTML=`<b>Βαθμός τρόμου ${r}</b><br>${r?RANK[r]+(r>1?', και όλα τα προηγούμενα':''):rmax(k)?RANK[0]:'Μια νίκη ανοίγει τον επόμενο'}`;$('rm').disabled=r<1;$('rp').disabled=r>=rmax(k);const rs=q=>()=>{sv.sel[k]=q;save();const y=$('dung').scrollTop;dung();$('dung').scrollTop=y};$('rm').onclick=rs(r-1);$('rp').onclick=rs(r+1);
 const mm=sv.mem[k]||{},A_=MON[k].at,ms=AK.filter(a=>mm[a]),n=ms.reduce((s,a)=>s+mm[a],0);$('memo').textContent=ms.length?`Το χωριό θυμάται: ${ms.map(a=>A_[a].n+(mm[a]>1?' (πολύ καλά)':'')).join(', ')}. Για τη φήμη σου παίρνεις ${n*15}% πιο πολλά κόκαλα.`:sv.runs?'Το χωριό δεν θυμάται τίποτα για αυτό το τέρας.':'Όποιος ήρωας ξεφύγει λέει στους επόμενους πώς πολεμάς. Πιάσε τους φυγάδες, άλλαζε κόλπα ή κορόιδεψέ τους.';
 $('dgl').innerHTML=DG.map((D,i)=>{const o=dgOpen(i),f=D[6].filter(q=>!sv.own[q]);return`<div class="dg ${o?'':'lk'}"><i id="dgi${i}"></i><h3>${D[0]}</h3><div><p class="w">${o?D[1]:'Ανοίγει όταν κατακτήσεις στον χάρτη: '+LANDS[i][0]+'.'}</p><p>${f.length?'Φυλακισμένοι: <em>'+f.map(q=>MON[q].n).join(', ')+'</em>':'<b class="y">Ελεύθεροι: '+D[6].map(q=>MON[q].n).join(', ')+'</b>'}<br><small>Αρχηγός: ${D[5].map(q=>CLS[q].n).join(' και ')}. Για επίπεδο ${dgLv(i)} και πάνω.</small></p>${o?`<button data-d="${i}">${c[i]?'Ξανά':'Παίξε'}</button>`:''}</div></div>`}).join('');
 $('dgl').querySelectorAll('button').forEach(b=>b.onclick=()=>{sv.dn=+b.dataset.d;save();try{ac=ac||new(window.AudioContext||webkitAudioContext);ac.resume();initS();loadR(sv.mon)}catch(e){}begin()});
 needD(()=>DG.forEach((D,i)=>{const e=$('dgi'+i);if(e)e.style.backgroundImage=`url(${DGP[i]})`}))}
let dgQ=null;function needD(f){if(window.DGP)return f();if(dgQ)return;dgQ=1;const e=document.createElement('script');e.src='art/dgp.js';e.onload=()=>{dgQ=null;f()};e.onerror=()=>{dgQ=null};document.head.append(e)}
$('dgx').onclick=()=>menu();
function menu(){show('menu');""")
# το μενού χωρίς βαθμό και μνήμη
import re as _re
_a=s.index("$('rankb').style.display=own?'':'none';",s.index("function menu(){show('menu');"));_b=s.index("if($('how'))",_a);s=s[:_a]+s[_b:]
_a=s.index("$('rt').innerHTML=",s.index("function menu(){show('menu');"));_b=s.index(" const mm=sv.mem[k]||{}",_a);_c=s.index("missions();",_b);_d=s.index("\n",_c);s=s[:_a]+"\n missions();"+s[_d:]
_a=s.index(" const s=$('start');s.textContent=");_b=s.index("$('stob').innerHTML",_a)
s=s[:_a]+" const s=$('start');s.textContent='Μπουντρούμια';s.disabled=!own;s.style.opacity=own?1:.5;"+s[_b:]
r("!sv.own[q]?bones(MON[q].cost):","!sv.own[q]?'Φυλακισμένο':")
r("${AK.map(a=>M.at[a].n).join(', ')}.</b>","${AK.map(a=>M.at[a].n).join(', ')}.</b>${own?'':` <b class=\"rg\">Το ελευθερώνεις εδώ: ${dgWhere(k)}.</b>`}")
r("$('start').onclick=()=>{if(!sv.own[look]){const c=MON[look].cost;if(sv.bones<c)return;sv.bones-=c;sv.own[look]=1;sv.mon=look;save();menu();return}","$('start').onclick=()=>{if(!sv.own[look])return;if(sv.tut||sv.runs)return dung();")
s=s.replace("toast('Ξύπνα πρώτα αυτό το τέρας')","toast('Ελευθέρωσε πρώτα αυτό το τέρας')")
r("$('wmob').onclick=()=>wmap();","$('wmob').onclick=()=>{if(!sv.tut&&!sv.runs)return $('start').onclick();wmap()};")
# χάρτης: τι ελευθερώνει
r("'Το έχεις ήδη κατακτήσει.':bones(wmPay(wmS))+'.'}","'Το έχεις ήδη κατακτήσει.':bones(wmPay(wmS))+'.'}${WMM[wmS]&&!sv.own[WMM[wmS]]?` Ελευθερώνεις: <em>${MON[WMM[wmS]].n}</em>.`:''}")
r("'Από σήμερα οι χάρτες δείχνουν το μέρος με μαύρο. Όσοι ζούσαν εκεί πληρώνουν σε κόκαλα.'","'Από σήμερα οι χάρτες δείχνουν το μέρος με μαύρο. Όσοι ζούσαν εκεί πληρώνουν σε κόκαλα.'+(r&&r<9?' Άνοιξε μπουντρούμι: '+DG[r][0]+'.':'')")
# φωλιά: τάισμα, για να μην περισσεύουν κόκαλα και να προλαβαίνουν τα καινούργια
r("let h='';for(const c of['Σώμα'","const fk=sv.mon,fl=lvOf((sv.xp||{})[fk]||0),fp=fl>19?0:40+25*fl;let h=`<h3>Τάισμα</h3><div class=\"nu\"><span><b>${MON[fk].n}, επίπεδο ${fl}</b><br>Ανεβαίνει ένα επίπεδο</span><button data-n=\"_f\" aria-label=\"Τάισμα\" ${!fp||fp>sv.bones?'disabled':''}>${fp||'Γέμισε'}</button></div>`;for(const c of['Σώμα'")
r("b.onclick=()=>{const k=b.dataset.n,p=price(k),y=$('nest').scrollTop;","b.onclick=()=>{const y=$('nest').scrollTop;if(b.dataset.n=='_f'){if(!fp||fp>sv.bones)return;sv.bones-=fp;sv.xp=sv.xp||{};sv.xp[fk]=LVX[fl];save();sfx('chew',.8,.7);nest();$('nest').scrollTop=y;return}const k=b.dataset.n,p=price(k);")

# οι μάχες του δρόμου έρχονται σε δύο ή τρεις ομάδες
r(" if(!live().length&&'xap'.includes(q.k)"," if(!live().length&&q.gr&&q.gr.length&&q.k!='t'){const L=q.gr.shift();L.forEach((c,i)=>{const h=mkh(c),b=CLS[c].b;if(b)h.hp=h.max=h.max*(1/(HPK*(1+HPN*4)*.6));Object.assign(h,{x:0,z:-Z-1.2,wait:.4+i*.45,raised:0});G.H.push(h)});if(!G.B.some(b=>b.k=='meat'&&!b.dead))G.B.push({id:G.id++,r:G.room,k:'meat',x:3.6,z:2.5,a:1});ev('more');return}\n if(!live().length&&'xap'.includes(q.k)")
r("G.next={list:W[3].slice(),gear:{},ri:-1};if(r>1)W[3].forEach(","{const g=W[3];G.st_.gr=W[0]=='b'?(r>1?[g]:[]):r<1?[]:r<5?[g.slice(1)]:[g.slice(1),g.slice(0,-1)]}G.next={list:W[0]=='b'&&r>1?W[3].slice(1).concat(r>4?['war','arc','thf']:['war','arc']):W[3].slice(),gear:{},ri:-1};if(r>1)G.next.list.forEach(")
r("['war','war','arc'],'k'],['b','Το μονοπάτι","['war','war','arc','war'],'k'],['b','Το μονοπάτι")
r("'heal','war'],'q80'","'heal','war'],'q120'")
r("['kni','war','heal','arc'],'t50'","['kni','war','heal','arc'],'k'")
r("Θέλουν το πέρασμα πίσω. Κράτα το.","Τρεις ομάδες ιπποτών, η μία μετά την άλλη.")
r("['boss','war','arc'],'b'","['boss','war'],'b'")
r("['dig','war'],'b'","['dig','arc'],'b'")
r("['ros','war'],'b'","['ros','arc'],'b'")
r("['war','war','arc','heal','war'],'x2'","['war','arc','war','arc'],'x2'")
r("['the','war','arc'],'b'","['the','arc'],'b'")
r("['beo','war'],'b'","['beo'],'b'")
r(":r<5?[g.slice(1)]:[g.slice(1),g.slice(0,-1)]",":r<6?[g.slice(1)]:[g.slice(1),g.slice(0,-1)]")
r("if(n%2)l.unshift('kni');l.push(['hun','bar','mag'][n%3])","if(n%3==1)l.unshift('kni');if(V.ci&&n%2)l.push(['hun','bar','mag'][n%3])")
r("['war','arc','war','arc'],'x2'","['war','arc','war'],'x2'")
r(".concat(r>4?['war','arc','thf']:['war','arc'])",".concat(r>5?['war','arc']:['war'])")
r("['the','arc'],'b'","['the'],'b'")
r("</style>","#dgl .dg h3{border:0!important;padding:0!important;top:70px}#dgl .dg p{font:400 15px/1.35 'Sofia Sans',sans-serif}#dgl .dg p.w{font-size:15.5px}#dgl .dg em,#dgl .dg b{font-weight:800}#dung #rankb{min-height:64px}\n</style>")
# το χωριστό «Χωριό» έφυγε από το μενού: το κάνει ο χάρτης
r('<button class="go vb" id="vilb">','<button class="go vb" id="vilb" hidden style="display:none">')
r("</style>","#menu .two #nestb{grid-column:1/3}\n</style>")
r("if(G.vil&&WM[n][0]=='v')sm().v++;","if(G.vil&&WM[n][0]=='v'){sm().v++;st('vil')}")
# η Μήδεια κουράζεται: κάθε γιατρειά είναι πιο αδύναμη, αλλιώς μια μεγάλη παρέα δεν πέφτει ποτέ
r("if(k=='cure'){for(const o of L)if(!o.dead&&o.wait<=0){o.hp=Math.min(o.max,o.hp+o.max*(o===h?.08:.35));","if(k=='cure'){const f=Math.pow(.6,h.cu=(h.cu||0)+1)/.6;for(const o of L)if(!o.dead&&o.wait<=0){o.hp=Math.min(o.max,o.hp+o.max*(o===h?.08:.35)*f);")
r("if(k=='call'){const n=","if(k=='call'&&(h.cl=(h.cl||0)+1)<6){const n=")
# το «Πίσω» μένει πάντα στο κάτω μέρος της οθόνης
r("</style>","#nx,#dgx,#syx,#msx,#myx{position:sticky;bottom:10px;z-index:3;color:#fff;box-shadow:0 0 0 10px #efe3c4,0 24px 0 10px #efe3c4,0 -14px 14px 4px #efe3c4}\n</style>")
