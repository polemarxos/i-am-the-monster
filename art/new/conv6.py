# πέμπτο στάδιο: επίπεδα και δέντρο ικανοτήτων, αργή κίνηση, φωνές τεράτων
TJ=open('trees.js').read()
r("let G=","""/*tree*/let G=""") if "\nlet G=" in s and "/*tree*/" not in s else None
TREE_JS=TJ+r'''
const SLT={c:'claw',f:'fire',s:'stomp',g:'charge'},LK={claw:'c',fire:'f',stomp:'s',charge:'g'},AMB=new Set(['dg','ef','sc','rg','bs','ls','pt','th','tn','cb','hd','hp','fh','kh','wv']);
// N στα εκατό ή όσο λέει. {a} = όνομα επίθεσης
const SLX={d:'{a}: {n}% πιο πολλή ζημιά',c:'{a}: ξαναγεμίζει {n}% πιο γρήγορα',r:'{a}: πιάνει {n}% πιο μακριά',s:'{a}: ζαλίζει {t} δευτ. παραπάνω',b:'{a}: αφήνει πληγή που αιμορραγεί {n} δευτ.',h:'{a}: παίρνεις πίσω {n}% της ζημιάς σε ζωή',p:'{a}: περνάει κατά {n}% τον εξοπλισμό τους',x:'{a}: {n}% πιο πολλή ζημιά σε ζαλισμένους',k:'{a}: τους πετάει {n}% πιο μακριά',n:'{a}: {n}% πιθανότητα να χτυπήσει δύο φορές',t:'{a}: το επόμενο χτύπημα κάνει {n}% πιο πολλή ζημιά',v:'{a}: τρομάζει όποιον πετύχει για {t} δευτ.',w:'{a}: {n}% πιο πολλή ζημιά όταν είναι η αδυναμία τους',e:'{a}: όταν σκοτώνει, ξαναγεμίζει κατά {n}%'};
const QTX={flurry:'{n} χτύπημα παραπάνω|{n} χτυπήματα παραπάνω',volley:'πετάει {n} παραπάνω',pull:'πιάνει έναν ήρωα παραπάνω|πιάνει {n} ήρωες παραπάνω',dash:'αναπηδάει στον τοίχο μία φορά παραπάνω'};
const GTX={hp:'{n} πιο πολλή ζωή',sp:'Τρέχεις {n}% πιο γρήγορα',ar:'Τρως {n}% λιγότερη ζημιά',th:'Όποιος σε χτυπάει από κοντά τρώει {n} ζημιά',rg:'Γιατρεύεσαι {t} το δευτερόλεπτο',kh:'Κάθε ήρωας που πέφτει δίνει {n} ζωή παραπάνω',ex:'Κάνεις εκτέλεση σε όποιον έχει ως {x}% ζωή',ef:'Ο φόβος κρατάει {n}% παραπάνω',ra:'Η οργή γεμίζει {n}% πιο γρήγορα',rd:'Η οργή κρατάει {n} δευτ. παραπάνω',rdm:'Στην οργή χτυπάς {n}% πιο δυνατά',lw:'Με λιγότερη από μισή ζωή χτυπάς {n}% πιο δυνατά',bo:'{n}% πιο πολλά κόκαλα',mt:'Το κρέας γιατρεύει {n} παραπάνω',pt:'Κάθε κιούπι δίνει {n} κόκαλο παραπάνω|Κάθε κιούπι δίνει {n} κόκαλα παραπάνω',tn:'Τα βαρέλια κάνουν {n}% πιο πολλή ζημιά και δεν σε πειράζουν',fl:'Οι φυγάδες τρέχουν {n}% πιο αργά',flk:'{n}% πιο πολλή ζημιά σε φυγάδες',fh:'Όταν κάποιος το σκάει, τρέχεις {n}% πιο γρήγορα',wv:'Γιατρεύεσαι {n} μετά από κάθε παρέα',arr:'Τα βέλη κάνουν {n}% λιγότερη ζημιά',ns:'Το δίχτυ και οι ζαλάδες κρατάνε τα μισά',bs:'{n}% πιο πολλή ζημιά σε αρχηγούς',dg:'{n}% πιθανότητα να αποφύγεις ένα χτύπημα',ls:'Μία φορά σε κάθε παιχνίδι, αντί να πεθάνεις, σηκώνεσαι με {n}% ζωή',cl:'Όποιος είναι κοντά σου κινείται {n}% πιο αργά',bu:'Καις όποιον είναι δίπλα σου, {n} το δευτερόλεπτο',mk:'Το πρώτο χτύπημα σε κάθε ήρωα κάνει {n}% πιο πολλή ζημιά',cb:'Για κάθε ήρωα που πέφτει χτυπάς {n}% πιο δυνατά για 5 δευτ., ως 5 φορές',gr:'{n}% πιθανότητα ο φυγάς να μη θυμάται τίποτα',sc:'Οι γραφιάδες μένουν {n} δευτ. παραπάνω',ox:'{n}% πιο πολλή ζημιά όταν έχεις τρεις ή πιο πολλούς κοντά σου',ls_:'Κάθε χτύπημά σου τους κάνει {n}% πιο αργούς για 2 δευτ.',hide:'Όταν πέφτει ήρωας, γίνεσαι αόρατος για {t} δευτ.',lab:'Ο πρώτος φυγάς κάθε παρέας χάνεται και γυρίζει πίσω|Οι δύο πρώτοι φυγάδες κάθε παρέας χάνονται και γυρίζουν πίσω',pet:'{n}% πιθανότητα να πετρώσει όποιος σε χτυπάει από κοντά',nob:'Το πρώτο χτύπημα κάθε παρέας δεν σε πιάνει',ste:'Παίρνεις εσύ το {n}% από κάθε γιατρειά τους',heb:'Οι γιατρειές τους πιάνουν {n}% λιγότερο',bld:'{n}% πιο πολλή ζημιά σε όποιον αιμορραγεί',blh:'Παίρνεις για ζωή το {n}% από κάθε αιμορραγία',bls:'Όποιος αιμορραγεί κινείται {n}% πιο αργά',skn:'Κάθε {n} δευτ. ένα χτύπημα δεν σε πιάνει καθόλου',sto:'Κάθε {n} δευτ. μια θύελλα τους κόβει τη φόρα για 3 δευτ.',in:'Όποιος μπαίνει από την πόρτα τρομάζει για {t} δευτ.',stm:'Κάτω από το ένα τρίτο της ζωής σου βγάζεις ατμό που καίει, {n} το δευτερόλεπτο',web:'Κάθε παρέα βρίσκει έναν ιστό στην πόρτα|Κάθε παρέα βρίσκει δύο ιστούς στην πόρτα',grow:'Κάθε ήρωας που τρως ή εκτελείς σού δίνει {n} μόνιμη ζωή, ως το τέλος του παιχνιδιού',hd:'Για κάθε τέταρτο ζωής που χάνεις χτυπάς {n}% πιο δυνατά',six:'Κάθε {n}ο χτύπημά σου κάνει τριπλή ζημιά',wei:'Όποιος πέφτει κάτω από {n}% ζωή πεθαίνει αμέσως',feed:'{n}% πιθανότητα να αφήσει κρέας όποιος πέφτει',gem:'{n}% πιθανότητα να αφήσει 5 κόκαλα όποιος πέφτει',brk:'Ό,τι σπάζεις γεμίζει την οργή κατά {q}%',stk:'Οι φυγάδες παλεύουν με την πόρτα {t} δευτ. παραπάνω',pul:'Όσο γυρίζεις, ρουφάς τους γύρω ήρωες'};
const parseC=c=>c.split('+').map(e=>{const m=/^([a-z]+_?)(\d+)$/.exec(e);return[m[1],+m[2]]});
function slotOf(k){if(k.length==3&&k[2]=='_'&&k!='ls_')return[k[0],k[1]];if(k.length==2&&!AMB.has(k)&&SLT[k[1]]&&(SLX[k[0]]||k[0]=='q'))return[k[0],k[1]];return null}
function nodeText(mon,code){return parseC(code).map(([k,n])=>{const s=slotOf(k);let t,a='';if(s){const D=MON[mon].at[SLT[s[1]]];a=D.n;t=s[0]=='q'?'{a}: '+QTX[D.kind]:SLX[s[0]]}else t=GTX[k];const pre=t.startsWith('{a}: ')?'{a}: ':'',w=t.slice(pre.length).split('|');t=pre+w[Math.min(w.length-1,n>1?1:0)];return t.replace('{a}',a).replace('{n}',n).replace('{t}',(n/10).toString().replace('.',',')).replace('{x}',28+n).replace('{q}',n/5)}).join('. ').replace(/\.\. /g,'. ').replace(/\.$/,'')+'.'}
const TN={};for(const k in TREE)TN[k]=TREE[k].map(b=>{const p=b.split('|');return{n:p[0],l:p.slice(1).map(q=>{const i=q.indexOf('=');return[q.slice(0,i),q.slice(i+1)]})}});
// επίπεδα: 1 ως 20, ένας πόντος στο καθένα
const LVX=[0];for(let l=1;l<20;l++)LVX.push(LVX[l-1]+45+l*17);const lvOf=x=>{let l=1;while(l<20&&x>=LVX[l])l++;return l};
const canT=(L,i)=>{const b=i/10|0,t=(i%10)>>1;return t==0||L.includes(b*10+(t-1)*2)||L.includes(b*10+(t-1)*2+1)};
function sumT(mon,L){const T={};for(const i of L||[]){const q=TN[mon][i/10|0].l[i%10];for(const[k,n]of parseC(q[1]))T[k]=k=='skn'||k=='sto'||k=='six'?Math.min(T[k]||99,n):k=='lab'||k=='web'?Math.max(T[k]||0,n):(T[k]||0)+n}return T}
// οι αλλαγές σε ζημιά, χρόνο και εμβέλεια γράφονται μέσα στις επιθέσεις
function bakeA(mon,T){const O={};for(const a of AK){const D=Object.assign({},MON[mon].at[a]),l=LK[a],v=(p,u)=>T[p+l+(u?'_':'')]||0;D.d*=1+(a=='charge'?T.dg_||0:v('d'))/100;D.cd*=1-Math.min(45,v('c'))/100;const r=1+(a=='charge'?T.rg_||0:v('r'))/100;if(r>1){if(D.L)D.L*=r;if(D.r)D.r*=r;if(D.W)D.W*=1+(r-1)*.6;D.rng*=r;if(D.kind=='dash')D.wd=1.7*r}const q=v('q');if(q){if(D.nn)D.nn+=q;else D.bounce=(D.bounce||0)+q}if(D.k)D.k*=1+v('k')/100;O[a]=D}return O}
const t_=k=>G.T[k]||0;
'''
r("const LAND={drak:",TREE_JS+"const LAND={drak:") if False else r("const ev=(k,o)=>",TREE_JS+"const ev=(k,o)=>")
r("A=M.at;const hp=M.hp+12*(n.hp||0);","const TT_=sumT(mon,(sv.tr||{})[mon]);A=bakeA(mon,TT_);const hp=M.hp+12*(n.hp||0)+(TT_.hp||0);")
r("H:[],P:[],S:[],B:[],rage:0,","T:TT_,cbn:0,cbt:0,hits:0,skT:0,stT:4,snow:0,nx:0,H:[],P:[],S:[],B:[],rage:0,")
r("this_never","") if "this_never" in s else None
# δυσκολία: οι βαθμοί ανεβαίνουν πιο πολύ, γιατί το τέρας πια μεγαλώνει
r("(1+.025*G.rank)","(1+.1*G.rank)")
r("d*=DMG*(rk(3)?1.15:1);","d*=DMG*(rk(3)?1.15:1)*(1+.03*G.rank)*(1-Math.min(50,t_('ar'))/100)*(ty=='arrow'?1-t_('arr')/100:1);if(ty!='tick'){if(t_('dg')&&R()*100<Math.min(35,t_('dg'))){ev('miss');return}if(t_('nob')&&!G.nb){G.nb=1;ev('miss');return}if(t_('skn')&&G.skT<=0){G.skT=t_('skn');ev('clang');return}}")
r("if(m.hp<=0&&!G.dead){if(G.n.rev&&!G.rv)","if(m.hp<=0&&!G.dead&&t_('ls')&&!G.ls){G.ls=1;m.hp=m.max*Math.min(60,t_('ls'))/100;m.stun=0;ev('revive');for(const h of live())if(hyp(h.x-m.x,h.z-m.z)<4){kick(h,8);h.stun=1}return}if(m.hp<=0&&!G.dead){if(G.n.rev&&!G.rv)")
r("smash(x,z,2.4);","const tb=by?1:1+t_('tn')/100;d*=tb;if(!by&&t_('tn'))dm=0;smash(x,z,2.4);")
r("&&hyp(x-m.x,z-m.z)<2.3)hurtM(dm)}","&&dm&&hyp(x-m.x,z-m.z)<2.3)hurtM(dm)}")
r("st('brk');ev('brk',{b});if(b.k=='pot')G.bones+=2;if(b.k=='meat')heal(13);","st('brk');ev('brk',{b});if(t_('brk'))rg(t_('brk')/5);if(b.k=='pot')G.bones+=2+t_('pt');if(b.k=='meat')heal(13+t_('mt'));")
r("G.rage=Math.min(100,G.rage+v)};","G.rage=Math.min(100,G.rage+v*(1+t_('ra')/100))};")
r("G.rage=0;m.rg=8;","G.rage=0;m.rg=8+t_('rd');")
r("(1+(G.M.ps.bones||0))","(1+(G.M.ps.bones||0)+t_('bo')/100)")
r(" heal(G.mut.eat?8:3);",""" heal((G.mut.eat?8:3)+t_('kh'));{const m=G.m,sl=LK[h.la];G.cbn=G.cbt>0?Math.min(5,G.cbn+1):1;G.cbt=5;if(t_('hide'))m.hid=t_('hide')/10;if(h.la=='fire'&&t_('ef_'))m.cd.fire*=1-Math.min(70,t_('ef_'))/100;if(t_('gem')&&R()*100<t_('gem')){G.bones+=5;ev('gem',{h})}if(t_('feed')&&R()*100<t_('feed'))G.B.push({id:G.id++,r:G.room,k:'meat',x:clamp(h.x,-5.8,5.8),z:clamp(h.z,-7,8),a:R()*6});if(t_('grow')&&(h.exec||A[h.la]&&A[h.la].kind=='eat')&&(G.gw||0)<60){G.gw=(G.gw||0)+t_('grow');m.max+=t_('grow');heal(t_('grow'))}}""")
r("(cn?(FB(h.c)?.3:.2):wk?","(cn?(q=>q+(1-q)*Math.min(75,t_('p'+LK[a]))/100)(FB(h.c)?.3:.2):wk?")
r(" if(G.m.rg>0)d*=1.4;rg(d*.034);",""" {const l=LK[a],m=G.m,tl=k=>AMB.has(k+l)?t_(k+l+'_'):t_(k+l),up=(c,v)=>{if(c&&v)d*=1+v/100};up(1,G.nx);G.nx=0;G.nx=tl('t');up(h.stun>0,tl('x'));up(wk,tl('w'));up(m.hp<m.max*.5,t_('lw'));up(h.flee,t_('flk'));up(isB(h),t_('bs'));up(!h.mk1,t_('mk'));h.mk1=1;up(G.cbt>0,t_('cb')*G.cbn);up(h.burn>0,t_('bld'));up(1,t_('hd')*Math.floor((1-m.hp/m.max)*4));if(t_('ox')&&live().filter(o=>o.wait<=0&&hyp(o.x-m.x,o.z-m.z)<4.5).length>2)up(1,t_('ox'));if(t_('six')&&++G.hits%t_('six')==0){d*=3;ev('crit',{h})}if(tl('n')&&R()*100<tl('n')){d*=2;ev('crit',{h})}
  if(!cn){const s=tl('s');if(s)daze(h,s/10);if(tl('b')&&a!='stomp')h.burn=Math.max(h.burn,tl('b'));if(tl('v'))panic(h.x,h.z,.4,tl('v')/10);if(tl('h'))heal(d*tl('h')/100);if(t_('ls_'))h.sl=2}}
 if(G.m.rg>0)d*=1.4+t_('rdm')/100;rg(d*.034);""")
