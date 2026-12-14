import math
import torch
import torch.nn as nn
import torch.nn.functional as F

class GQA(nn.Module):
    def __init__(self, d_model, n_head, n_kv_head):
        super().__init__()

        self.h= n_head
        self.h_kv = n_kv_head
        self.d_head = d_model // n_head

        self.q = nn.Linear(d_model, d_model)
        self.k = nn.Linear(d_model, self.h_kv * self.d_head)
        self.v = nn.Linear(d_model, self.h_kv * self.d_head)
        self.o = nn.Linear(d_model, d_model)

    def forward(self, x):
        b, n, d = x.shape

        q = self.q(x).reshape(b, n, self.h, self.d_head).transpose(1, 2)

        k = self.k(x).reshape(b, n, self.h_kv, self.d_head).transpose(1, 2)

        v = self.v(x).reshape(b, n, self.h_kv, self.d_head).transpose(1, 2)

        out = F.scaled_dot_product_attention(
            q, k, v,
            is_causal=True,
            enable_gqa=True
        )

        return self.o(out.transpose(1, 2).reshape(b, n, d))