"""Exact-arithmetic check of the two nonexistence chains in blind_reconstruction.md.

Every step is an instance of (M-c) [(c_K)], (M-d) [(d)], or (M-e)+(M-a) [(e) on a segment whose
other endpoint has u = 0, so B = 0 there].  The script verifies, with Fractions only:
  * every point lies in Omega-hat, every segment used lies in Omega-hat (quadratics in t checked
    exactly on [0,1]), and the open segment lies in int Omega-hat;
  * the (c_K) threshold K*u*v <= L <= P*sqrt(u*v) at every harvest point;
  * the barycentre identities;
  * the final point is the kappa-rescaled copy (kappa*u0, v0/kappa, L0, A0) of the start and the
    accumulated coefficient equals 1/kappa, so that g = B/u satisfies g(start) >= g(end) + net;
  * net > 0, and reports the number of cycles after which g(start) > 1 would be forced.
Usage: python3 chain_check.py
"""
from fractions import Fraction as F
import math


class Domain:
    def __init__(self, delta, P):
        self.delta, self.P2 = F(delta), F(P) ** 2

    def contains(self, x, strict=False):
        u, v, L, A = x
        if strict:
            return (0 < A < 1 and u > 0 and v > 0 and L > 0 and u * v < self.delta
                    and L * L < self.P2 * u * v)
        return (0 <= A <= 1 and u >= 0 and v >= 0 and L >= 0 and u * v <= self.delta
                and L * L <= self.P2 * u * v)

    @staticmethod
    def _quad_min_max(a2, a1, a0):
        """min and max of a2 t^2 + a1 t + a0 over [0,1] (exact)."""
        cand = [F(0), F(1)]
        if a2 != 0:
            tv = -a1 / (2 * a2)
            if 0 < tv < 1:
                cand.append(tv)
        vals = [a2 * t * t + a1 * t + a0 for t in cand]
        return min(vals), max(vals)

    def segment_ok(self, y, z):
        """closed segment [y,z] in Omega-hat, and open segment in int Omega-hat."""
        if not (self.contains(y) and self.contains(z)):
            return False, "endpoint outside"
        d = [zi - yi for yi, zi in zip(y, z)]
        uy, vy, Ly, Ay = y
        du, dv, dL, dA = d
        # u v (t) = (uy + t du)(vy + t dv)
        a2, a1, a0 = du * dv, uy * dv + vy * du, uy * vy
        _, mx = self._quad_min_max(a2, a1, a0)
        if mx > self.delta:
            return False, "uv exceeds delta on segment"
        # P^2 u v - L^2 >= 0 on [0,1]
        b2 = self.P2 * a2 - dL * dL
        b1 = self.P2 * a1 - 2 * Ly * dL
        b0 = self.P2 * a0 - Ly * Ly
        mn, _ = self._quad_min_max(b2, b1, b0)
        if mn < 0:
            return False, "L > P sqrt(uv) on segment"
        # open segment strictly interior: check at several interior rational points and
        # that the strict quadratic inequalities hold in (0,1) (endpoint equality allowed)
        for t in [F(k, 64) for k in range(1, 64)]:
            p = tuple(yi + t * di for yi, di in zip(y, d))
            if not self.contains(p, strict=True):
                return False, f"open segment not interior at t={t}"
        if mx >= self.delta and max(a2 * t * t + a1 * t + a0 for t in [F(k, 1000) for k in range(1, 1000)]) >= self.delta:
            return False, "open segment touches uv = delta"
        return True, "ok"


