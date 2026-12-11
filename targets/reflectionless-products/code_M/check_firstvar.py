"""Numerical check of the algebra in Proposition M.1, Steps 3-4 (constructor_M.md).

For a discrete 1-periodic measure nu = sum_r c_r delta_{q_r} (per period) and T1 in the class T, check
  (a) sum_{r!=s} c_r c_s F_rs = A - W, where F = Phi1(x-y)(H(x)-H(y)), H = T1 - id,
      A = sum c_r c_s |Phi1| Delta_rs (Delta = T1-increment over the short arc), W = sum c_r c_s |Phi1||q_r-q_s|_Z;
  (b) A = int X dmu_c + sum_p [j^-(p) X^-(p) + j^+(p) X^+(p)]  (mu = Stieltjes measure of T1);
  (c) at an equilibrium, X <= W, X^+- = W at the particles, so A = W (zero first variation);
      for a non-equilibrium, some T1 has A > W (negative first variation).
Phi1 via the Hurwitz zeta function (Lemma periodic (i)). Evidence only.
"""
import numpy as np
import mpmath as mp
from scipy.optimize import root

beta = 0.5
rng = np.random.default_rng(1)


def phi1(y):
    y = y % 1.0
    if y == 0.0:
        return 0.0
    return float(mp.zeta(beta, y) - mp.zeta(beta, 1 - y))


def field(q, c, x):
    return sum(cs * phi1(x - qs) for qs, cs in zip(q, c))


def equilibrium(c):
    n = len(c)
    def eqs(z):
        q = np.concatenate([[0.0], z])
        return [field(q, c, q[r]) for r in range(1, n)]
    z0 = np.arange(1, n) / n
    sol = root(eqs, z0, tol=1e-13)
    q = np.concatenate([[0.0], sol.x])
    return q, max(abs(field(q, c, qr)) for qr in q)


def short_arc(u, v):
    """Lifts (l, r) of the short arc, using the exact particle coordinates (no l+z rounding)."""
    z = (u - v) % 1.0
    if z < 1e-14 or abs(z - 0.5) < 1e-14 or z > 1 - 1e-14:
        return None
    if z < 0.5:
        l, r = v % 1.0, u % 1.0
    else:
        l, r = u % 1.0, v % 1.0
    if r < l:
        r += 1.0
    return l, r


class T1map:
    """alpha*step + (1-alpha)*(x + a sin(2 pi x)/(2 pi)); step jumps at b_i, value at b_i = theta-interpolate."""
    def __init__(self, b, v, alpha, a, theta):
        self.b = np.array(b); self.v = np.array(v); self.alpha = alpha; self.a = a; self.theta = theta
    def step(self, x):
        k = np.floor(x); f = x - k
        b, v = self.b, self.v
        K = len(b)
        vv = np.concatenate([[v[-1] - 1.0], v])          # value on [b_{i-1}, b_i) is vv[i]
        i = np.searchsorted(b, f, side='right')           # number of b_j <= f
        if i < K and abs(f - b[i]) < 1e-12:
            i += 1
        if i > 0 and abs(f - b[i - 1]) < 1e-12:
            lo, hi = vv[i - 1], vv[i]
            return k + lo + self.theta * (hi - lo)
        return k + vv[i]
    def __call__(self, x):
        return self.alpha * self.step(x) + (1 - self.alpha) * (x + self.a * np.sin(2 * np.pi * x) / (2 * np.pi))
    def jumps(self):
        vv = np.concatenate([[self.v[-1] - 1.0], self.v])
        out = []
        for i, bi in enumerate(self.b):
            J = self.alpha * (vv[i + 1] - vv[i])
            out.append((bi, self.theta * J, (1 - self.theta) * J))   # (p, j^-, j^+)
        return out
    def muc_density(self, x):
        return (1 - self.alpha) * (1 + self.a * np.cos(2 * np.pi * x))


def straddle(q, c, p, mode):
    """X (mode 0), X^+ (left end included, mode +1), X^- (right end included, mode -1)."""
    tot = 0.0
    n = len(q)
    for r in range(n):
        for s in range(n):
            if r == s:
                continue
            arc = short_arc(q[r], q[s])
            if arc is None:
                continue
            l, rr = arc
            pp = (p - l) % 1.0
            if pp > 1 - 1e-12:
                pp = 0.0
            L = rr - l
            tol = 1e-12
            inside = (tol < pp < L - tol) or (mode == 1 and pp <= tol) or (mode == -1 and abs(pp - L) <= tol)
            if inside:
                tot += c[r] * c[s] * abs(phi1(q[r] - q[s]))
    return tot


