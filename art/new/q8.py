# οι δύο γλωσσικοί πίνακες σε int8: μισή μνήμη, πιο γρήγορα
import torch,torch.nn as nn,gc
from torch.ao.nn.quantized.dynamic import Linear as QL
torch.backends.quantized.engine='x86'
class W(nn.Module):
    def __init__(s,l):
        super().__init__();f=nn.Linear(l.in_features,l.out_features,bias=l.bias is not None,dtype=torch.float32);f.weight=nn.Parameter(l.weight.detach().float(),requires_grad=False)
        if l.bias is not None:f.bias=nn.Parameter(l.bias.detach().float(),requires_grad=False)
        f.qconfig=torch.ao.quantization.per_channel_dynamic_qconfig;s.q=QL.from_float(f);s.weight=torch.empty(0,dtype=torch.bfloat16)
    def forward(s,x):return s.q(x.float()).to(x.dtype)
def go(m):
    for lm in(m.base_lm,m.residual_lm):
        for n,c in list(lm.named_modules()):
            if isinstance(c,nn.Linear)and c.weight.numel()>2e5:
                p=lm.get_submodule(n.rsplit('.',1)[0])if'.'in n else lm;setattr(p,n.rsplit('.',1)[-1],W(c));del c
        gc.collect()
