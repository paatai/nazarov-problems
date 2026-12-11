"""Hostile audit M: independent finite-difference check of Proposition M.1 (constructor_M.md).

For a discrete 1-periodic nu = sum_r c_r delta_{q_r} and T1 in the class T (monotone, T1(x+1)=T1(x)+1), with
T_s = id + s (T1 - id) and e(s) = I(T_s) = 1/2 sum_{r,s} c_r c_s V(T_s(q_r) - T_s(q_s)):
  (1) e is convex on [0,1] (second differences on a grid);
  (2) (e(s)-e(0))/s -> (W - A)/2 as s -> 0, with A computed from the Stieltjes decomposition
      A = int X dmu_c + sum_p [ j^-(p) X^-(p) + j^+(p) X^+(p) ]  (own implementation, not code_M);
  (3) at an equilibrium, e(1) >= e(0) for random T1, including maps that merge particles and maps with
      T1(x) - T1(y) = 1 for some pairs; for a perturbed configuration some T1 has e(s) < e(0).
V(z) = -[zeta(beta-1, z) + zeta(beta-1, 1-z)]/(1-beta) on [0,1] (+const), so V' = -Phi1 (checked numerically).
Evidence only.
"""
import sys
import mpmath as mp

mp.mp.dps = 30
beta = mp.mpf(sys.argv[1]) if len(sys.argv) > 1 else mp.mpf('0.5')
rng_seed = 7


def frac(x):
    return x - mp.floor(x)


def hz(s, a):
    return mp.zeta(s, 1) if a == 0 else mp.zeta(s, a)


def phi1(y):
    y = frac(y)
    if y == 0:
        return mp.mpf(0)
    return mp.zeta(beta, y) - mp.zeta(beta, 1 - y)


def V(z):
    z = frac(z)
    return -(hz(beta - 1, z) + hz(beta - 1, 1 - z)) / (1 - beta)


def field(q, c, x):
    return sum(cs * phi1(x - qs) for qs, cs in zip(q, c))


def equilibrium(c):
    n = len(c)
    f = lambda *z: [field([mp.mpf(0)] + list(z), c, zz) for zz in z]
    z0 = [mp.mpf(r) / n for r in range(1, n)]
    z = mp.findroot(f, z0)
    q = [mp.mpf(0)] + [z[i] for i in range(n - 1)]
    return q, max(abs(field(q, c, x)) for x in q)


class T1map:
    """alpha*step + (1-alpha)*(x + a sin(2 pi x)/(2 pi)); step has jumps at b_i (in [0,1)), with plateau
    values vals[i] on [b_i, b_{i+1}); value AT b_i is lo + theta_i (hi - lo)."""
    def __init__(self, b, vals, theta, alpha, a):
        self.b, self.vals, self.theta, self.alpha, self.a = b, vals, theta, alpha, a

    def step(self, x):
        k = mp.floor(x); f = x - k
        K = len(self.b)
        # plateau index: number of b_j <= f, minus 1 (index -1 means before b_0 -> previous period's last plateau)
        idx = sum(1 for bj in self.b if bj <= f) - 1
        for i, bj in enumerate(self.b):
            if f == bj:
                lo = self.vals[i - 1] - (1 if i == 0 else 0)
                hi = self.vals[i]
                return k + lo + self.theta[i] * (hi - lo)
        if idx < 0:
            return k + self.vals[K - 1] - 1
        return k + self.vals[idx]

    def __call__(self, x):
        return self.alpha * self.step(x) + (1 - self.alpha) * (x + self.a * mp.sin(2 * mp.pi * x) / (2 * mp.pi))

    def jumps(self):
        out = []
        for i, bj in enumerate(self.b):
            lo = self.vals[i - 1] - (1 if i == 0 else 0)
            J = self.alpha * (self.vals[i] - lo)
            out.append((bj, self.theta[i] * J, (1 - self.theta[i]) * J))  # (p, j^-, j^+)
        return out

    def muc(self, lo, hi):
        g = lambda x: x + self.a * mp.sin(2 * mp.pi * x) / (2 * mp.pi)
        return (1 - self.alpha) * (g(hi) - g(lo))


def arc(u, v):
    z = frac(u - v)
    if z == 0 or z == mp.mpf(1) / 2:
        return None
    if z < mp.mpf(1) / 2:
        l, rb = frac(v), frac(u)
    else:
        l, rb = frac(u), frac(v)
    wrap = 1 if rb < l else 0
    return l, rb + wrap, rb, wrap


def straddle(q, c, p, mode):
    tot = mp.mpf(0)
    for i in range(len(q)):
        for j in range(len(q)):
            if i == j:
                continue
            a = arc(q[i], q[j])
            if a is None:
                continue
            l, r, rb, wrap = a
            # p and the arc ends are exact particle coordinates in [0,1) when they coincide
            if p == l:
                inside = (mode == +1)
            elif p == rb:
                inside = (mode == -1)
            else:
                pp = p if p > l else p + 1
                inside = l < pp < r
            if inside:
                tot += c[i] * c[j] * abs(phi1(q[i] - q[j]))
    return tot


