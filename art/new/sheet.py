import pickle
from PIL import Image,ImageDraw,ImageFont
import glob
F=lambda z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',z)
ST=['1. ΑΙΜΑ: γδέρνεται ζωντανό','2. ΚΟΛΑΣΗ: καίγεται από μέσα','3. ΘΕΟΦΑΓΟΣ: φοράει ό,τι έφαγε από τους θεούς']
def sheet(f,C,cols,out,cx):
    I=[Image.frombytes('RGB',z,b) for z,b in pickle.load(open(f,'rb'))];w,h=I[0].size;cw,ch=440,470;o=Image.new('RGB',(C*cw,3*(ch+64)+46),(14,9,12));d=ImageDraw.Draw(o)
    for c,t in enumerate(cols):d.text((c*cw+cw/2,24),t,font=F(24),fill=(240,225,190),anchor='mm')
    for i,m in enumerate(I):
        r,c=divmod(i,C);y=46+r*(ch+64);
        if not c:d.text((16,y+34),ST[r],font=F(30),fill=(255,90,70),anchor='lm')
        t=m.crop((0,0,w,int(w*ch/cw)));o.paste(t.resize((cw-6,ch-6),3),(c*cw+3,y+64))
    o.save(out,quality=90)
sheet('/tmp/a.pkl',6,['Τώρα','★','★★','★★★','★★★★','★★★★★'],'/tmp/metamorfosi-teras.jpg',0)
sheet('/tmp/b.pkl',5,['Μινώταυρος ★5','Λερναία Ύδρα ★5','Κέρβερος ★5','Κράκεν ★5','Μέδουσα ★5'],'/tmp/metamorfosi-alla-terata.jpg',0)