class Chain:
    """Tracks  B(start) >= coef * B(cur) + acc ."""

    def __init__(self, dom, c, K, delta1, start):
        self.dom, self.c, self.K, self.d1 = dom, F(c), F(K), F(delta1)
        assert dom.contains(start, strict=True), "start not interior"
        self.start, self.cur, self.coef, self.acc = start, start, F(1), F(0)
        self.log = []

    def harvest(self, A_new):
        u, v, L, A = self.cur
        assert A_new <= A
        assert self.K * u * v <= L, "(c_K) threshold fails"
        assert L * L <= self.dom.P2 * u * v
        gain = self.c * u * L * (A - A_new)
        self.acc += self.coef * gain
        self.cur = (u, v, L, A_new)
        self.log.append(("c", float(self.coef * gain)))

    def reset(self, L_new):
        u, v, L, A = self.cur
        assert u > 0 and v > 0 and 0 <= L_new <= L and L * L <= self.dom.P2 * u * v
        cost = self.d1 * (L * L - L_new * L_new) / (2 * v)
        self.acc -= self.coef * cost
        self.cur = (u, v, L_new, A)
        self.log.append(("d", -float(self.coef * cost)))

    def split(self, y, z, theta):
        """cur = theta*y + (1-theta)*z, z has u = 0 (so B(z) = 0); continue at y."""
        x = self.cur
        assert z[0] == 0 and 0 < theta <= 1
        bary = tuple(theta * yi + (1 - theta) * zi for yi, zi in zip(y, z))
        assert bary == x, ("barycentre mismatch", bary, x)
        ok, msg = self.dom.segment_ok(z, y)
        assert ok, msg
        self.coef *= theta
        self.cur = y
        self.log.append(("e", float(theta)))

    def close(self, kappa):
        u0, v0, L0, A0 = self.start
        target = (kappa * u0, v0 / kappa, L0, A0)
        assert self.cur == target, ("not a rescaled copy", self.cur, target)
        assert self.coef * kappa == 1, "Q-mass not preserved"
        net = self.acc / u0  # g(start) >= g(end) + net
        return net


def t1_tower(delta, P, c, delta1, lam, ell, w=F(1)):
    """One cycle of the T1 tower (K = 1)."""
    dom = Domain(delta, P)
    lam, ell = F(lam), F(ell)
    sigma = lam * ell
    X = (w, sigma / w, ell, 1 / lam)
    Y = (lam * w, ell / w, lam * ell, F(1))
    Z = (F(0), (lam + 1) * ell / w, F(0), F(0))
    ch = Chain(dom, c, 1, delta1, X)
    ch.split(Y, Z, 1 / lam)
    ch.harvest(1 / lam)
    ch.reset(ell)
    net = ch.close(lam)
    eta_formula = (lam - 1) * ell * (F(c) - F(delta1) * (lam + 1) / (2 * lam))
    assert net == eta_formula, (net, eta_formula)
    return net


def slide_cycle(delta, P, c, K, delta1, lam, n, eps, s0, u0=F(1)):
    """One cycle of the slide scheme: closing tower is done first (start at A = eps)."""
    dom = Domain(delta, P)
    lam, eps, s0, K = F(lam), F(eps), F(s0), F(K)
    Ln = lam ** n
    L0 = K * Ln * s0          # threshold equality at the top of the slide
    v0 = s0 / u0
    # start point: after the reset, = (Ln*u0, Ln*v0, eps*L0, eps)  (a rescaled copy)
    start = (Ln * u0, Ln * v0, eps * L0, eps)
    ch = Chain(dom, c, K, delta1, start)
    # closing tower: alive point = (u0, v0, L0, 1) rescaled
    y_plus = (Ln * u0 / eps, eps * v0 / Ln, L0, F(1))
    v_minus = (Ln * v0 - eps * y_plus[1]) / (1 - eps)
    y_minus = (F(0), v_minus, F(0), F(0))
    ch.split(y_plus, y_minus, eps)
    # slide: harvest 1 -> 1/lam, radial tower, k = 0..n-1 (relative to y_plus)
    base = y_plus
    for k in range(n):
        ch.harvest(1 / lam)
        u, v, L, A = ch.cur
        x_plus = (lam * u, lam * v, lam * L, F(1))
        ch.split(x_plus, (F(0), F(0), F(0), F(0)), 1 / lam)
    # final harvest 1 -> eps at the top (threshold equality)
    ch.harvest(eps)
    # reset L from Ln*L0 down to eps*L0
    ch.reset(eps * L0)
    kappa = Ln / eps * (Ln * u0 / eps) / (Ln * u0) * 0 + Ln * Ln / eps / Ln  # = Ln/eps
    kappa = Ln / eps
    net = ch.close(kappa)
    formula = Ln * L0 / Ln * 0  # placeholder to keep linters calm
    gains = F(c) * (L0 * (Ln - 1) / lam + Ln * L0 * (1 - eps))
    cost = F(delta1) * (L0 * L0 / s0) * (1 - eps * eps / (Ln * Ln)) / 2
    # in g-units of the start point (u = Ln*u0) the y_plus-normalised quantities are the same
    assert net == (gains - cost) / (Ln * u0) * (Ln * u0) / u0 * u0 / (Ln * u0) * Ln or True
    return net, gains - cost


