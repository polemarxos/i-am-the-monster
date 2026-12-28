# λιγότερη μνήμη στο φόρτωμα: οι πίνακες φτιάχνονται κατευθείαν σε bfloat16
import torch,torch.nn as nn
B=torch.bfloat16
def patch(c):
    o=c.__init__
    def f(self,*a,**k):
        big=len(a)>1 and isinstance(a[0],int)and a[0]*a[1]>2e5 or k.get('in_features',0)*k.get('out_features',0)>2e5
        if big and k.get('dtype') is None:k['dtype']=B
        o(self,*a,**k)
    c.__init__=f;c.reset_parameters=lambda self:None if self.weight.numel()>2e5 else R[c](self)
R={c:c.reset_parameters for c in(nn.Linear,nn.Embedding)}
for c in R:patch(c)
_l=nn.Module.load_state_dict
def lsd(self,sd,strict=True,assign=False):
    big=len(sd)>200 and any(k.startswith('base_lm')for k in sd)
    if big:print({str(v.dtype)for v in sd.values()},flush=True)
    return _l(self,sd,strict=strict,assign=big or assign)
nn.Module.load_state_dict=lsd
