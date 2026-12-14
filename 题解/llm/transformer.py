import math
import torch
import torch.nn as nn
import torch.nn.function as f

class Transformer(nn.Moudle):
    def __init__(self,vocab_size,d_model,n_head,n_layer,max_len):
        super().__init__()

        self.embedding=nn.Embedding(vocab_size,d_model)
        self.position= nn.Embedding(max_len,d_model)#可学习位置编码

        encoder_layer =nn.TransformerEncoderLayer(
            d_model=d_model,
            n_head=n_head,
            batch_first=True
        )

        dncoder_layer =nn.TransformerDncoderLayer(
                    d_model=d_model,
                    n_head=n_head,
                    batch_first=True
        )

        self.encoder=nn.TransformerEncoder(encoder_layer,n_layer)
        self.dncoder=nn.TransformerDncoder(dncoder_layer,n_layer)

        self.fc=nn.Linear(d_model,vocab_size)

    def embed(self,x):
        pos=torch.arange(x.size(1),device=x.device)
        return self.embeding(x)+self.posiyion(pos)

    def forward(self,src,tgt):
        src_pad=src== 0
        tgt_pad=tgt==0
        src=self.embed(src)
        src=self.embed(tgt)
        
        n=tgt.size(1)
        mask=torch.ones(n,n,dtype=torch.bool,device=tgt.device).triu(1)

        memory=self.encoder(src,src_key_padding_mask=src_pad)#src_key_padding_mask 的作用：让 attention 不关注源序列里的 padding 位置，避免 padding 影响注意力分数

        out=self.decoder(tgt,memory,tgt_mask=mask,tgt_key_padding_mask=tgt_pad,memory_key_padding_mask=src_pad)

        return self.fc(out)