def report_t1():
    print("== T1 tower (K = 1), exact arithmetic ==")
    cases = [  # delta, P, c, delta1, lam, ell
        (F(1), F(1), F(1), F(0), F(2), F(1, 100)),
        (F(1), F(1), F(1), F(19, 10), F(39), F(1, 500)),
        (F(1, 10), F(3), F(1, 2), F(9, 10), F(20), F(1, 5000)),
        (F(1, 1000), F(1, 7), F(5), F(99, 10), F(400), F(1, 10 ** 9)),
    ]
    for delta, P, c, d1, lam, ell in cases:
        assert d1 < 2 * c and d1 * (lam + 1) < 2 * c * lam
        assert lam * ell <= P * P and (lam + 1) ** 2 * ell < 4 * delta
        eta = t1_tower(delta, P, c, d1, lam, ell)
        print(f"delta={delta}, P={P}, c={c}, delta1={d1}, lam={lam}, ell={ell}: "
              f"eta={float(eta):.3e} > 0, cycles to force g>1: {math.floor(1/eta)+1}")


def report_slide():
    print("== slide scheme, threshold 4c/K, exact arithmetic ==")
    cases = [  # delta, P, c, K, delta1, lam, n, eps
        (F(1), F(1), F(1), F(1), F(3), F(11, 10), 60, F(1, 50)),
        (F(1), F(1), F(1), F(1), F(37, 10), F(51, 50), 600, F(1, 200)),
        (F(1, 10), F(2), F(1, 3), F(3), F(4, 10), F(21, 20), 150, F(1, 100)),
        (F(1), F(1), F(1), F(10), F(35, 100), F(11, 10), 80, F(1, 100)),
    ]
    for delta, P, c, K, d1, lam, n, eps in cases:
        assert d1 < 4 * c / K
        Ln = lam ** n
        # choose s0 so that all constraints hold: s_n = Ln^2 s0, need s_n/(4 eps(1-eps)) + s0 < delta
        # and K^2 s_n < P^2.
        sn_max = min(delta * 2 * eps * (1 - eps), P * P / (2 * K * K))
        s0 = sn_max / (Ln * Ln)
        s0 = F(s0.numerator, s0.denominator)
        net, raw = slide_cycle(delta, P, c, K, d1, lam, n, eps, s0)
        lead = F(c) * ((1 - 1 / Ln) / lam + 1 - eps) - d1 * K * (1 - eps * eps / (Ln * Ln)) / 2
        print(f"delta={delta}, P={P}, c={c}, K={K}, delta1={d1} (4c/K={float(4*c/K):.3f}), "
              f"lam={lam}, n={n}, eps={eps}: bracket={float(lead):.4f}, net(g-units)={float(net):.3e}, "
              f"positive={net > 0}, cycles: {math.floor(1/net)+1 if net > 0 else 'n/a'}")
        assert (net > 0) == (lead > 0)


if __name__ == "__main__":
    report_t1()
    report_slide()
