# εικοστό δεύτερο στάδιο: κάθε τέρας ελευθερώνεται στο επίπεδο 1
r("sv.xp[k]=Math.max(sv.xp[k]||0,LVX[clamp(l-1,0,19)]);","sv.xp[k]=sv.xp[k]||0;")
r("sv.xp[WMM[n]]=Math.max(sv.xp[WMM[n]]||0,LVX[wmLv(+n)-1])","sv.xp[WMM[n]]=sv.xp[WMM[n]]||0")
# στάσεις στο μενού: χέρια κάτω και μπροστά, ανάσα, βλέμμα, πού και πού ένα τέντωμα
i=s.index("if(menu){const P={drak:[[-1.2+br*.06");e_="mp.h.rotation.set(...P[2])}}";j=s.index(e_,i)+len(e_)
s=s[:i]+"""if(menu){const b=br*.045,q=Math.sin(T*.6)*.16,u=(T+2)%8,k=u<1.9?Math.sin(u/1.9*3.14):0,P=MPO[curM]||(QD||HEAD.has(curM)?[0,0,0,0,0,0]:[-.45,.1,-.2,-.08,.08,0]);
 mp.l.rotation.set(P[0]+b-k*(P[0]?.75:0),0,P[1]-k*(P[0]?.12:0));mp.r.rotation.set(P[2]-b-k*(P[2]?.55:0),0,P[3]+k*(P[2]?.12:0));mp.h.rotation.set(P[4]-k*.3,P[5]+q*(1-k),0);mp.j.rotation.x+=k*.42;mp.b.rotation.x=.03-k*.07;
 if(curM=='harp'){const w=.62+br*.05-k*.75;mp.l.rotation.set(0,-.55*(1-k),w);mp.r.rotation.set(0,.55*(1-k),-w)}}"""+s[j:]
r("const MV={};\nfunction menu(){","const MV={},MPO={"+open('poses.js').read().strip()+"};\nfunction menu(){")
# η γριά φοράει το σπίτι (babas.py, bab3)
r("d:'Ένα σπίτι με κοτοπόδαρα. Μέσα έχει φούρνο.'","d:'Μια γριά με σιδερένια δόντια. Το σπίτι της το φοράει.'")
r("claw:['Κοτοπόδαρο','claw'","claw:['Μακριά χέρια','claw'")
r("'Μας κλότσησε ένα σπίτι!'","'Τα χέρια της φτάνουν παντού!'")
