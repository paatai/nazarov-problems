"""C_{MT Sigma} (Prop. 4.7, sup over all R of level < n) on the extremizers saved by search.py,
compared with C_LT and C_MT; all normalized by B1^{2/(p-2)}."""
import glob
import re
import numpy as np
from conds import averages, all_consts
from search import build
from verify_sec4b import corona_data


def c_mts(v, w, p):
    X, Y = averages(v), averages(w)
    n = len(X) - 1; rp = p / (p - 2); best = 0.0
    for l0 in range(n):
        for i0 in range(2 ** l0):
            Xs = [X[l0 + k][i0 << k:(i0 + 1) << k] for k in range(n - l0 + 1)]
            Ys = [Y[l0 + k][i0 << k:(i0 + 1) << k] for k in range(n - l0 + 1)]
            _, _, _, acc, run = corona_data(Xs, Ys)
            Sig = acc[-1] + run[-1]
            lo, hi = i0 << (n - l0), (i0 + 1) << (n - l0)
            best = max(best, float(np.mean(Sig ** rp * w[lo:hi]) / X[l0][i0]))
    return best


if __name__ == "__main__":
    rows = []
    for f in sorted(glob.glob("/tmp/cb_n004/best_*.npy")):
        m = re.search(r"best_(\w+)_p([\d.]+)_n(\d+)_K([\d.]+)_s(\d+)", f)
        tgt, p, n = m.group(1), float(m.group(2)), int(m.group(3))
        v, w = build(np.load(f), n)
        c = all_consts(v, w, p)
        b = c["B1"] ** (2 / (p - 2)); rp = p / (p - 2)
        mts = c_mts(v, w, p) / b
        rows.append((f.split("/")[-1], c["LT"] / b, c["MT"] / b, mts, c["LT"] / b / ((32 * rp) ** rp * mts)))
    for r in rows:
        print(f"{r[0]:40s} LT={r[1]:9.2f} MT={r[2]:7.3f} MTSigma={r[3]:9.3f}  LT/((32r')^r' MTSigma)={r[4]:.1e}")
    print("max MTSigma/MT:", max(r[3] / r[2] for r in rows))