def check(q, c, T1, label):
    n = len(q)
    S_F = A = W = 0.0
    for r in range(n):
        for s in range(n):
            if r == s:
                continue
            ph = phi1(q[r] - q[s])
            H = (T1(q[r]) - q[r]) - (T1(q[s]) - q[s])
            S_F += c[r] * c[s] * ph * H
            arc = short_arc(q[r], q[s])
            if arc is None:
                continue
            l, rr = arc
            A += c[r] * c[s] * abs(ph) * (T1(rr) - T1(l))
            W += c[r] * c[s] * abs(ph) * (rr - l)
    # (b): int X dmu_c over the gaps between particles (X constant there), plus jump terms
    pts = np.sort(np.mod(q, 1.0))
    Xmuc = 0.0
    for i in range(n):
        lo = pts[i]; hi = pts[i + 1] if i + 1 < n else pts[0] + 1.0
        mid = 0.5 * (lo + hi)
        xs = np.linspace(lo, hi, 2001)
        muc = np.trapezoid(T1.muc_density(xs), xs)
        Xmuc += straddle(q, c, mid % 1.0, 0) * muc
    Jterm = 0.0
    for (p, jm, jp) in T1.jumps():
        Jterm += jm * straddle(q, c, p, -1) + jp * straddle(q, c, p, +1)
    A_dec = Xmuc + Jterm
    print(f"{label}: sum ccF = {S_F:+.10f}, A-W = {A - W:+.10f}, A = {A:.10f}, A_dec = {A_dec:.10f}, W = {W:.10f}")
    return S_F, A, W, A_dec


if __name__ == "__main__":
    c = np.array([0.5, 0.1, 0.25, 0.05, 0.1])
    q, res = equilibrium(c)
    print("equilibrium q =", q, " residual", res)
    W = check(q, c, T1map([0.3], [0.0], 0.0, 0.0, 0.5), "id")[2]
    print("X^+-, X at particles vs W:")
    for qr in q:
        print(f"  q={qr:.6f}: X={straddle(q, c, qr % 1, 0):.8f} X+={straddle(q, c, qr % 1, 1):.8f} X-={straddle(q, c, qr % 1, -1):.8f}  W={W:.8f}")
    for trial in range(4):
        K = 3
        b = np.sort(np.concatenate([[q[1] % 1.0, q[3] % 1.0], rng.random(K - 2)]))
        v = np.sort(rng.random(K))
        T1 = T1map(b, v, alpha=rng.random(), a=0.9 * (2 * rng.random() - 1), theta=rng.random())
        check(q, c, T1, f"equilibrium, T1 #{trial}")
    # a non-equilibrium configuration with the same weights
    qn = q.copy(); qn[2] += 0.05
    for trial in range(4):
        K = 3
        b = np.sort(np.concatenate([[qn[1] % 1.0, qn[3] % 1.0], rng.random(K - 2)]))
        v = np.sort(rng.random(K))
        T1 = T1map(b, v, alpha=rng.random(), a=0.9 * (2 * rng.random() - 1), theta=rng.random())
        check(qn, c, T1, f"NON-equilibrium, T1 #{trial}")
    # direction pushing particle 2 back: T1 = id except near qn[2] (continuous bump), first variation should be < 0
    class Bump(T1map):
        def __init__(self, center, amp):
            super().__init__([0.3], [0.0], 0.0, 0.0, 0.5); self.cn = center; self.amp = amp
        def __call__(self, x):
            k = np.floor(x); f = x - k
            d = ((f - self.cn + 0.5) % 1.0) - 0.5
            return x + self.amp * np.exp(-(d / 0.02) ** 2) * (abs(d) < 0.1)
        def muc_density(self, x):
            out = []
            for xx in np.atleast_1d(x):
                h = 1e-7
                out.append((self(xx + h) - self(xx - h)) / (2 * h))
            return np.array(out)
    check(qn, c, Bump(qn[2] % 1.0, -0.05), "NON-equilibrium, bump back")