def energy(q, c, T):
    return sum(c[i] * c[j] * V(T(q[i]) - T(q[j])) for i in range(len(q)) for j in range(len(q))) / 2


def W_and_A(q, c, T1):
    W = A = mp.mpf(0)
    for i in range(len(q)):
        for j in range(len(q)):
            if i == j:
                continue
            a = arc(q[i], q[j])
            if a is None:
                continue
            l, r, rb, wrap = a
            ph = abs(phi1(q[i] - q[j]))
            W += c[i] * c[j] * ph * (r - l)
            A += c[i] * c[j] * ph * (T1(rb) + wrap - T1(l))
    # decomposition
    pts = sorted(frac(x) for x in q)
    Adec = mp.mpf(0)
    for k in range(len(pts)):
        lo = pts[k]; hi = pts[k + 1] if k + 1 < len(pts) else pts[0] + 1
        Xmid = straddle(q, c, frac((lo + hi) / 2), 0)
        Adec += Xmid * T1.muc(lo, hi)
    for (p, jm, jp) in T1.jumps():
        Adec += jm * straddle(q, c, p, -1) + jp * straddle(q, c, p, +1)
    return W, A, Adec


def run():
    import random
    random.seed(rng_seed)
    # V' = -Phi1 sanity check
    for z in [mp.mpf('0.1'), mp.mpf('0.37'), mp.mpf('0.8')]:
        h = mp.mpf('1e-12')
        print(f"V'({float(z)}) + Phi1 = {mp.nstr((V(z + h) - V(z - h)) / (2 * h) + phi1(z), 5)}")
    c = [mp.mpf(x) for x in ['0.4', '0.07', '0.2', '0.03', '0.18', '0.12']]
    q, res = equilibrium(c)
    print("beta =", beta, " equilibrium q =", [mp.nstr(x, 8) for x in q], " residual", mp.nstr(res, 3))
    ident = lambda x: x
    e0 = energy(q, c, ident)
    worst_gap = mp.inf
    for trial in range(12):
        K = random.choice([1, 2, 3])
        b = sorted(random.sample([frac(q[1]), frac(q[3]), frac(q[4])], min(K, 3)) if trial % 2 == 0 else
                   [mp.mpf(random.random()) for _ in range(K)])
        vals = sorted(mp.mpf(random.random()) for _ in range(len(b)))
        theta = [mp.mpf(random.random()) for _ in b]
        alpha = mp.mpf(1) if trial % 4 == 3 else mp.mpf(random.random())
        a = mp.mpf(0.9 * (2 * random.random() - 1))
        T1 = T1map(b, vals, theta, alpha, a)
        W, A, Adec = W_and_A(q, c, T1)
        e1 = energy(q, c, T1)
        Ts = lambda s: (lambda x: x + s * (T1(x) - x))
        es = [energy(q, c, Ts(mp.mpf(k) / 20)) for k in range(21)]
        conv = min(es[k + 1] - 2 * es[k] + es[k - 1] for k in range(1, 20))
        fd = [(energy(q, c, Ts(s)) - e0) / s for s in [mp.mpf('1e-4'), mp.mpf('1e-6')]]
        worst_gap = min(worst_gap, e1 - e0)
        print(f"EQ T1#{trial}: alpha={mp.nstr(alpha,3)} e(1)-e(0)={mp.nstr(e1-e0,6)}  min 2nd diff={mp.nstr(conv,3)}"
              f"  fd(1e-4,1e-6)=({mp.nstr(fd[0],6)},{mp.nstr(fd[1],6)})  (W-A)/2={mp.nstr((W-A)/2,6)}  A-Adec={mp.nstr(A-Adec,3)}")
    print("min over trials of e(1)-e(0) at the equilibrium:", mp.nstr(worst_gap, 6))
    # perturbed configuration
    qn = list(q); qn[2] += mp.mpf('0.04')
    e0n = energy(qn, c, ident)
    for trial in range(8):
        K = random.choice([1, 2, 3])
        b = sorted(random.sample([frac(qn[1]), frac(qn[2]), frac(qn[4])], K))
        vals = sorted(mp.mpf(random.random()) for _ in range(K))
        theta = [mp.mpf(random.random()) for _ in b]
        alpha = mp.mpf(random.random())
        a = mp.mpf(0.9 * (2 * random.random() - 1))
        T1 = T1map(b, vals, theta, alpha, a)
        W, A, Adec = W_and_A(qn, c, T1)
        Ts = lambda s: (lambda x: x + s * (T1(x) - x))
        fd = [(energy(qn, c, Ts(s)) - e0n) / s for s in [mp.mpf('1e-4'), mp.mpf('1e-6')]]
        print(f"PERT T1#{trial}: fd(1e-4,1e-6)=({mp.nstr(fd[0],8)},{mp.nstr(fd[1],8)})  (W-A)/2={mp.nstr((W-A)/2,8)}  A-Adec={mp.nstr(A-Adec,3)}")


if __name__ == "__main__":
    run()
