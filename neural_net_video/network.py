import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

# the puzzle: XOR
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])

# a hidden layer of 4 neurons
rng = np.random.default_rng(7)
W1 = rng.normal(size=(2, 4))
b1 = np.zeros((1, 4))
W2 = rng.normal(size=(4, 1))
b2 = np.zeros((1, 1))
lr = 1.0

for epoch in range(2001):
    # forward pass
    h = sigmoid(X @ W1 + b1)
    out = sigmoid(h @ W2 + b2)
    loss = np.mean((out - y) ** 2)

    # backward pass: who is to blame?
    d_out = (out - y) * out * (1 - out)
    d_h = (d_out @ W2.T) * h * (1 - h)

    # gradient descent: step downhill
    W2 -= lr * h.T @ d_out
    b2 -= lr * d_out.sum(axis=0, keepdims=True)
    W1 -= lr * X.T @ d_h
    b1 -= lr * d_h.sum(axis=0, keepdims=True)

    if epoch % 500 == 0:
        print(epoch, round(loss, 4))

print(np.round(out, 2))
