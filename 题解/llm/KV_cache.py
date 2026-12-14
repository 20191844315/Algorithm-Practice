import math
import torch
import torch.nn as nn
import torch.nn.functional as f

class KVCacheAttention(nn.Module):
    def __init__(self,d_model,n_head):#与MHA一样
        super().__init__()

        self.n_head =n_head
        self.d_model=d_model
        self.d_head=d_model//n_head

        self.q=nn.Linear(d_model,d_model)
        self.k=nn.Linear(d_model,d_model)
        self.v=nn.Linear(d_model,d_model)
        self.o=nn.Linear(d_model,d_model)

    def forward(self,x,cache=None):
        b,n,d=x.shape
        h=self.n_head

        q=self.q(x).reshape(b,n,h,self.d_head).transpose(1,2)
        k=self.k(x).reshape(b,n,h,self.d_head).transpose(1,2)
        v=self.v(x).reshape(b,n,h,self.d_head).transpose(1,2)
        
        if cache is None:
            out =f.scaled_dot_product_attention(q,k,v,is_causal=True)
        else :
            past_k,past_v=cache
            k=torch.cat([past_k,k],dim=2)
            v=torch.cat([past_v,v],dim=2)
            out =f.scaled_dot_product_attention(q,k,v)
        out=out.transpose(1,2).reshape(b,n,d)

        return self.o(out) ,(k,v)

#测试
model = KVCacheAttention(512, 8)

# Prefill：输入100个Token
x = torch.randn(1, 100, 512)
out, cache = model(x)

# Decode：输入1个新Token
x = torch.randn(1, 1, 512)
out, cache = model(x, cache)