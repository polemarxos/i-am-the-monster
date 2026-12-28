import pickle
from PIL import Image,ImageDraw,ImageFont
F=lambda z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',z)
L=lambda f:[Image.frombytes('RGB',z,b) for z,b in pickle.load(open(f,'rb'))]
a,b,c=L('/tmp/a.pkl'),L('/tmp/b.pkl'),L('/tmp/c.pkl');T=['1. Αίμα','2. Κόλαση','3. Θεοφάγος'];S=['Γδέρνεται ζωντανό','Καίγεται από μέσα','Φοράει ό,τι έφαγε από τους θεούς']
for k in range(3):
    I=a[k*6:k*6+6]+b[k*5:k*5+5]+[c[k]];N=['Τώρα']+['★'*i for i in range(1,6)]+['Μινώταυρος','Λερναία Ύδρα','Κέρβερος','Κράκεν','Μέδουσα','Φενρίρ'];cw,ch=470,430
    o=Image.new('RGB',(3*cw,4*(ch+44)+190),(14,9,12));d=ImageDraw.Draw(o);d.text((24,46),T[k],font=F(46),fill=(255,90,70),anchor='lm');d.text((24,98),S[k],font=F(26),fill=(240,225,190),anchor='lm')
    for i,m in enumerate(I):
        y=130+i//3*(ch+44)+(60 if i>5 else 0);x=i%3*cw;w,h=m.size
        if i==6:d.text((24,y-26),'Με 5 αστέρια:',font=F(28),fill=(255,90,70),anchor='lm')
        o.paste(m.crop((0,0,w,int(w*ch/cw))).resize((cw-6,ch-6),3),(x+3,y+3));d.text((x+cw/2,y+ch+16),N[i],font=F(26),fill=(255,205,80) if '★' in N[i] else (240,225,190),anchor='mm')
    o.save(f'/tmp/metamorfosi-{k+1}.jpg',quality=88)