r(" if(h.hp<=0)kill(h);else scare(h);\n return cn}"," if(t_('wei')&&h.hp>0&&!isB(h)&&h.hp<h.max*Math.min(20,t_('wei'))/100)h.hp=0;if(h.hp<=0)kill(h);else scare(h);\n return cn}")
s=s.replace("h.hp<h.max*EXHP","h.hp<h.max*(EXHP+t_('ex')/100)")
r("{t*=G.M.ps.fear||1;","{const t0=t*(G.M.ps.fear||1)*(1+t_('ef')/100);")
r("h.fear=t;h.fi=t+5;","h.fear=t0;h.fi=t0+5;")
r("G.exc=EXCD*(G.M.ps.exc||1);","G.exc=EXCD*(G.M.ps.exc||1);")
r("hyp(h.x-m.x,h.z-m.z)<1.7+(isB(h)?.3:0)","hyp(h.x-m.x,h.z-m.z)<(D.wd||1.7)+(isB(h)?.3:0)")
r("case'spin':{mspin(ix,iz,D.v,dt);","case'spin':{mspin(ix,iz,D.v,dt);if(t_('pul'))for(const h of live())if(h.wait<=0&&!isB(h)&&!h.grab){const x=m.x-h.x,z=m.z-h.z,l=hyp(x,z)||1;if(l<D.L+3&&l>1.2){h.x+=x/l*4.5*dt;h.z+=z/l*4.5*dt}}")
r("function spiked(){hurtM(9);G.m.stun=.75;","function spiked(){hurtM(9);G.m.stun=t_('ns')?.38:.75;")
r("m.net=p.net>1?1.6:1.25;","m.net=(p.net>1?1.6:1.25)*(t_('ns')?.5:1);")
r("if(G.M.ps.regen&&m.hp<m.max)","""G.cbt=Math.max(0,G.cbt-dt);G.skT=Math.max(0,G.skT-dt);m.hid=Math.max(0,(m.hid||0)-dt);G.snow=Math.max(0,G.snow-dt);if(t_('sto')&&(G.stT-=dt)<=0){G.stT=t_('sto');G.snow=3;ev('snow')}
 {const q=t_('bu')+(m.hp<m.max/3?t_('stm'):0);if(q)for(const h of live())if(h.wait<=0&&!h.grab&&hyp(h.x-m.x,h.z-m.z)<2.7){h.la=0;h.hp-=q*G.pw*dt;if(h.hp<=0)kill(h)}}if(t_('rg')&&m.hp<m.max)m.hp=Math.min(m.max,m.hp+t_('rg')/10*dt);if(G.M.ps.regen&&m.hp<m.max)""")
