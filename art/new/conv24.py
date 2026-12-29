# εικοστό τρίτο στάδιο: οι εξεγέρσεις έχουν αρχηγό και είναι υποχρεωτικές
r("function wmRise(){","""// αρχηγός της εξέγερσης: όποιος σου ξέφυγε παλιά, αλλιώς κάποιος που σε θυμάται
const wmRs=()=>Object.keys(sv.wr||{}).map(Number),rebA=(L,q)=>(L.c=='heal'?(q?'Η ':'η '):(q?'Ο ':'ο '))+L.nm;
function rebL(n){const w=sv.wr[n];if(w&&w.c)return w;let L;if(sv.ret&&sv.ret.c!='kam'){L={c:sv.ret.c,nm:sv.ret.nm,n:sv.ret.n||1,old:1};sv.ret=null}else{const c=['war','arc','hun','mag','thf'][R()*5|0];L={c,nm:NMS[c][R()*NMS[c].length|0],n:1}}L.rb=1;return sv.wr[n]=L}
function rebS(n){const L=rebL(n),h=G.vil?put_(L.c,{x:0,z:G.vil.city!==undefined?-1.5:-2}):(()=>{const h=mkh(L.c);G.H.push(h);h.x=0;h.z=-Z-1.2;return h})();h.hp=h.max=CLS[L.c].hp*HPK*(1+.17*xk())*(2.3+.2*Math.min(4,L.n));h.sp*=1.1;h.raised=0;h.coward=false;h.gear=null;h.dg=0;h.wait=1.4;h.rv=L;ev('reb',{h})}
function wmRise(){""")
r("Object.keys(sv.wr).length>2)return-1;","Object.keys(sv.wr).length>0)return-1;")
r("sv.wr[q]=1;return q}","sv.wr[q]=1;rebL(q);return q}")
r("if(L[1]){G.wx=L[1];G.wxt=3;ev('wx')}return}\n","if(L[1]){G.wx=L[1];G.wxt=3;ev('wx')}if(rb)rebS(n);return}\n")
r("G.next.gear[j]=AK[(n+j)%4]});wave()}\nconst KX","G.next.gear[j]=AK[(n+j)%4]});wave();if(rb)rebS(n)}\nconst KX")
r("if(h.rv){G.bones+=8+4*h.rv.n;sv.ret=null;G.sworn=null;st('ret');","if(h.rv){G.bones+=8+4*h.rv.n;if(h.rv.rb)panic(h.x,h.z,40,1);else{sv.ret=null;G.sworn=null}st('ret');")
r("case'vwin':","case'reb':{const L=e.h.rv;msg(rebA(L,1)+' τους ξεσήκωσε!',2200);setTimeout(()=>talk(e.h,'ret',1),1500);break}case'vwin':")
# ο χάρτης ανοίγει πάνω της, και δεν προχωράς πριν την πνίξεις
r("wmS=up>=0?up:from!==undefined&&from>=d?Math.min(27,d):Math.min(27,Object.keys(sv.wr||{}).length&&d>27?+Object.keys(sv.wr)[0]:d);","wmRs().forEach(rebL);save();wmS=up>=0?up:wmRs().length?wmRs()[0]:Math.min(27,d);")
r("lk=wmS>d,lv=","bl=!rb&&wmS>=d&&wmRs().length>0,lk=wmS>d||bl,lv=")
r("${rb?'Ξέχασαν τι τους έκανες. Θύμισέ τους το.':W[2]}</p>","${rb?`<b>${rebA(rebL(wmS),1)}</b> ${sv.wr[wmS].old?'σου είχε ξεφύγει, με μια ουλή. Γύρισε και τους ξεσήκωσε.':'τους ξεσήκωσε.'} Όσο κρατάει η εξέγερση δεν μπορείς να προχωρήσεις στον χάρτη.`:bl?`Πίσω σου έχει εξέγερση. Πνίξε την πρώτα: <b>${WM[wmRs()[0]][1]}</b>.`:W[2]}</p>")
r("${lk?'Κλειδωμένο':","${bl?'Πρώτα η εξέγερση':lk?'Κλειδωμένο':")
r("${d>27?`<button id=\"wmcy\">","${d>27&&!wmRs().length?`<button id=\"wmcy\">")
r("toast('Ξεσηκώθηκαν: '+WM[up][1])","toast('Εξέγερση: '+WM[up][1])")
r("'Εξέγερση! Σε περιμένουν'","'Εξέγερση! Πνίξε την για να προχωρήσεις'")
r("G.rb?'Όσοι ξεσηκώθηκαν ξάπλωσαν πάλι. Για πάντα.'","G.rb?'Όσοι ξεσηκώθηκαν ξάπλωσαν πάλι. Για πάντα. Ο δρόμος άνοιξε.'")
r("rb=wmReb(n)?2:0;","rb=wmReb(n)?1:0;")
# στόχος κάθε εξέγερσης είναι ο αρχηγός της
r("G.st_=Object.assign(goal(W[4]+(","G.st_=Object.assign(goal((rb?'b':W[4])+(")
r("if(!G.B.some(b=>HB(b)&&!b.dead)&&!(V.cas&&","if(!G.B.some(b=>HB(b)&&!b.dead)&&!live().some(h=>h.rv&&h.rv.rb)&&!(V.cas&&")
r("g:'Φάε έναν θεό'}[W[0]]||gText(goal(W[4]),k)","g:'Φάε έναν θεό'}[W[0]]?{v:'Κάψε και τα 8 κτίρια',c:'Πέρνα τα τείχη, κάψε την αγορά, φάε τον βασιλιά',g:'Φάε έναν θεό'}[W[0]]+(rb?', φάε και τον αρχηγό τους':''):gText(goal(rb?'b':W[4]),k)")
r("if(h.rv){talk(h,'ret',1);","if(h.rv&&h.rv.rb){if(h.rv.old)talk(h,'ret',1)}else if(h.rv){talk(h,'ret',1);")
r("setTimeout(()=>talk(e.h,'ret',1),1500);break}","break}")
