import torch
from torch import nn
net = nn.Sequential(nn.Linear(2, 3), nn.ReLU(),
                    nn.Linear(3, 1), nn.Sigmoid())
net.load_state_dict(torch.load("gauge_net.pt"))
net.eval()
days = torch.tensor([[0.0, 41.3], [23.6, 19.3], [0.0, 0.0]])
with torch.no_grad():
    p = net(days / 10).ravel()
for i in range(len(days)):
    answer = "CLOSE" if p[i] > 0.5 else "open"
    print(days[i].numpy(), round(p[i].item(), 2), answer)