r("(M.fast?1.18:1)","(M.fast?1.18:1)*(1+t_('sp')/100)*(t_('fh')&&live().some(h=>h.flee)?1+t_('fh')/100:1)")
r("ev('in',{h})}continue}","if(t_('in')&&!isB(h)&&h.c!='scr'){h.fear=t_('in')/10*(1+t_('ef')/100);h.fi=4;h.z+=.8}ev('in',{h})}continue}")
r("h.burn-=dt;h.hp-=3*dt;","h.burn-=dt;h.hp-=3*dt;h.la=h.la||'claw';if(t_('blh'))heal(3*dt*t_('blh')/100);")
r("*(pit&&rm.web?.55:1);","*(pit&&rm.web?.55:1)*(G.snow>0?.5:1)*((h.sl=Math.max(0,(h.sl||0)-dt))>0?1-Math.min(50,t_('ls_'))/100:1)*(h.burn>0?1-t_('bls')/100:1)*(t_('cl')&&hyp(m.x-h.x,m.z-h.z)<4?1-Math.min(45,t_('cl'))/100:1);")
r("(G.wt>24||fight==0)","(G.wt>24+t_('sc')||fight==0)")
r("if(G.n.door&&h.sp0<.55*G.n.door)","if(h.sp0<.55*(G.n.door||0)+t_('stk')/10)")
r("h.out=true;G.esc++;vow(h);","if((G.lb||0)<t_('lab')&&h.c!='scr'){G.lb=(G.lb||0)+1;ev('puff',{x:h.x,z:h.z});h.x=(R()-.5)*6;h.z=2+R()*3;h.flee=false;h.coward=false;h.stun=1.5;ev('lost',{h});continue}h.out=true;if(R()*100<t_('gr'))ev('forgot',{h});else{G.esc++;vow(h)}")
r("*(G.M.ps.trip||1)*","*(G.M.ps.trip||1)*(1-Math.min(45,t_('fl'))/100)*")
r("  // ο Εκλεκτός αλλάζει εξοπλισμό","  if(m.hid>0&&!isB(h)&&h.c!='scr'&&!h.fuse){h.wind=0;h.dir+=Math.sin(G.t*3+h.id*1.7)*dt*4;h.x+=Math.sin(h.dir)*1.1*dt;h.z+=Math.cos(h.dir)*1.1*dt;h.mv=.5;push(h,.4);continue}\n  // ο Εκλεκτός αλλάζει εξοπλισμό")
r("if(h.c=='war'&&d<2.25&&m.y<1)hurtM(8+G.wave*.55);","{const cl=d<2.4&&m.y<1&&(h.c=='war'||h.c=='thf')||CLS[h.c].f>1&&d<3;if(cl){if(t_('pet')&&!isB(h)&&R()*100<t_('pet')){daze(h,1.6);h.stone=h.stun;ev('petr',{h});continue}if(t_('th')){raw(h,t_('th')*G.pw);if(h.dead)continue}}}if(h.c=='war'&&d<2.25&&m.y<1)hurtM(8+G.wave*.55);")
r("w.hp=Math.min(w.max,w.hp+13);","w.hp=Math.min(w.max,w.hp+13*(1-Math.min(90,t_('heb')+t_('ste'))/100));if(t_('ste'))heal(13*t_('ste')/100);")
r("G.on=true;ev('wave',{nr:n==3||n==6})","G.lb=0;G.nb=0;m.hid=0;for(let i=0;i<t_('web');i++)G.Q.push({k:'web',x:i?1.6:-.4,z:-Z+2.2+i*2.4,r:2,t:16,s:new Set,d:9,st:1.7,v:0,id:G.id++});if(n)heal(t_('wv'));G.on=true;ev('wave',{nr:n==3||n==6})")
r("function bank(){if(G.banked)return;G.banked=true;","function bank(){if(G.banked)return;G.banked=true;sv.xp=sv.xp||{};{const x=sv.xp[G.mon]||0,g=Math.round((G.tot*3+G.wave*15+(G.win?80:0))*(1+.12*G.rank));G.xp=g;G.lv0=lvOf(x);sv.xp[G.mon]=Math.min(LVX[19],x+g);G.lv1=lvOf(sv.xp[G.mon])}")
# ---------- σελίδα
r("for(const k of['done',","for(const k of['xp','tr','done',")
r("A=MON[sv.mon].at;setMon(sv.mon);bts();fresh(","setMon(sv.mon);fresh(") if "A=MON[sv.mon].at;setMon(sv.mon);bts();fresh(" in s else None
r("rsel(sv.mon));inp.b=null;","rsel(sv.mon));bts();inp.b=null;")
r("m.rg/8*100","Math.min(100,m.rg/8*100)")
r("</style>","""#lvb{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:12px;align-items:center;width:100%;min-height:46px;background:#120c18cc;border-radius:7px;padding:0 6px 0 14px;font-size:16px;text-align:left}#lvb u{height:9px;border-radius:5px;background:#ffffff26;text-decoration:none;overflow:hidden}#lvb u i{display:block;height:100%;background:#ff5a3a}#lvb em{font-style:normal;font-weight:800;background:#fff;color:#221a26;border-radius:5px;padding:7px 11px}#lvb.pt em{background:#e9c13b}
#tree{background:#0d0911f2}#tree .in{max-width:620px;margin:0 auto;width:100%;padding:0 0 16px}#tree .th{position:sticky;top:0;background:#0d0911;z-index:2;padding:4px 0 10px}#tree h2{margin:0;font-size:27px;color:#fff}#tree .lh b{color:#e9c13b;font-size:17px;white-space:nowrap}#tabs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;margin-top:10px}#tabs button{min-height:46px;border-radius:7px;background:#ffffff14;color:#d9cfe4;font-size:15px;line-height:1.1;padding:4px 5px}#tabs .on{background:#fff;color:#221a26;font-weight:800}#tabs span{display:block;font-size:13px;font-weight:400;margin-top:2px}
.tr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px;position:relative;padding-top:18px}.tr:first-child{padding-top:4px}.tr:not(:first-child)::before{content:"";position:absolute;top:3px;left:50%;width:3px;height:12px;margin-left:-1.5px;background:#ffffff30}.tr.op:not(:first-child)::before{background:#e9c13b}.nd{display:block;text-align:left;background:#1d1526;border:2px solid #3c2f4b;border-radius:9px;padding:9px 10px;min-height:86px;color:#efe7f7;font-size:14.500px;line-height:1.27;font-weight:400}.nd b{display:block;font-size:16px;font-weight:800;margin-bottom:3px;line-height:1.15}.nd.av{border-color:#8f7bab}.nd.on{background:#7d1218;border-color:#ff6a4a;color:#fff}.nd.no{color:#a99fb6;border-style:dashed}#tree .two{margin-top:18px}
@media(orientation:landscape){#tree .in{max-width:860px}}
</style>""")
r('<div class="scr" id="miss">','<div class="scr" id="tree"><div class="in"><div class="th"><div class="lh"><h2 id="trn"></h2><b id="trp"></b></div><div id="tabs"></div></div><div id="trl"></div><div class="two"><button class="go" id="trx">Πίσω</button><button class="go alt" id="trr">Από την αρχή</button></div></div></div>\n<div class="scr" id="miss">')
r("'myth','miss']","'myth','miss','tree']");r("||$('miss').classList.contains('on')","||$('miss').classList.contains('on')||$('tree').classList.contains('on')")
r('<p id="mdesc"></p>','<p id="mdesc"></p><button id="lvb"></button>')
r("function miss(){","""let tab=0;const ptsOf=k=>lvOf((sv.xp||{})[k]||0)-((sv.tr||{})[k]||[]).length;
function tree(){show('tree');const k=look,L=(sv.tr=sv.tr||{})[k]=sv.tr[k]||[],p=ptsOf(k),y=$('tree').scrollTop;$('trn').textContent=MON[k].n;$('trp').textContent=p==1?'1 πόντος':p+' πόντοι';
 $('tabs').innerHTML=TN[k].map((b,i)=>`<button class="${i==tab?'on':''}">${b.n}<span>${L.filter(q=>(q/10|0)==i).length} από 10</span></button>`).join('');$('tabs').querySelectorAll('button').forEach((b,i)=>b.onclick=()=>{tab=i;tree();$('tree').scrollTop=0});
 let h='';for(let t=0;t<5;t++){const o=canT(L,tab*10+t*2);h+=`<div class="tr ${o?'op':''}">`;for(let j=0;j<2;j++){const i=tab*10+t*2+j,q=TN[k][tab].l[t*2+j],on=L.includes(i);h+=`<button class="nd ${on?'on':o&&p>0?'av':o?'':'no'}" data-i="${i}" aria-pressed="${on}"><b>${q[0]}</b>${nodeText(k,q[1])}</button>`}h+='</div>'}
 $('trl').innerHTML=h;$('trl').querySelectorAll('.nd').forEach(b=>b.onclick=()=>{const i=+b.dataset.i,l=sv.tr[k];if(l.includes(i)){const r=l.filter(q=>q!=i);if(r.some(q=>!canT(r,q)))return toast('Πάνω σε αυτό στηρίζονται άλλα');sv.tr[k]=r;snd(420,200,.12,.1,'triangle')}else{if(!canT(l,i))return toast('Πάρε πρώτα ένα από το προηγούμενο σκαλί');if(ptsOf(k)<1)return toast(lvOf((sv.xp||{})[k]||0)>19?'Έχεις δώσει και τους 20 πόντους':'Δεν έχεις πόντο. Ανέβα επίπεδο');l.push(i);snd(300,800,.2,.12,'triangle')}save();tree()});
 $('trr').style.opacity=L.length?1:.45;$('tree').scrollTop=y}
$('trx').onclick=()=>menu();$('trr').onclick=()=>{sv.tr[look]=[];save();tree()};$('lvb').onclick=()=>{tab=0;tree();$('tree').scrollTop=0};
function miss(){""")
r("$('rankb').style.display=own?'':'none';","{const x=(sv.xp||{})[k]||0,l=lvOf(x),p=ptsOf(k),e=$('lvb');e.style.display=own?'':'none';e.className=p>0?'pt':'';e.innerHTML=`<span>Επίπεδο ${l}</span><u><i style=\"width:${l>19?100:(x-LVX[l-1])/(LVX[l]-LVX[l-1])*100}%\"></i></u><em>Ικανότητες${p>0?' ('+p+')':''}</em>`}$('rankb').style.display=own?'':'none';if($('how'))$('how').style.display=sv.runs>1?'none':'';")
# ---------- αργή κίνηση στον τελευταίο
r("function tick(dt){","let slm=0,slx=null;function tick(dt){if(slm>0){slm-=dt;dt*=.24}")
r("case'kill':killS(h);","case'kill':killS(h);if(G.on&&!live().some(o=>!o.flee||o.wait>0)&&!live().length){slm=1.25;slx={x:h.x,z:h.z};sfx('drop',.5,.5)}")
r(" if(!window.__nr)ren.render(S,cam);"," szz+=((slm>.15&&!menu?1:0)-szz)*Math.min(1,dt*(slm>0?22:7));if(szz>.01&&slx){const q=new THREE.Vector3(slx.x,1,slx.z),d=q.sub(cam.position);cam.position.addScaledVector(d,.42*szz);cam.position.y-=1.6*szz}\n if(!window.__nr)ren.render(S,cam);")
r("let rs_=1.22;","let szz=0,rs_=1.22;")
# ---------- γεγονότα
r(" case'bite1':",""" case'crit':ring(h.x,h.z,1.6,0xffe070,.25);snd(1500,300,.12,.2,'square');stop=Math.max(stop,.05);break;
 case'miss':snd(500,1300,.1,.09,'triangle');for(let i=0;i<8;i++)part(m.x+R()-.5,1+R(),m.z+R()-.5,(R()-.5)*4,1,(R()-.5)*4,.35,1,0x9a90a8,0);break;
 case'gem':for(let i=0;i<7;i++)part(h.x,1,h.z,(R()-.5)*3,4+R()*2,(R()-.5)*3,.8,1.3,0xbfefff,9);snd(1700,2500,.14,.1,'triangle');break;
 case'snow':ring(m.x,m.z,9,0xdfeaf5,.8);snd(300,120,1.2,.14,'',1);for(let i=0;i<40;i++)part(m.x+(R()-.5)*14,2+R()*3,m.z+(R()-.5)*14,(R()-.5)*7,-1,(R()-.5)*7,1.2,1,0xe8f0f8,1);break;
 case'lost':say(h,pick(['Πάλι εδώ;','Μα… από εδώ δεν έφυγα;','Κάνω κύκλους!']),0,1);break;
 case'forgot':msg('Δεν θυμάται τίποτα');break;
 case'petr':snd(200,90,.2,.15,'square');ring(h.x,h.z,1.2,0xb8b4aa,.3);break;
 case'bite1':""")
