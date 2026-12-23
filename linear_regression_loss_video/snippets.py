"""Code shown in Scene 7. Every chunk is EXECUTED when the video is built, and
the output panel shows the real stdout, so on-screen results can never be wrong.
"""
import contextlib
import io

CHUNK_BASIC = '''import numpy as np

y_true = np.array([100, 150, 200, 250], dtype=float)
y_pred = np.array([110, 140, 190, 280], dtype=float)

errors = y_true - y_pred

mse = np.mean(errors ** 2)
rmse = np.sqrt(mse)
mae = np.mean(np.abs(errors))

print("Errors:", errors)
print("MSE:", mse)
print("RMSE:", rmse)
print("MAE:", mae)'''

CHUNK_HUBER_LOGCOSH = '''def huber(r, delta=10.0):
    a = np.abs(r)
    return np.where(a <= delta, 0.5 * r**2, delta * (a - 0.5 * delta))

def log_cosh(r):
    a = np.abs(r)
    return a + np.log1p(np.exp(-2 * a)) - np.log(2)

print(huber(np.array([5.0, 10.0, 30.0])))
print(log_cosh(np.array([0.5, 10.0])))'''

CHUNK_QUANTILE_EPS = '''def quantile(y, p, tau=0.9):
    r = y - p
    return np.maximum(tau * r, (tau - 1) * r)

def epsilon_insensitive(r, eps=5.0):
    return np.maximum(0.0, np.abs(r) - eps)

print(quantile(np.array([110.0, 90.0]), np.array([100.0, 100.0])))
print(epsilon_insensitive(np.array([3.0, -4.0, 12.0])))'''

CHUNK_MAPE_MSLE = '''def mape(y, p):
    y, p = np.asarray(y, float), np.asarray(p, float)
    if np.any(y == 0):
        raise ValueError("MAPE: actual is 0")
    return 100.0 * np.mean(np.abs((y - p) / y))

def msle(y, p):
    y, p = np.asarray(y, float), np.asarray(p, float)
    if np.any(y < -1) or np.any(p < -1):
        raise ValueError("MSLE needs values >= -1")
    return np.mean((np.log1p(y) - np.log1p(p)) ** 2)

print(mape([100, 200], [90, 220]))
print(msle([100, 200], [110, 180]))'''


def run_snippet(code, namespace):
    """Execute code in a shared namespace and return its printed lines."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(code, "<video-snippet>", "exec"), namespace)
    return [ln for ln in buf.getvalue().splitlines()]


if __name__ == "__main__":
    ns = {}
    for name, chunk in [
        ("basic", CHUNK_BASIC),
        ("huber/logcosh", CHUNK_HUBER_LOGCOSH),
        ("quantile/eps", CHUNK_QUANTILE_EPS),
        ("mape/msle", CHUNK_MAPE_MSLE),
    ]:
        print("---", name)
        for line in run_snippet(chunk, ns):
            print(line)
