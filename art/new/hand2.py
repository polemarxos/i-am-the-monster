import re
s=open('hand.py').read()
s=s.replace("/tmp/hand.jpg","/tmp/hand2.jpg").replace("((2,'l'),(4 if k=='typh' else 3,'r'))","((2,'l'),(3,'l'))").replace("(240*10,493*2)","(720*3,1480)").replace("o.paste(m.resize((240,493)),(i//2*240,i%2*493))","o.paste(m.crop((0,330,360,700)).resize((720,740)),(i//2*720,i%2*740))").replace("go(25)}","go(25);document.getElementById('btns').style.opacity=0}")
open('hand2x.py','w').write(s)