r("mon.position.set(m.x,m.y,m.z);const ac0","mon.position.set(m.x,m.y,m.z);if(!menu){if(m.hid>0){mon.visible=T*14%2>1.35;if(R()<.7)part(m.x+R()-.5,R()*2.5,m.z+R()-.5,0,1,0,.5,2.4,0x1a1420,0)}if(G.snow>0&&R()<.9)part(m.x+(R()-.5)*12,3.5,m.z+(R()-.5)*12,2,-2,1,1,.7,0xeef4fa,1);if((t_('bu')||t_('stm')&&m.hp<m.max/3)&&R()<.5){const a=R()*6.28;part(m.x+Math.cos(a)*1.6,.2,m.z+Math.sin(a)*1.6,0,2,0,.5,1.2,0xff7a2a,-1)}}const ac0")
r("</b> για τη φωλιά. Έχεις ${sv.bones}.</p>${","</b> για τη φωλιά. Έχεις ${sv.bones}.</p><p>${G.lv1>G.lv0?`<b>Επίπεδο ${G.lv1}!</b> Έχεις ${ptsOf(G.mon)==1?'έναν πόντο':ptsOf(G.mon)+' πόντους'} για ικανότητες.`:G.lv1>19?'Το τέρας είναι στο επίπεδο 20.':`Επίπεδο ${G.lv1}. Θέλεις λίγη εμπειρία ακόμα για το ${G.lv1+1}.`}</p>${")
r("""<button id="ov2"><b>Φωλιά και τέρατα</b>""","""${ptsOf(G.mon)>0?`<button id="ov3"><b>Ικανότητες</b><span>Έχεις πόντους να δώσεις</span></button>`:''}<button id="ov2"><b>Φωλιά και τέρατα</b>""")
r("$('ov2').onclick=ok(","if($('ov3'))$('ov3').onclick=ok(()=>{look=G.mon;menu();tab=0;tree()});$('ov2').onclick=ok(")
# φωνές τεράτων: art/r.js, τρεις ήχοι στο καθένα
r("function sfx(k,v=1,rate=1,del=0){","""window.RO={};const RB={};{const s=document.createElement('script');s.src='art/r.js';document.head.append(s)}
function loadR(k){if(RB[k]||!RO[k]||!ac)return;RB[k]=[];for(const q of RO[k]){const s=atob(q),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);try{const p=ac.decodeAudioData(u.buffer,b=>RB[k].push(b),()=>{});p&&p.catch&&p.catch(()=>{})}catch(e){}}}
function sfx(k,v=1,rate=1,del=0){if(k=='roar'&&SB&&!mute&&RB[G.mon]&&RB[G.mon].length){const L=RB[G.mon],s=ac.createBufferSource(),g=ac.createGain();if((ACT.roar||0)>2)return;ACT.roar=(ACT.roar||0)+1;s.buffer=v<.45?L.reduce((a,b)=>a.duration<b.duration?a:b):L[R()*L.length|0];s.playbackRate.value=.93+R()*.14;g.gain.value=v*1.1;s.connect(g);g.connect(mst);s.onended=()=>ACT.roar--;s.start(ac.currentTime+del);return}""")
r("ac.resume();initS()}catch(e){}begin()","ac.resume();initS();loadR(sv.mon)}catch(e){}begin()")

r("const NEXT={","const NEXT={") 
r("${G.wave==7?[...new Set(G.next.list","${G.wave==7&&G.next?[...new Set(G.next.list")
