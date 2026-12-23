"""Evidence only. The one-scale quantity of Proposition 5.4: L_N(kappa_zeta) = <D_N(kappa_zeta(S))1,1>,
kappa_zeta(z) = ((1-|zeta|)/(1-conj(zeta) z))^4, S = (1 - 1(x)1)U on L^2(mu), mu a discrete measure.
1. Check of formula (5.3) for <(1-conj(zeta)S)^{-1} e^{inx}, e^{inx}>.
2. sum_J |L_N(kappa_{zeta_J})| for delta-separated points zeta_J above supp mu, delta ~ scale, N ~ 1/scale:
   middle-thirds Cantor measure (level 7) at scales 3^{-k}, and a super-lacunary Bernoulli measure.
"""
import itertools
import numpy as np

rng = np.random.default_rng(1)


class Model:
    def __init__(self, x, w):
        self.x = np.asarray(x, float)
        self.w = np.asarray(w, float) / np.sum(w)
        self.one = np.sqrt(self.w)
        n = len(self.x)
        self.S = (np.eye(n) - np.outer(self.one, self.one)) @ np.diag(np.exp(1j * self.x))

    def kappa(self, zeta):
        n = len(self.x)
        R = np.linalg.inv(np.eye(n) - np.conj(zeta) * self.S)
        return (1 - abs(zeta)) ** 4 * R @ R @ R @ R

    def L(self, X, N):
        """(D_N(X)1,1) = (1/N) sum_n [(X e_{-n}, e_{-n}) - (X e_n, e_n)], e_n = e^{inx}"""
        # (X e_n, e_n) = sum_{a,b} conj(e_n(a)) sqrt(w_a) X_ab sqrt(w_b) e_n(b); sum over n in closed form
        M = self.one[:, None] * X * self.one[None, :]
        t = self.x[None, :] - self.x[:, None]          # e_n(b) conj(e_n(a)) = exp(i n (x_b - x_a))
        n = np.arange(1, N + 1)
        # sum_n (exp(-i n t) - exp(i n t)) = -2i sum sin(n t)
        s = np.where(np.abs(np.sin(t / 2)) < 1e-13, 0.0,
                     (np.cos(t / 2) - np.cos((N + 0.5) * t)) / (2 * np.where(np.sin(t / 2) == 0, 1, np.sin(t / 2))))
        return np.sum(M * (-2j) * s) / N


def check_53():
    m = Model(rng.uniform(0, 2 * np.pi, 12), rng.uniform(0.3, 1, 12))
    zeta = 0.8 * np.exp(1.1j)
    xi = np.exp(1j * m.x)
    G = np.sum(m.w * (xi + zeta) / (xi - zeta))
    C = lambda k: np.sum(m.w * xi ** k / (1 - np.conj(zeta) * xi))
    R = np.linalg.inv(np.eye(12) - np.conj(zeta) * m.S)
    err = 0
    for k in range(-4, 5):
        e = np.exp(1j * k * m.x) * m.one
        lhs = np.vdot(e, R @ e)
        rhs = 0.5 * (1 + np.conj(G)) - 2 * np.conj(zeta) * C(k + 1) * C(-k) / (1 + np.conj(G))
        err = max(err, abs(lhs - rhs))
    return err


def best_sum(m, pts, scale, Ns, ds):
    """max over delta = d*scale and N of sum_J |L_N(kappa_{zeta_J})| over the points pts"""
    best = (0, None)
    for d in ds:
        delta = d * scale
        Xs = [m.kappa((1 - delta) * np.exp(1j * p)) for p in pts]
        for N in Ns:
            val = sum(abs(m.L(X, N)) for X in Xs)
            if val > best[0]:
                best = (val, (d, N))
    return best


def cantor(level):
    pts = [0.0]
    for k in range(1, level + 1):
        pts = [p for p in pts] + [p + 2 * 3.0 ** (-k) for p in pts]
    return np.sort(np.array(pts))


print("1. formula (5.3), max error:", check_53())

lev = 7
x = cantor(lev)
m = Model(x, np.ones(len(x)))
print("2a. Cantor measure, level", lev)
for k in range(1, 6):
    scale = 3.0 ** (-k)
    # one point per cylinder of generation k-1: the midpoint of its gap
    cyl = cantor(k - 1)
    pts = cyl + 3.0 ** (-(k - 1)) / 2
    Ns = [max(1, int(round(c / scale))) for c in (0.5, 1.0, 2.0, 3.0)]
    val, arg = best_sum(m, pts, scale, Ns, (0.3, 1.0))
    print(f"   scale 3^-{k}: {len(pts)} points, max sum |L_N(kappa)| = {val:.4f} at (d, N) = {arg}")

print("2b. super-lacunary Bernoulli measure x = sum eps_k r_k")
r = [1.0, 0.03, 5e-4]
eps = np.array(list(itertools.product((0, 1), repeat=3)))
x = np.sort(eps @ np.array(r))
m = Model(x, np.ones(len(x)))
for k in (1, 2):
    scale = r[k]
    prefix = np.array(list(itertools.product((0, 1), repeat=k))) @ np.array(r[:k])
    pts = prefix + scale / 2
    Ns = [int(round(c / scale)) for c in (0.5, 1.0, 2.0, 3.0)]
    val, arg = best_sum(m, pts, scale, Ns, (0.3, 1.0))
    print(f"   scale r_{k + 1} = {scale}: {len(pts)} points, max sum |L_N(kappa)| = {val:.4f} at (d, N) = {arg}")
