# Curated by Paata Ivanisvili
"""Off-crest tail of the correction P: sup over |w| = r of |P(w)| e^{-r^2/2} for the plain fit (degree <= 140, only the total
norm penalised) and for fits whose coefficients are penalised by e^{a k} (k = index of w^{2k}); adverse gradients of both."""
import numpy as np
from math import lgamma
import junction_gradient as jg


def solve_decay(n, h, reg, a, wid=0.12, L=9.0):
    t = np.arange(0.02, L, 0.04)
    o = np.linspace(-wid, wid, 3)
    Z = np.concatenate([(t[:, None] + 1j * o[None, :]).ravel(), (o[:, None] + 1j * t[None, :]).ravel()])
    A, dA, b, db, _ = jg.rows(Z, n, h)
    k = np.arange(jg.KMAX + 1)
    M = np.vstack([A, dA, np.sqrt(reg) * np.diag(np.exp(np.minimum(a * k, 60)))])
    r = np.concatenate([b, db, np.zeros(jg.KMAX + 1)])
    return np.linalg.lstsq(M, r, rcond=None)[0]


def tail(c, rs=(3, 4, 5, 6, 7, 8, 9, 10, 11, 12)):
    k = np.arange(len(c))
    lf = np.array([lgamma(2 * j + 1) / 2 for j in k])
    th = np.linspace(0, np.pi, 400, endpoint=False)
    out = []
    for r in rs:
        m = np.exp(2 * k * np.log(r) - lf - r * r / 2)
        out.append(np.abs((c * m)[None, :] @ np.exp(2j * np.outer(th, k)).T).max())
    return out


if __name__ == "__main__":
    n, h = 1.5, 2.0
    print("columns: sup_{|w|=r} |P| e^{-r^2/2} for r = 3..12")
    for lab, c in [("plain reg=1e-2", jg.solve(n, h, 1e-2))] + [
            ("decay a=%.2f reg=%.0e" % (a, reg), solve_decay(n, h, reg, a)) for a in (0.1, 0.2, 0.3, 0.45) for reg in (1e-2, 1e-4)]:
        ad = jg.adverse(c, n, h)
        print("%-24s N=%7.3f main %.4f side %.4f | " % (lab, np.linalg.norm(c), *ad) + " ".join("%.0e" % q for q in tail(c)))
