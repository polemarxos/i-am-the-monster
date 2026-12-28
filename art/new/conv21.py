# εικοστό στάδιο: μιλάει ένας τη φορά, με ένα δευτερόλεπτο κενό
i=s.index("const d_=b=>b.d;let bubs=[],sayT=0;function say(");j=s.index("let msgT;function msg(",i)
s=s[:i]+"""const d_=b=>b.d;let bubs=[];
// TK: ποιος μιλάει τώρα και ως πότε. Σημασία: 1 κουβέντα, 2 αντίδραση, 3 πρέπει να ακουστεί (είσοδος και θάνατος αρχηγού, νίκη)
const GAP_=1000,REST=6000,TK={end:0,pr:0,sp:null,q:null,g:null,rest:new Map},now_=()=>performance.now();
function cutV(){for(const q of VA){q.stop=1;if(q.s)try{q.g.gain.setTargetAtTime(0,ac.currentTime,.03);q.s.stop(ac.currentTime+.15)}catch(e){}}bubs=bubs.filter(b=>b.me||(b.d.remove(),false))}
function bub(o,t,me,id){const d=document.createElement('div');d.className='bub'+(me?' me':'');d.textContent=t;$('say').append(d);bubs=bubs.filter(b=>(me?b.o!==o:b.me)||(b.d.remove(),false));const l=1.4+t.length*.035;bubs.push({o,d,id,me,l,w:0,h:0});return l}
function speak(L){const n=now_(),l=L.t?bub(L.o,L.t,0,L.id):0;TK.pr=L.pr;TK.sp=L.sp;TK.g=G;TK.end=n+Math.max(l*1000,0)+GAP_;if(L.boss)TK.rest.set(L.sp,TK.end-GAP_+REST);if(L.id&&voice(L.id,L.vh,L.keep))TK.end=Math.max(TK.end,n+1500+L.n*75+GAP_)}
function say(o,t,me,pr,id,x){if(me)return bub(o,t,1);x=x||{};const n=now_(),sp=x.sp||o,L={o,t,id,pr:+pr||1,sp,vh:x.vh||o,keep:x.keep,boss:x.sp||isB(o),n:(t||x.txt||'').length,x:n+(pr>2?6000:1200)};if(TK.g!==G){TK.q=null;TK.rest.clear()}
 if(L.boss&&L.pr<3&&n<(TK.rest.get(sp)||0))return;
 if(L.pr>2&&TK.sp===sp&&TK.pr<3&&n<TK.end){cutV();TK.end=n+300}
 if(n>=TK.end&&!TK.q)return speak(L);
 if(L.pr>1&&(!TK.q||TK.q.pr<L.pr))TK.q=L}
function sayQ(){const L=TK.q,n=now_();if(!L)return;if(n>L.x||TK.g!==G||!L.keep&&(L.o.dead||L.o.out)||$('menu').classList.contains('on')){TK.q=null;return}if(n>=TK.end){TK.q=null;speak(L)}}
"""+s[j:]
r("if(VA.length>=(force?3:2))return;const q={h,id};VA.push(q);","const q={h,id,keep:force};VA.push(q);")
r("s.onended=off;s.start();const u=bubs.find(o=>o.id==id);if(u)u.l=Math.max(u.l,b.duration+.3)};","s.onended=off;s.vc=id;s.start();const u=bubs.find(o=>o.id==id);if(u)u.l=b.duration+.35;TK.end=now_()+b.duration*1000+GAP_};")
r("if(VB[id])return go(VB[id]);","if(VB[id])return go(VB[id]),1;")
r("p&&p.catch&&p.catch(off)}catch(e){off()}}","p&&p.catch&&p.catch(off)}catch(e){off()}return 1}")
r("function hush(h){","function hush(h){if(!h){TK.q=null;TK.end=now_()+GAP_}else if(TK.sp===h&&TK.pr<3&&now_()<TK.end)TK.end=Math.min(TK.end,now_()+GAP_);")
r("if(!say(h,l[1],0,force,l[0]))return;voice(l[0],h,force)}","say(h,l[1],0,k=='win'||isB(h)&&(k=='in'||k=='ret')?3:force?2:1,l[0])}")
r("voice(l[0],h,1);const u=VA[VA.length-1];if(u&&u.id==l[0])u.keep=1}","say(h,'',0,3,l[0],{keep:1,txt:l[1]})}")
r("if(say(o,l[1],0,1,l[0]))voice(l[0],{x:0,z:-7},1)}","say(o,l[1],0,k=='in'||k=='die'||k=='win'?3:p||1,l[0],{sp:g.k,vh:{x:0,z:-7},keep:k=='die'})}")
r("function gsay(k){","function gsay(k,p){")
r("setTimeout(()=>gsay('hit'),1700)","setTimeout(()=>gsay('hit',2),1700)")
r(" sayT-=dt;const v="," sayQ();const v=")
r("if(!L)return;const l=pick(L);const o={c:'boss'","if(!L)return;const U=g.said=g.said||[],F=L.filter(q=>!U.includes(q[0])),l=pick(F.length?F:L);if(!F.length)for(const q of L)U.splice(U.indexOf(q[0]),1);U.push(l[0]);const o={c:'boss'")
