from playwright.sync_api import sync_playwright
import base64,glob
F='/home/claude/i-am-the-monster/web/fonts/'
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
css=''
for fam,k,ws in(('X','sofia-sans-extra-condensed',(900,)),('S','sofia-sans',(400,600,800))):
    for w in ws:
        for sub,u in(('greek','U+0370-03FF,U+1F00-1FFF'),('latin','U+0000-036F,U+2000-22FF')):css+=f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/woff2;base64,{b(F+k+'-'+sub+'-'+str(w)+'-normal.woff2')});unicode-range:{u}}}"
ic='data:image/png;base64,'+b('/home/claude/i-am-the-monster/art/app-icon.png')
C={'eyes':('Δεν είσαι ο ήρωας.','You are not the hero.'),'loom':('Είσαι το τελικό boss.','You are the final boss.'),'flee':('Αν σου ξεφύγει ένας…','If one gets away…'),'shield':('…οι επόμενοι ξέρουν<br>πώς πολεμάς.','…the next ones know<br>how you fight.'),'mons':('24 τέρατα','24 monsters'),'map':('Πάρε όλο τον κόσμο.','Take the whole world.'),'burn':('Κάψε τα χωριά τους.','Burn their villages.'),'city':('Φόρα το στέμμα τους.','Wear their crown.'),'god':('Φάε τους θεούς τους.','Eat their gods.'),'inf':('Ξαναγεννήσου στη φωτιά.','Be reborn in fire.'),'xar':('Κατέβα ως τον Χάρο.','Go down to Death himself.')}
with sync_playwright() as p:
    br=p.chromium.launch()
    for o,(W,H) in(('v',(1080,1920)),('h',(1920,1080))):
        g=br.new_page(viewport={'width':W,'height':H})
        for li,l in enumerate(('el','en')):
            for k,v in C.items():
                if o=='v' and k in('map','city','inf','xar'):continue
                t=v[li]
                if o=='h':t=t.replace('<br>',' ')
                top=o=='v' or k in('flee','shield','xar','eyes0')
                pos=('top:71.5%' if k in('flee','shield') else 'top:67%') if o=='v' else ('bottom:24%' if k=='xar' else 'bottom:19%' if k in('flee','shield') else 'bottom:8%')
                if o=='v' and k in('eyes','loom'):pos='top:63%'
                sz=(200 if k=='mons' else 118 if k in('flee','shield') else 150) if o=='v' else (170 if k=='mons' else 104 if k in('flee','shield','xar') else 122)
                g.set_content(f"<style>{css}body{{margin:0;background:transparent}}div{{position:absolute;left:5%;right:5%;{pos};text-align:center;font:900 {sz}px/.95 X;color:#fff;text-wrap:balance;letter-spacing:.2px;text-shadow:0 0 34px #000d,0 5px 18px #000,0 2px 3px #000}}</style><div>{t}</div>");g.evaluate("document.fonts.ready");g.wait_for_timeout(80)
                g.screenshot(path=f't/{o}_{l}_{k}.png',omit_background=True)
            T=('Εγώ είμαι<br>το τέρας','I Am<br>the Monster')[li];A=('Δωρεάν για Android','Free for Android')[li];B=('Χωρίς διαφημίσεις. Παίζεται χωρίς ίντερνετ.','No ads. Plays offline.')[li]
            if o=='v':h=f"<img src='{ic}' style='width:760px'>"+(f"<h1>{T}</h1>" if l=='el' else '')+f"<b>{A}</b><p>{B}</p><u>polemarxos.github.io</u>";st="flex-direction:column;padding:0 60px 260px;text-align:center"
            else:h=f"<img src='{ic}' style='width:700px'><section>"+(f"<h1>{T}</h1>" if l=='el' else '')+f"<b>{A}</b><p>{B}</p><u>polemarxos.github.io</u></section>";st="gap:90px;padding:0 90px"
            fs=1 if o=='h' else 1.05
            g.set_content(f"<style>{css}*{{box-sizing:border-box}}body{{margin:0;width:{W}px;height:{H}px;background:radial-gradient(circle at {'50% 38%' if o=='v' else '30% 50%'},#4a0a0c,#14060a 48%,#060305 80%);display:flex;align-items:center;justify-content:center;{st};color:#fff}}h1{{font:900 {int(168*fs)}px/.9 X;margin:{'36px 0 20px' if o=='v' else '0 0 34px'}}}b{{display:block;font:800 {int((66 if l=='el' else 84)*fs)}px/1.1 S;{'margin-top:44px' if o=='v' and l=='en' else ''}}}p{{font:400 {int((38 if l=='el' else 46)*fs)}px/1.3 S;color:#d8c8c4;margin:16px 0 34px}}u{{display:inline-block;text-decoration:none;background:#d8322c;border-radius:18px;padding:16px 34px;font:800 {int(48*fs)}px/1.1 S}}</style>{h}")
            g.evaluate("document.fonts.ready");g.wait_for_timeout(200);g.screenshot(path=f't/{o}_{l}_card.png')
    br.close()
