import math
import torch
import torch.nn as nn
import torch.nn.functional as F

class MutiHeadAttention(nn.Module):
    def __init__(self,d_model,n_head):
        super().__init__()

        assert d_model%n_head==0

        self.n_head=n_head
        self.d_model=d_model
        self.d_head=d_model//n_head


        self.w_q=nn.linear(d_model,d_model)
        self.w_k=nn.linear(d_model,d_model)
        self.w_v=nn.linear(d_model,d_model)
        self.w_o=nn.linear(d_model,d_model)

    def spilt_head(self,x):
        b,n,d=x.size()
        x=x.reshape(b,n,self.n_head,self.d_head)
        return x.transpose(1,2)#[b,h,n,d]
    def forward(self, x):
        b, n, d = x.shape
        h = self.num_heads

        q = self.q(x).reshape(b, n, h, self.d_head).transpose(1, 2)
        k = self.k(x).reshape(b, n, h, self.d_head).transpose(1, 2)
        v = self.v(x).reshape(b, n, h, self.d_head).transpose(1, 2)

        out = F.scaled_dot_product_attention(q, k, v)

        out = out.transpose(1, 2).reshape(b, n, d)

        return self.o(out)
    
    def forward(self,x,context=None,mask=None):
        b,n,d=x.size()
        if context is None:
            context=x

        q=self.w_q(x).split_head()
        k=self.w_k(x).split_head()
        v=self.w_v(x).split_head()

        score=q@k.transpose(-2,-1)/math.sqrt(self.d_head)

        if mask is not None:
            score=score.masked_fill(
                ~mask,torch.finfo(score.dtype).min
            )

        attn=torch.softmax(score,dim=-1)
        if mask is not None:
            attn=attn.masked_fill(~mask,0.0)

        out=attn@v.transpose(1,2).contiguous()
        out=out.view(b,n,d)

        return self.w_o(out)
'''
问题	参考答案
为什么要多头？	在不同特征子空间中学习不同的依赖关系
为什么先 reshape 再 transpose？	将 Head 维度独立出来，便于并行计算
为什么要 contiguous？	transpose 后张量可能不连续，直接 view 可能报错
为什么需要 W_o？	对不同注意力头的输出进行线性融合
Head 数量越多越好吗？	不是，固定 D 时，Head 越多则每个 Head 的维度越小
多头比单头参数量大吗？	相同总特征维度和投影结构下，参数量基本相同
为什么要2次mask？     第一次填极小值，第二次归0是为了保证 mask 的位置不参与注意力计算
'''

