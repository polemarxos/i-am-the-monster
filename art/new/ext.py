import re
G=re.compile('[Ͱ-Ͽἀ-῿]')
def js(src,off):
    i=0;n=len(src);out=[];prev=''
    while i<n:
        c=src[i]
        if c=='/'and src[i+1:i+2]=='/':
            i=src.find('\n',i);i=n if i<0 else i;continue
        if c=='/'and src[i+1:i+2]=='*':i=src.find('*/',i)+2;continue
        if c=='/'and re.search(r'[(,=:\[!&|?{};]$|return$',src[max(0,i-8):i].rstrip()or'('):
            j=i+1;cl=0
            while src[j]!='/'or cl:
                if src[j]=='\\':j+=1
                elif src[j]=='[':cl=1
                elif src[j]==']':cl=0
                j+=1
            i=j+1;continue
        if c in'\'"':
            j=i+1
            while src[j]!=c:j+=2 if src[j]=='\\'else 1
            t=src[i:j+1]
            if G.search(t):out.append((off+i,off+j+1,t))
            i=j+1;continue
        if c=='`':
            j=i+1;d=0;st=[]
            # βρες το τέλος με φωλιασμένα ${}
            def tpl(j):
                while src[j]!='`':
                    if src[j]=='\\':j+=2;continue
                    if src[j:j+2]=='${':j=ex(j+2);continue
                    j+=1
                return j+1
            def ex(j):
                d=0
                while True:
                    q=src[j]
                    if q in'\'"':
                        k=j+1
                        while src[k]!=q:k+=2 if src[k]=='\\'else 1
                        j=k+1;continue
                    if q=='`':j=tpl(j+1);continue
                    if q=='{':d+=1
                    if q=='}':
                        if d==0:return j+1
                        d-=1
                    j+=1
            j=tpl(i+1);t=src[i:j]
            if G.search(t):out.append((off+i,off+j,t))
            i=j;continue
        i+=1
    return out
def ext(s):
    O=[];p=0
    for m in re.finditer(r'<script>([\s\S]*?)</script>',s):
        h=s[p:m.start()]
        if '</style>'in h or 1:
            for q in re.finditer(r'>([^<>]+)<|(?:title|aria-label|content|placeholder|lang)="([^"]*)"',h):
                g=1 if q.group(1)else 2
                if q.group(g)and G.search(q.group(g)):O.append((p+q.start(g),p+q.end(g),q.group(g)))
        O+=js(m.group(1),m.start(1));p=m.end()
    return O
