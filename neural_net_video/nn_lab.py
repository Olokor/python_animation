"""nn_lab.py - real training runs that drive the animations. ASCII only.

Nothing on screen is faked: every loss curve, decision map and prediction in
the videos comes from these functions. The hidden-layer math is the same as
network.py (the code that is shown on screen).
"""
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
Y_XOR = np.array([[0], [1], [1], [0]], dtype=float)
Y_OR = np.array([[0], [1], [1], [1]], dtype=float)

NEURON_SEED = 6   # random starting weights for the single neuron
NET_SEED = 7      # same seed as network.py
GRID_N = 56       # resolution of the decision maps
LO, HI = -0.5, 1.5  # the maps cover this square of inputs


def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))


# ---------------------------------------------------------------- one neuron
def neuron_start(seed=NEURON_SEED):
    rng = np.random.default_rng(seed)
    w = rng.normal(size=(2, 1))
    b = np.zeros((1, 1))
    return w, b


def train_neuron(Y, epochs=400, every=4, lr=1.0, seed=NEURON_SEED):
    """Returns (epochs_list, losses, params) sampled every `every` epochs."""
    w, b = neuron_start(seed)
    ep, losses, params = [], [], []
    for e in range(epochs + 1):
        out = sigmoid(X @ w + b)
        if e % every == 0:
            ep.append(e)
            losses.append(float(np.mean((out - Y) ** 2)))
            params.append((w.copy(), b.copy()))
        d = (out - Y) * out * (1 - out)
        w -= lr * X.T @ d
        b -= lr * d.sum(axis=0, keepdims=True)
    return ep, losses, params


def neuron_out(w, b):
    return sigmoid(X @ w + b).ravel()


# ------------------------------------------------------------ hidden network
def train_net(epochs=2000, every=10, lr=1.0, seed=NET_SEED, hidden=4):
    rng = np.random.default_rng(seed)
    W1 = rng.normal(size=(2, hidden))
    b1 = np.zeros((1, hidden))
    W2 = rng.normal(size=(hidden, 1))
    b2 = np.zeros((1, 1))
    ep, losses, params = [], [], []
    for e in range(epochs + 1):
        h = sigmoid(X @ W1 + b1)
        out = sigmoid(h @ W2 + b2)
        if e % every == 0:
            ep.append(e)
            losses.append(float(np.mean((out - Y_XOR) ** 2)))
            params.append((W1.copy(), b1.copy(), W2.copy(), b2.copy()))
        d_out = (out - Y_XOR) * out * (1 - out)
        d_h = (d_out @ W2.T) * h * (1 - h)
        W2 -= lr * h.T @ d_out
        b2 -= lr * d_out.sum(axis=0, keepdims=True)
        W1 -= lr * X.T @ d_h
        b1 -= lr * d_h.sum(axis=0, keepdims=True)
    return ep, losses, params


def net_out(params):
    W1, b1, W2, b2 = params
    return sigmoid(sigmoid(X @ W1 + b1) @ W2 + b2).ravel()


# ------------------------------------------------------------ decision maps
def _grid(n=GRID_N):
    xs = np.linspace(LO, HI, n)
    ys = np.linspace(HI, LO, n)          # row 0 is the top of the picture
    gx, gy = np.meshgrid(xs, ys)
    return np.stack([gx.ravel(), gy.ravel()], axis=1)


def neuron_map(w, b, n=GRID_N):
    return sigmoid(_grid(n) @ w + b).reshape(n, n)


def net_map(params, n=GRID_N):
    W1, b1, W2, b2 = params
    h = sigmoid(_grid(n) @ W1 + b1)
    return sigmoid(h @ W2 + b2).reshape(n, n)


def to_rgba(m):
    """Map outputs in [0,1] to colours: blue (0) - dark (0.5) - red (1)."""
    blue = np.array([56, 189, 248], dtype=float)
    mid = np.array([22, 30, 58], dtype=float)
    red = np.array([255, 92, 108], dtype=float)
    m = np.clip(m, 0.0, 1.0)[..., None]
    lo = mid + (blue - mid) * np.clip((0.5 - m) * 2.0, 0, 1)
    hi = mid + (red - mid) * np.clip((m - 0.5) * 2.0, 0, 1)
    rgb = np.where(m < 0.5, lo, hi)
    alpha = np.full(m.shape, 255.0)
    return np.concatenate([rgb, alpha], axis=-1).astype(np.uint8)


def flat_map(value=0.5, n=GRID_N):
    return to_rgba(np.full((n, n), value))
