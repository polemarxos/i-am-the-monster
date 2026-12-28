s=open('index.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
r("const tri=(m,key,t,s,k,o={})=>fxm(m,key,q=>{q.uniforms.nt={value:NT[t]};",open('star.js').read().split('let ST=')[0].split('\n',1)[1]+"const tri=(m,key,t,s,k,o={})=>fxm(m,key,q=>{q.uniforms.nt={value:NT[t]};q.uniforms.sS=SU.s;q.uniforms.sM=SU.m;q.uniforms.sT=SU.t;")
r("uniform sampler2D nt;varying vec3 vO;varying vec3 vNo;varying mat3 vNM;vec3 tN;float tH;'","uniform sampler2D nt;uniform float sS;uniform float sM;uniform float sT;varying vec3 vO;varying vec3 vNo;varying mat3 vNM;vec3 tN;float tH;float gN;float gB;float gC;'")
r("tH;${o.col||''}}`)","tH;${o.col||''}}`+SFX_C)")
r("*(tH-.5),.05,1.);`)","*(tH-.5),.05,1.)*(1.-.48*gB);`)")
r("o.em||RIM('.30,.38,.62','4.',o.rim||'.12'))})","(o.em||RIM('.30,.38,.62','4.',o.rim||'.12'))+SFX_E)})")
r("let curM='',wantM='';","let ST="+open('star.js').read().split('let ST=')[1]+"let curM='',wantM='';")
r("const hairM=(m,key,em)=>fxm(m,key,q=>{q.fragmentShader=q.fragmentShader","const hairM=(m,key,em)=>fxm(m,key,q=>{q.uniforms.sS=SU.s;q.uniforms.sM=SU.m;q.fragmentShader=q.fragmentShader.replace('#include <common>','#include <common>\\nuniform float sS;uniform float sM;').replace('#include <color_fragment>','#include <color_fragment>\\n'+SFX_H)")
r("mon.position.set(0,0,-4.4);","mon.position.set(0,-.25,-5.7);")
open('mock.html','w').write(s)
