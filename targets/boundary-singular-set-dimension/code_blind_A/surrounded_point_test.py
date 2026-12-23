"""Numerical attempt to refute Proposition 4 in the half-space, d = 3 (consistency test, not part of the proof).

If all points w of E have the constant growth H(w,r) ~ r^(2n) for 1 <= r <= R, then
      sum_{w in E} H(w,1) / H(q,R)   is about   R^(-2n).
For harmonic u, odd in x_3, of degree <= n, we compute the smallest possible value Q of
      (1/|E|) sum_{w in E} H_u(w,1) / H_u(q,R)
(a generalized eigenvalue problem) and print
      delta_n = log( Q R^(2n+3) ) / (2n)   >= about 0.
delta_n -> 0 means: constant index n at all points of E is possible.
delta_n >= const > 0 means: it is impossible, with a margin that is proportional to n (as Proposition 4 claims
when q is surrounded by the other points of E).

Solid harmonics: (x_3 + (t*eta - conj(eta)/t)/2)^l / l! = sum_m t^m R_l^m(x), eta = x_1 + i x_2.
Translation: R_l^m(x+w) = sum_{j,mu} R_j^mu(x) R_{l-j}^{m-mu}(w).
Norm on the sphere: ||R_l^m||^2 = 4 pi / ((2l+1) (l-m)! (l+m)!).
"""
import sys
from mpmath import mp, mpf, mpc, matrix, eigsy, eighe, factorial, pi, log, cos, sin, sqrt

mp.dps = 120
FAC = [factorial(k) for k in range(400)]


def norm2(l, m):
    return 4 * pi / ((2 * l + 1) * FAC[l - m] * FAC[l + m])


def R_horizontal(l, m, w):
    """R_l^m at the point w = (Re w, Im w, 0), w complex"""
    if l < 0 or abs(m) > l or (l + m) % 2:
        return mpc(0)
    a, b = (l + m) // 2, (l - m) // 2
    return (w / 2) ** a * (-w.conjugate() / 2) ** b / (FAC[a] * FAC[b])


def circle(nmax, a, R, ns):
    """E = {0} and the whole circle of radius a (rotation invariance: every azimuthal number m separately)"""
    w = mpc(a)
    best = {n: (mpf(10) ** 1000, None) for n in ns}
    for m in range(0, nmax):
        ks = list(range(m + 1, nmax + 1, 2))
        if not ks:
            continue
        T = {}
        for k in ks:
            for j in range(0, k + 1):
                for mu in range(-j, j + 1):
                    v = R_horizontal(k - j, m - mu, w).real
                    if v:
                        T.setdefault((j, mu), {})[k] = v
        size = len(ks)
        G = matrix(size, size)
        for (j, mu), row in T.items():
            c = norm2(j, mu) / (2 * j + 3)
            for x, k in enumerate(ks):
                if k in row:
                    for y in range(x, size):
                        if ks[y] in row:
                            G[x, y] += c * row[k] * row[ks[y]]
        scale = [sqrt(norm2(k, m) * mpf(R) ** (2 * k + 3) / (2 * k + 3)) for k in ks]
        M = matrix(size, size)
        for x, k in enumerate(ks):
            for y in range(x, size):
                val = G[x, y] / 2
                if x == y:
                    val += norm2(k, m) / (2 * k + 3) / 2
                M[x, y] = M[y, x] = val / (scale[x] * scale[y])
        for n in ns:
            s = len([k for k in ks if k <= n])
            if s:
                q = eigsy(M[:s, :s], eigvals_only=True)[0]
                if q < best[n][0]:
                    best[n] = (q, m)
    return {n: (float(log(q * mpf(R) ** (2 * n + 3)) / (2 * n)), m) for n, (q, m) in best.items()}


def finite_set(n, E, R):
    """E = list of complex numbers (horizontal points), q = E[0] = 0; full space of degree <= n"""
    idx = [(k, m) for k in range(1, n + 1) for m in range(-k, k + 1) if (k - m) % 2]
    pos = {im: x for x, im in enumerate(idx)}
    size = len(idx)
    M = matrix(size, size)
    for w in E:
        for j in range(0, n + 1):
            for mu in range(-j, j + 1):
                c = norm2(j, mu) / (2 * j + 3)
                row = [(pos[(k, m)], R_horizontal(k - j, m - mu, w)) for (k, m) in idx
                       if k >= j and abs(m - mu) <= k - j and (k - j + m - mu) % 2 == 0]
                row = [(x, v) for x, v in row if v != 0]
                for x, v in row:
                    for y, z in row:
                        M[x, y] += c * v.conjugate() * z
    scale = [sqrt(norm2(k, m) * mpf(R) ** (2 * k + 3) / (2 * k + 3)) for (k, m) in idx]
    for x in range(size):
        for y in range(size):
            M[x, y] /= len(E) * scale[x] * scale[y]
    q = eighe(M, eigvals_only=True)[0]
    return float(log(q * mpf(R) ** (2 * n + 3)) / (2 * n))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "circle":
        ns = [6, 10, 14, 20, 26, 32]
        for a in (1.0, 0.5):
            for R in (4, 16):
                res = circle(max(ns), a, R, ns)
                print("circle a=%.2f R=%d :" % (a, R), "  ".join("n=%d: %.4f (m=%d)" % (n, *res[n]) for n in ns), flush=True)
    else:
        om = mpc(cos(2 * pi / 3), sin(2 * pi / 3))
        sets = {"one point": [mpc(0)], "collinear -1,0,1": [mpc(0), mpc(1), mpc(-1)],
                "triangle + centre": [mpc(0), mpc(1), om, om ** 2]}
        for name, E in sets.items():
            for R in (4,):
                print("%-18s R=%d :" % (name, R), "  ".join("n=%d: %.4f" % (n, finite_set(n, E, R)) for n in (3, 5, 7, 9, 11)), flush=True)
