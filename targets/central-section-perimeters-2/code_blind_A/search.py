# Curated by Paata Ivanisvili
"""Random search: smooth convex bodies with gauge (sum_j (a_j^2 s^2+b_j^2 z^2)^{p/2})^{1/p}; mode m=2 or 3 null solution; want sign change of c(L).
Exploration only."""
import numpy as np, sys, time
import volterra2 as V


def body(a, b, p):
    A = np.asarray(a, float) ** 2; B2 = np.asarray(b, float) ** 2; A = A / np.sum(A ** (p / 2)) ** (2 / p); B2 = B2 / np.sum(B2 ** (p / 2)) ** (2 / p); B = B2 - A; k = p / 2
    def f(z):
        Q = [Aj + Bj * z * z for Aj, Bj in zip(A, B)]; F = sum(q ** k for q in Q); F1 = sum(k * q ** (k - 1) * 2 * Bj * z for q, Bj in zip(Q, B))
        F2 = sum(k * ((k - 1) * q ** (k - 2) * (2 * Bj * z) ** 2 + q ** (k - 1) * 2 * Bj) for q, Bj in zip(Q, B)); e = -1 / p
        r = F ** e; return r, e * F ** (e - 1) * F1, e * F ** (e - 1) * F2 + e * (e - 1) * F ** (e - 2) * F1 ** 2
    return f


if __name__ == '__main__':
    m = int(sys.argv[1]); seed = int(sys.argv[2]); T = float(sys.argv[3]); rng = np.random.default_rng(seed); t0 = time.time(); best = []
    k = 0
    while time.time() - t0 < T:
        J = rng.integers(2, 5); a = np.exp(rng.uniform(-3, 0, J)); b = np.exp(rng.uniform(-3, 0, J)); p = rng.choice([4, 6, 8, 12]); h = np.exp(rng.uniform(np.log(.3), np.log(12)))
        th, Z, G, wm = V.solve(body(a, b, p), h, m, 90, 6); D = (1 - Z ** 2) ** m * G; q = D[86] / np.abs(D[45:70]).min(); k += 1
        best.append((q, D[86], h, p, list(np.round(a, 4)), list(np.round(b, 4))))
    best.sort(key=lambda t: t[0]); print("m=%d samples %d" % (m, k))
    for t in best[:12]: print("ratio %.3e  D_end %.3e h=%.3f p=%d a=%s b=%s" % t[:4] + "" if False else "ratio %.3e  D_end %.3e h=%.3f p=%d a=%s b=%s" % t)
    print("number of negative D_end:", sum(t[1] < 0 for t in best))
