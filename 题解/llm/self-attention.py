import math
import torch
import torch.nn as nn
import torch.nn.functional as F

class SelfAttention(nn.Module):
    def __init__(self,d_model):
        super().__init__()

        self.d_model = d_model    
        self.w_q==nn.linear(d_model,d_model)
        self.w_k==nn.linear(d_model,d_model)
        self.w_v==nn.linear(d_model,d_model)

    def forward(self,x):
        #x:[b,n,d]
        Q=self.w_q(x)
        K=self.w_k(x)
        V=self.w_v(x)
        #[b,n,d]@[b,d,n]->[b,n,n]
        scores=Q@K.transpose(-2,-1)
        scores=scores/math.sqrt(self.d_model)
        #[b,n,n]
        attn=torch.softmax(scores,dim=-1)

        out-=attn@V

        return out