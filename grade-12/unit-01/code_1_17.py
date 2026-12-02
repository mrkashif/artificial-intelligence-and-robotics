import torch
from torch import nn
torch.manual_seed(5)
net = nn.Sequential(nn.Linear(2, 3), nn.ReLU(),
                    nn.Linear(3, 1), nn.Sigmoid())
count = 0
for p in net.parameters():
    print(p.shape)
    count = count + p.numel()
print(count)
