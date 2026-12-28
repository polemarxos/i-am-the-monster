# eng(s): η αγγλική σελίδα από την ελληνική. Κείμενα στο en/
import re,json,glob
D='/home/claude/teras2/en/';GR=re.compile('[Ͱ-Ͽἀ-῿]')
K=json.load(open(D+'k.json'));T={}
for f in 'ab':
    for l in open(D+f+'.txt'):
        i,_,v=l.rstrip('\n').partition('\t');k=K[int(i)];T[k[1:-1] if k[0]in'\'"' else k]=v
br=[l.strip().split('|') for l in open(D+'t.txt') if l.strip()];trees=[k[1:-1] for k in K if k.startswith("'")and k.count('=')>=10 and '|' in k];assert len(br)==len(trees)==72,(len(br),len(trees))
for k,b in zip(trees,br):
    p=k.split('|');assert len(b)==len(p)==11,b
    T[k]='|'.join([b[0]]+[n+'='+q.split('=')[1] for n,q in zip(b[1:],p[1:])])
for f in glob.glob('/home/claude/vo/lines*.json'):
    for l in json.load(open(f)):T[l['el']]=l['en']
T.update(json.load(open(D+'x.json')))
P=sorted((tuple(x) for x in json.load(open(D+'p.json'))),key=lambda x:-len(x[0]))
def eng(s,miss=None):
    import importlib.util;sp=importlib.util.spec_from_file_location('ext','/home/claude/teras2/ext.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    for a,b,t in reversed(m.ext(s)):
        q=t[0] if t[0]in'\'"' and a and t[-1]==t[0] else '';c=t[1:-1] if q else t
        c0=c.replace('\\'+q,q) if q else c
        if q and c0 in T:n=q+T[c0].replace('\\','\\\\').replace(q,'\\'+q).replace('\n','\\n')+q
        elif not q and c in T:n=T[c]
        else:
            n=t
            for x,y in P:n=n.replace(x,y)
            if GR.search(n):
                if miss is not None:miss.append(n)
        s=s[:a]+n+s[b:]
    s=s.replace('<html lang="el">','<html lang="en">').replace('<button id="lang">English<','<button id="lang">Ελληνικά<').replace(".replace(/^Ο /,'').replace(/^Η /,'')",".replace(/^The /,'the ')").replace(".replace('Ο ','ο ')","")
    s=s.replace(".replace('.',',')",'')
    s=re.sub(r'VOK=\[[^\]]*\]','VOK='+json.dumps(sorted(re.search(r'v_(\w+)\.js',f).group(1) for f in glob.glob('/home/claude/teras2/art/en/v_*.js'))),s)
    s=s.replace("'art/v_'","'art/en/v_'")
    return s.replace('«','“').replace('»','”')
if __name__=='__main__':
    M=[];s=eng(open('/home/claude/teras2/index.html').read(),M);open('/home/claude/teras2/en.html','w').write(s);print('λείπουν',len(M));[print(re.findall("[^<>`]{0,25}[Ͱ-Ͽἀ-῿][^<>`]{0,60}",x) if len(x)>700 else x,'\n--') for x in M]
