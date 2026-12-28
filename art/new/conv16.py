# δέκατο πέμπτο στάδιο: πιο δύσκολο. Οι εχθροί χτυπάνε πιο δυνατά και πιο γρήγορα, και η φήμη σου φέρνει καλύτερους
r("const canT=(L,i)=>","""// φήμη: ανεβαίνει όταν νικάς εύκολα, πέφτει όταν χάνεις. Κάθε βαθμός φέρνει πιο δυνατούς ήρωες και 4% πιο πολλά κόκαλα
const fm_=()=>Math.max(-5,Math.min(20,sv.fm||0)),FMK=.45,fame=()=>{const o=fm_();if(!sv.own)return;const q=G.m.hp/G.m.max;sv.fm=Math.max(-5,Math.min(20,o+(G.win?q>.6?1:q>.3?.5:0:-1)));G.fmd=sv.fm-o;if(G.win)G.bones*=1+.04*Math.max(0,o)},fmT=()=>{const f=Math.floor(fm_());return f<0?'Φήμη 0':'Φήμη '+f},fmW=()=>G.fmd?`<p><b>${fmT()}.</b> ${G.fmd>0?'Νίκησες εύκολα, άρα θα στείλουν πιο δυνατούς. Κι εσύ παίρνεις πιο πολλά κόκαλα.':'Νομίζουν ότι σε ξεπέρασαν. Οι επόμενοι θα είναι λίγο πιο εύκολοι.'}</p>`:'';
const canT=(L,i)=>""")
s=s.replace("(1+.055*(G.rank+xk()))","(1+.055*G.rank+DXK*xk())")
r("xk=()=>G.xk||0;","xk=()=>G.xk||0,DXK=.085;")
r("function bankM(){if(G.banked)return;G.banked=true;","function bankM(){if(G.banked)return;G.banked=true;fame();")
r("function bank(){if(G.banked)return;G.banked=true;","function bank(){if(G.banked)return;G.banked=true;if(G.dg!==undefined)fame();")
s=s.replace("G.xk=XK[n]+3.5*cy_();","G.xk=XK[n]+3.5*cy_()+FMK*fm_();").replace("G.xk=XK[27]+3.5*cy_();","G.xk=XK[27]+3.5*cy_()+FMK*fm_();")
r("G.xk=DK[G.dg];","G.xk=DK[G.dg]+FMK*fm_();")

r("h.cd-=dt*(h.song>0?1.5:1);","h.cd-=dt*(h.song>0?1.5:1)*(1+.03*Math.max(0,Math.min(14,xk())));")
r("wmLv=n=>cy_()?20:1+Math.floor(n*.7)","wmLv=n=>cy_()?20:Math.min(20,1+Math.round(n*.85))")
# παρέες στον δρόμο: δύο ως τρεις ομάδες, αρχηγοί με φρουρά
def lst(n,a,goal=None):
    global s
    i=s.index("WM=[['v',");L=[m for m in __import__('re').finditer(r"\['([vfbcg])','",s[i:i+9000])];p=i+L[n].start();q=s.index("]",s.index(",[",p));x=s.index(",[",p)
    s=s[:x]+",["+",".join("'%s'"%w for w in a.split())+"]"+s[q+1:]
    if goal:
        y=s.index("'",q-0);s=s[:x]+s[x:].replace(__import__('re').search(r"\],'([^']+)'",s[x:]).group(0),"],'"+goal+"'",1)
lst(1,'war war arc war');lst(2,'boss war arc');lst(4,'war arc thf war arc');lst(5,'dig war arc heal');lst(7,'war mag arc heal war arc','k')
lst(10,'war hun arc war kam');lst(11,'ros war hun arc');lst(13,'war kam arc heal war arc');lst(14,'the war war arc');lst(16,'thf war bar arc war hun');lst(19,'kni war heal arc war mag');lst(20,'beo kni war arc');lst(22,'hun war kni war bar mag','n');lst(23,'vid war hun mag heal');lst(25,'kni war mag heal arc war hun')
r("W[0]=='b'?(r>1?[g]:[]):r<1?[]:r<6?[g.slice(1)]:[g.slice(1),g.slice(0,-1)]","W[0]=='b'?[g]:r<1?[g.slice(1)]:r<3?[g,g.slice(1)]:[g,g.concat(r>5?['kni']:['war'])]")
r("W[0]=='b'&&r>1?W[3].slice(1).concat(r>5?['war','arc']:['war']):W[3].slice()","W[0]=='b'?W[3].slice(1).concat(r>2?['war','arc','thf']:['war']):W[3].slice()")
r("if(b)h.hp=h.max=h.max*(1/(HPK*(1+HPN*4)*.6));","if(b)h.hp=h.max=h.max*(1/(HPK*(1+HPN*4)*.6))*1.6;")
r("Ψάχνουν τον δρόμο. Βοήθησέ τους να μην τον βρουν.","Ψάχνουν τον δρόμο. Μην αφήσεις κανέναν να τον βρει.")
r("if(G.vil.cas)heal(G.m.max*(b.k=='cwa'?.07:.15));","if(G.vil.cas)heal(G.m.max*(b.k=='cwa'?.03:.08));")

r("function story(mon,i){fresh(mon,0);","function story(mon,i){fresh(mon,0);G.xk=.5*(lvOf((sv.xp||{})[mon]||0)-1)+1.5*starOf(mon)+FMK*.5*fm_();")
_n=s.count("${stg(G.lv1)>stg(G.lv0)?'<p><b>Το τέρας σου μεγάλωσε!</b></p>':''}")
r("${stg(G.lv1)>stg(G.lv0)?'<p><b>Το τέρας σου μεγάλωσε!</b></p>':''}","${fmW()}${stg(G.lv1)>stg(G.lv0)?'<p><b>Το τέρας σου μεγάλωσε!</b></p>':''}")
r("${G.newRank?`<p><b>Άνοιξε ο βαθμός","${fmW()}${G.newRank?`<p><b>Άνοιξε ο βαθμός")
r("+Math.min(28,d)+' από 28';","+Math.min(28,d)+' από 28, '+fmT();")
r("Object.keys(c).length+' από 9';","Object.keys(c).length+' από 9, '+fmT();")
r("if(!sv.v13&&sv.runs){","if(!sv.v14){sv.v14=1;if((sv.wm||0)>5||sv.cy)sv.fm=2}if(!sv.v13&&sv.runs){")
