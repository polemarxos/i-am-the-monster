import subprocess,sys,os
from music import VC,HC
def R(*a):subprocess.run(['ffmpeg','-y','-loglevel','error',*a],check=True)
SH=('eyes','loom','mons','burn','god','inf','city')
os.makedirs('out',exist_ok=True)
for o in sys.argv[1]:
    CU=VC if o=='v' else HC;W,H=(1080,1920) if o=='v' else (1280,720)
    for l in sys.argv[2].split(','):
        V=[];A=[];t=0;caps=[];I=[]
        for k,d in CU:
            if k=='card':
                R('-framerate','30','-i',f't/{o}_{l}_card.png','-vf',f'scale={W}:{H},format=yuv420p,loop=-1:1,trim=duration={d},fade=in:0:8:color=white','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',f'c/{o}_{l}_card.mp4');V.append(f'c/{o}_{l}_card.mp4');R('-f','lavfi','-i',f'anullsrc=r=44100:cl=stereo:d={d}',f'c/{o}_{l}_card.wav');A.append((f'c/{o}_{l}_card.wav',d))
            else:
                L='el' if k in SH else l
                for j in ([f'm{i}' for i in range(8)] if k=='mons' else [k]):
                    p=f'c/{o}_{L}_{j}';V.append(p+'.mp4');A.append((p+'.wav',(.5 if j!='m7' else 1) if k=='mons' else d))
                if k not in('door','fight'):caps.append((f't/{o}_{l}_{k}.png',t+(.9 if k=='eyes' else .12),t+d-(.15 if k=='eyes' else 0)))
            t+=d
        open('l.txt','w').write(''.join(f"file '{os.path.abspath(v)}'\n" for v in V));open('la.txt','w').write('')
        # ήχος: κάθε κομμάτι με μικρό σβήσιμο στις άκρες
        q=0;W_=[]
        for k,d in CU:
            for a,b in {'door':[(.1,3.2)],'fight':[(.1,2),(2.5,4.4)],'flee':[(.05,2.4)],'shield':[(.8,2.9)],'xar':[(.3,4.3)]}.get(k,[]):W_.append((q+a,q+b))
            q+=d
        vol='0.62*(1-0.62*min(1,'+'+'.join(f'min(1,max(0,min((t-{a:.2f})/0.15,({b:.2f}-t)/0.3)))' for a,b in W_)+'))';vol=vol.replace(',','\\,')
        fa=''.join(f"[{i}:a]atrim=0:{d},apad=whole_dur={d},afade=in:d=0.01,afade=out:st={d-.06}:d=0.06[a{i}];" for i,(p,d) in enumerate(A))+''.join(f'[a{i}]' for i in range(len(A)))+f'concat=n={len(A)}:v=0:a=1,asplit[s][k];[{len(A)}:a]volume={vol}:eval=frame[m];[m][k]sidechaincompress=threshold=0.09:ratio=3.2:attack=12:release=260[md];[s]volume=1.05[sv];[sv][md]amix=2:normalize=0,alimiter=limit=0.9,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000[o]'
        R(*sum((['-i',p] for p,_ in A),[]),'-i',f'mus_{o}.wav','-filter_complex',fa,'-map','[o]','-t',str(t),f'out/{o}_{l}.wav')
        if 'snd' in sys.argv:
            R('-i',f'out/{o}_{l}.mp4','-i',f'out/{o}_{l}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',f'out/n.mp4');os.replace('out/n.mp4',f'out/{o}_{l}.mp4');continue
        fc=f'[0:v]fps=30,scale={W}:{H},setsar=1[b0];';ii=[]
        for i,(p,a,b) in enumerate(caps):
            ii+=['-loop','1','-framerate','30','-t',str(t),'-i',p];fc+=f'[{i+1}:v]format=rgba,fade=in:st={a}:d=0.12:alpha=1,fade=out:st={b-.1}:d=0.1:alpha=1[c{i}];[b{i}][c{i}]overlay=enable=\'between(t,{a},{b})\':format=auto[b{i+1}];'
        fc+=f'[b{len(caps)}]fade=in:0:10,format=yuv420p[v]'
        R('-f','concat','-safe','0','-i','l.txt',*ii,'-i',f'out/{o}_{l}.wav','-filter_complex',fc,'-map','[v]','-map',f'{len(caps)+1}:a','-c:v','libx264','-preset','medium','-crf','19' if o=='v' else '23','-profile:v','high','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(t),f'out/{o}_{l}.mp4');print(o,l,t,os.path.getsize(f'out/{o}_{l}.mp4')/1e6)
