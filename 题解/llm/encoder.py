import math
import torch
import torch.nn as nn
import torch.nn.functional as F

class TransformerEncoder(nn.Module):
    def __init__(self,d_model,n_head,d_ff):
        super().__init__()
        self.attn=nn.MultiheadAttention(d_model,n_head,batch_first=True)#batch_first=True：输入形状是 (batch, seq_len, d_model)

        self.ffn=nn.Sequential(
            nn.Linear(d_model,d_ff),
            nn.ReLU(),
            nn.Linear(d_ff,d_model)
        )

        self.norm1=nn.LayerNorm(d_model)
        self.norm1=nn.LayerNorm(d_model)
    def forward(self,x):
        attn_out,_=self.attn(x,x,x)
        x=self.norm1(x+attn_out)
        x=self.norm2(x+self.ffn(x))

        return x


    def forward(self, x):#pre_norm
        z = self.norm1(x)
        attn_out, _ = self.attn(z, z, z)

        x = x + attn_out
        x = x + self.ffn(self.norm2(x))

        return x