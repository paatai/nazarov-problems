"""Check of Prop. 7.1: (w-average of n_Q^T(x)^t)^(1/t) <= A_t (1 + log2(T/Y_Q)) at Q = root,
on random cascades and on saved extremizers, for t in {1, 3, 5} and several caps T."""
import glob
import numpy as np
from conds import averages
from search import build
from verify_sec4b import corona_data


def A(t):
    k = np.arange(1, 4000)
    g = float(np.sum((k ** t - (k - 1.0) ** t) * 2.0 ** (-k / 2)))
    return 3 + 2 * g ** (1 / t) * (3 + 1 / (1 - 2 ** (-1 / (2 * t))))


def worst_ratio(v, w, ts=(1, 3, 5)):
    X, Y = averages(v), averages(w)
    YG, new, _, _, _ = corona_data(X, Y)
    n = len(Y) - 1
    worst = 0.0
    for T in Y[0][0] * np.array([1.0, 2.0, 8.0, 64.0, 1e3]):
        cnt = np.zeros(2 ** n)
        for l in range(n + 1):
            c = (new[l] & (YG[l] <= T)).astype(float)
            cnt += np.repeat(c, 2 ** (n - l))
        for t in ts:
            lhs = (np.sum(cnt ** t * w) / np.sum(w)) ** (1 / t)
            worst = max(worst, lhs / (A(t) * (1 + np.log2(T / Y[0][0]))))
    return worst


if __name__ == "__main__":
    print("A_1, A_3, A_5 =", [round(A(t), 2) for t in (1, 3, 5)])
    rng = np.random.default_rng(7)
    rs = []
    for trial in range(200):
        n = 10
        x = rng.choice([0.3, 1.0, 3.0]) * rng.standard_normal((2, 2 ** n - 1))
        v, w = build(x, n)
        rs.append(worst_ratio(v, w))
    print("random cascades: max ratio =", max(rs))
    fs = sorted(glob.glob("/tmp/cb_n004/best_*.npy")) + sorted(glob.glob("/tmp/cb_n004/mts_*.npy"))
    rr = []
    for f in fs:
        import re
        n = int(re.search(r"_n(\d+)_", f).group(1))
        v, w = build(np.load(f), n)
        rr.append(worst_ratio(v, w))
    print("saved extremizers: max ratio =", max(rr), "over", len(rr), "files")
