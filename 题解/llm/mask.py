import torch

def causal_mask(seq_len, device=None):
    mask = torch.ones(
        seq_len, seq_len,
        dtype=torch.bool,
        device=device
    ).tril()
    #下三角

    # [1, 1, N, N]
    return mask[None, None, :, :]


def padding_mask(input_ids, pad_id=0):
    # input_ids: [B, N] Token 编号组成的张量
    mask = input_ids != pad_id

    # [B, 1, 1, N]
    return mask[:, None, None, :]

mask = causal_mask(input_ids.size(1), input_ids.device)
mask = mask & padding_mask(input_ids)

scores = scores.masked_fill(~mask, float("-inf"))
attn = torch.softmax(scores, dim=-1)