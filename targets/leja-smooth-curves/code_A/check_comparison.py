# Curated by Paata Ivanisvili
# Numerical evidence (not used in any proof) for the two local inequalities of the report:
#  (B) balanced references: U_m(x) >= al*U_m(x-a) + be*U_m(x+b) - C log(2/d_m(x)) - C (lam+1) a b,
#      al = B/(A+B), be = A/(A+B), A = 2tan(a/2), B = 2tan(b/2), d_m(x) = distance to the nodes;
#  (C) comparison:         U_m(x*) - U_m(x) <= C ( |x-x*| (lam+1) + log(2/d_m(x)) + 1 ), |x-x*| <= 1/2.
# Prints the largest constant C needed over random samples; it should stay bounded as m grows.
import sys
import numpy as np
from leja_excess import Phi, leja

def Uat(t, pts, a1, a2):
    z = Phi(np.exp(1j * t), a1, a2)
    return np.array([np.sum(np.log(np.abs(v - pts))) for v in np.atleast_1d(z)])

def dist(t, th):
    d = np.abs((np.atleast_1d(t)[:, None] - th[None, :] + np.pi) % (2 * np.pi) - np.pi)
    return d.min(axis=1)

if __name__ == "__main__":
    n = int(sys.argv[1]); G = int(sys.argv[2]); S = int(sys.argv[3])
    rng = np.random.default_rng(7)
    for name, a1, a2 in [("circle", 0, 0), ("ellipse a=0.9", 0.9, 0), ("w+0.3/w+0.2/w^2", 0.3, 0.2)]:
        th, z, U, thetas, M, pts = leja(a1, a2, n, G, rng)
        for m in [n // 16, n // 4, n]:
            P = pts[:m]; T = thetas[:m]
            lam = M[:m].max()
            # sample x uniformly, and also near nodes (where d is small)
            x = rng.uniform(0, 2 * np.pi, S)
            near = T[rng.integers(0, m, S)] + rng.choice([-1, 1], S) * 10.0 ** rng.uniform(-6, -1, S)
            x = np.concatenate([x, near])
            a = 10.0 ** rng.uniform(-5, np.log10(0.5), x.size)
            b = 10.0 ** rng.uniform(-5, np.log10(0.5), x.size)
            Ux = Uat(x, P, a1, a2)
            A = 2 * np.tan(a / 2); B = 2 * np.tan(b / 2)
            rhs = B / (A + B) * Uat(x - a, P, a1, a2) + A / (A + B) * Uat(x + b, P, a1, a2)
            d = dist(x, T)
            cB = np.max((rhs - Ux) / (np.log(2 / np.minimum(d, 1)) + (lam + 1) * a * b))
            s = 10.0 ** rng.uniform(-6, np.log10(0.5), x.size) * rng.choice([-1, 1], x.size)
            Uy = Uat(x + s, P, a1, a2)
            cC = np.max((Uy - Ux) / (np.abs(s) * (lam + 1) + np.log(2 / np.minimum(d, 1)) + 1))
            print(f"{name:18s} m={m:5d} lam={lam:.2f}  C(B)={cB:.3f}  C(C)={cC:.3f}")
        sys.stdout.flush()
