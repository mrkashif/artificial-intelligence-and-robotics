import torch
from torch import nn
from gauge import arrays
X_train, y_train, X_test, y_test = arrays()
X = torch.tensor(X_train).float()
y = torch.tensor(y_train).float().reshape(-1, 1)
torch.manual_seed(5)
net = nn.Sequential(nn.Linear(2, 3), nn.ReLU(),
                    nn.Linear(3, 1), nn.Sigmoid())
loss_fn = nn.BCELoss()
opt = torch.optim.Adam(net.parameters(), lr=0.05)
for epoch in range(1, 201):
    opt.zero_grad()
    loss = loss_fn(net(X), y)
    loss.backward()
    opt.step()
    if epoch in [1, 20, 40, 100, 200]:
        print(epoch, round(loss.item(), 3))
said = (net(torch.tensor(X_test).float()) > 0.5).int().ravel().numpy()
print("right:", (said == y_test).sum(), "of", len(y_test))
torch.save(net.state_dict(), "gauge_net.pt")
