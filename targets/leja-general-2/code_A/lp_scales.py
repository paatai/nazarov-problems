# Curated by Paata Ivanisvili
# Lemma 7 on the square, dependence on the constant cs in N <= cs/(t(t+rho)) on the side of y (evidence only).
# References are allowed down to distance lo*rho from y; nodes are tested on a finer grid down to lo*rho/100.
# The duality argument predicts: for every cs > 0 the programme is feasible once lo is small enough (|lambda| ~ exp(C/cs)).
import numpy as np, sys
from scipy.optimize import linprog


def pts(rho, k, lo, m):
    g = lo ** (np.arange(k + 1) / k)
    s = np.concatenate([rho * (1 - g), rho + (1 - rho) * g, rho * (1 + g) if rho <= 0.5 else []])
    t = np.unique(np.clip(np.concatenate([rho * 1e-2 ** (np.arange(m) / m), rho * np.geomspace(1, 1 / rho, m), np.linspace(0.03, 1, m)]), 0, 1))
    off = np.concatenate([rho * (-g), (1 - rho) * g, np.minimum(rho * g, 1 - rho)])
    off = np.unique(np.concatenate([off, [-rho, 1 - rho]]))
    X = [(o, 0.0, 1) for o in off] + [(-rho, x, 0) for x in t] + [(1 - rho, x, 0) for x in np.linspace(0.02, 1, m)] + [(x - rho, 1.0, 0) for x in np.linspace(0, 1, m)]
    X = np.array(X)
    return X[:, 0] + 1j * X[:, 1], X[:, 2]


def run(rho, cs, lo, k=None):
    dec = -np.log10(lo)
    k = int(12 * dec)
    X, side = pts(rho, int(2.3 * 12 * (dec + 2)), lo / 100, 40)
    Y, _ = pts(rho, k, lo, 25)
    t = np.abs(X)
    keep = t > 0
    X, side, t = X[keep], side[keep], t[keep]
    d = np.abs(X[:, None] - Y[None, :]) + 0.01 * np.minimum(np.abs(Y), rho)[None, :]
    A = np.log(d / t[:, None])
    b = np.where(side == 1, cs / (t * (t + rho)), -1.0 / t ** 2)
    W = t * (t + rho)
    r = linprog(np.ones(len(Y)), A_ub=A * W[:, None], b_ub=b * W, bounds=(0, None), method='highs')
    print('rho=%.3g cs=%.3g lo=%.0e : %s  |lambda|rho^2=%s' % (rho, cs, lo, 'feasible' if r.status == 0 else 'infeasible(%d)' % r.status, '%.3g' % (r.x.sum() * rho ** 2) if r.status == 0 else '-'))
    sys.stdout.flush()
    return (Y, r.x) if r.status == 0 else None


if __name__ == '__main__':
    for rho in [0.5, 0.05]:
        for cs, los in [(0.45, [1e-1, 1e-2]), (0.2, [1e-1, 1e-2, 1e-3]), (0.1, [1e-2, 1e-3, 1e-4, 1e-5])]:
            for lo in los:
                if run(rho, cs, lo) is not None:
                    break
