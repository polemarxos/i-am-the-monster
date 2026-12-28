import json,sys
k=json.load(open('xk.json'));x=json.loads(sys.argv[1])
if isinstance(x,dict):
    for a,b in x.items():k['xk'][int(a)]=round(k['xk'][int(a)]+b,2)
else:k['xk']=x
json.dump(k,open('xk.json','w'))
