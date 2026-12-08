"""Numerical check (evidence only, not proof) for the paper
"Power growth of reflectionless measures for Riesz transforms", Section 13.2(g):
order of the cut energy for a Lambda-nice tube, compared with Lemma 9.8 (s = 2, logarithm),
Lemma 9.9 (s > 2, exponents) and Lemma 9.2 (s < 2, bounded); see Remark 9.10.

Measure: a straight radial tube of radius w around the ray p + u e, u in [T1 - L/2, T2 + L/2],
discretised by a lattice of spacing h = w/3 (about 28 points per cross-section), equal masses,
linear density sigma = 1.  Its niceness constant at scales >= h is Lambda ~ sigma w^{1-s}, and
the lemmas' bounds are then of order sigma^2 log(L/w) (s = 2), sigma^2 w^{2-s} (s > 2), sigma^2 (s < 2)
(with m = sigma L: Lambda L^2/m ~ L/w; delta_* = (m/(Lambda L))^{1/(s-1)} ~ w).
We compute Y(t) exactly (all pairs across the sphere of radius t) at 3 interior radii.
"""
import numpy as np

T1, T2 = 2.0, 4.0
L = T2 - T1
e = np.array([1.0, 0.0, 0.0])


def tube(w, k=3):
    h = w / k
    g = np.arange(-k, k + 1) * h
    Yc, Zc = np.meshgrid(g, g, indexing="ij")
    msk = Yc ** 2 + Zc ** 2 <= w ** 2 + 1e-15
    cross = np.stack([Yc[msk], Zc[msk]], axis=1)
    us = np.arange(T1 - L / 2, T2 + L / 2, h)
    X = np.zeros((len(us) * len(cross), 3))
    X[:, 0] = np.repeat(us, len(cross))
    X[:, 1] = np.tile(cross[:, 0], len(us))
    X[:, 2] = np.tile(cross[:, 1], len(us))
    mass = h / len(cross)  # linear density 1
    return X, mass, h, len(cross)


def Y_at(X, mass, t, s, chunk=4000):
    r = np.linalg.norm(X, axis=1)
    left, right = X[r <= t], X[r > t]
    tot = 0.0
    for i in range(0, len(left), chunk):
        Lc = left[i:i + chunk]
        d2 = (np.sum(Lc ** 2, 1)[:, None] + np.sum(right ** 2, 1)[None, :] - 2 * Lc @ right.T)
        d2 = np.maximum(d2, 1e-30)
        tot += np.sum(d2 ** (-s / 2))
    return tot * mass ** 2


if __name__ == "__main__":
    lines = []
    for s in [1.5, 2.0, 2.5]:
        lines.append(f"=== s = {s}")
        for w in [0.08, 0.04, 0.02, 0.01]:
            X, mass, h, nc = tube(w)
            Ys = [Y_at(X, mass, t, s) for t in (2.7, 3.0, 3.3)]
            Ym = float(np.median(Ys))
            if s < 2:
                norm, lab = Ym, "Y/sigma^2"
            elif s == 2:
                norm, lab = Ym / np.log(L / w), "Y/(sigma^2 log(L/w))"
            else:
                norm, lab = Ym * w ** (s - 2), "Y w^{s-2}/sigma^2"
            lines.append(f"   w={w:6.3f} N={len(X):6d} points/section={nc}: Y(mid) = {Ym:12.4f}   {lab} = {norm:.4f}")
    print("\n".join(lines))
