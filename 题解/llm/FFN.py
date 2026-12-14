import torch
import torch.nn as nn
import torch.nn.function as f
class FFN(nn.Module):
    def __init__(self, d_model, d_ff):
        super().__init__()

        self.fc1 = nn.Linear(d_model, d_ff)
        self.fc2 = nn.Linear(d_ff, d_model)

    def forward(self, x):
        return self.fc2(f.relu(self.fc1(x)))
#FFN(x) = Relu(xW+b)W+b