"""NumPy implementations of every metric shown in the video.

Run `python metrics.py` to self-check all numbers used on screen.
Residual convention everywhere: r = y_true - y_pred.
"""
import numpy as np


def mse(y, p):
    y, p = np.asarray(y, float), np.asarray(p, float)
    return float(np.mean((y - p) ** 2))


def rmse(y, p):
    return float(np.sqrt(mse(y, p)))


def mae(y, p):
    y, p = np.asarray(y, float), np.asarray(p, float)
    return float(np.mean(np.abs(y - p)))


def huber(r, delta=10.0):
    r = np.asarray(r, float)
    a = np.abs(r)
    return np.where(a <= delta, 0.5 * r ** 2, delta * (a - 0.5 * delta))


def log_cosh(r):
    """Stable log(cosh(r)) = |r| + log1p(exp(-2|r|)) - log(2); no overflow."""
    a = np.abs(np.asarray(r, float))
    return a + np.log1p(np.exp(-2.0 * a)) - np.log(2.0)


def quantile(y, p, tau=0.9):
    r = np.asarray(y, float) - np.asarray(p, float)
    return np.maximum(tau * r, (tau - 1.0) * r)


def mape(y, p):
    y, p = np.asarray(y, float), np.asarray(p, float)
    if np.any(y == 0):
        raise ValueError("MAPE is undefined when an actual value is 0")
    return float(100.0 * np.mean(np.abs((y - p) / y)))


def msle(y, p):
    y, p = np.asarray(y, float), np.asarray(p, float)
    if np.any(y < -1) or np.any(p < -1):
        raise ValueError("MSLE needs values >= -1")
    return float(np.mean((np.log1p(y) - np.log1p(p)) ** 2))


def epsilon_insensitive(r, eps=5.0):
    return np.maximum(0.0, np.abs(np.asarray(r, float)) - eps)


def mase(y_train, y_true, y_pred):
    """Scaled by the in-sample one-step naive forecast MAE."""
    y_train = np.asarray(y_train, float)
    scale = np.mean(np.abs(np.diff(y_train)))
    return float(mae(y_true, y_pred) / scale)


def r_squared(y, p):
    y, p = np.asarray(y, float), np.asarray(p, float)
    return float(1.0 - np.sum((y - p) ** 2) / np.sum((y - np.mean(y)) ** 2))


# Shared example data (identical in every scene)
Y_TRUE = np.array([100, 150, 200, 250], dtype=float)
Y_PRED = np.array([110, 140, 190, 280], dtype=float)
RESIDUALS = Y_TRUE - Y_PRED          # [-10, 10, 10, -30]
MASE_TRAIN = [10, 12, 11, 13, 15]
MASE_ACTUAL = [16, 18]
MASE_PRED = [15, 19]


def self_check():
    close = np.allclose
    assert close(RESIDUALS, [-10, 10, 10, -30])
    assert close(RESIDUALS ** 2, [100, 100, 100, 900])
    assert mse(Y_TRUE, Y_PRED) == 300.0
    assert abs(rmse(Y_TRUE, Y_PRED) - 17.320508075688775) < 1e-12
    assert mae(Y_TRUE, Y_PRED) == 15.0
    assert close(huber([5, 10, 30]), [12.5, 50, 250])
    assert close(huber(RESIDUALS), [50, 50, 50, 250])
    assert abs(log_cosh(0.5) - np.log(np.cosh(0.5))) < 1e-12
    assert abs(log_cosh(10.0) - np.log(np.cosh(10.0))) < 1e-12
    assert np.isfinite(log_cosh(1e6))  # naive cosh would overflow here
    assert close(quantile([110, 90], [100, 100], 0.9), [9, 1])
    assert abs(mape([100, 200], [90, 220]) - 10.0) < 1e-12
    assert abs(msle([100, 200], [110, 180]) - 0.009948939779918398) < 1e-12
    assert close(epsilon_insensitive([3, -4, 12], 5), [0, 0, 7])
    assert abs(mase(MASE_TRAIN, MASE_ACTUAL, MASE_PRED) - 1 / 1.75) < 1e-12
    try:
        mape([0, 1], [1, 1])
        raise AssertionError("mape should reject zeros")
    except ValueError:
        pass
    try:
        msle([-2], [1])
        raise AssertionError("msle should reject < -1")
    except ValueError:
        pass
    return True


if __name__ == "__main__":
    print("All metric self-checks passed:", self_check())
    print("MSE", mse(Y_TRUE, Y_PRED), "RMSE", rmse(Y_TRUE, Y_PRED), "MAE", mae(Y_TRUE, Y_PRED))
    print("MSLE", msle([100, 200], [110, 180]), "MASE", mase(MASE_TRAIN, MASE_ACTUAL, MASE_PRED))
