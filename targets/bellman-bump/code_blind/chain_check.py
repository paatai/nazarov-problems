"""Exact-arithmetic check of the two nonexistence chains in blind_reconstruction.md.

Every step is an instance of (M-c) [(c_K)], (M-d) [(d)], or (M-e)+(M-a) [(e) on a segment whose
other endpoint has u = 0, so B = 0 there].  With Fractions only, the script verifies:
  * every point lies in Omega-hat; every segment used lies in Omega-hat (the quadratics uv(t) and
    P^2 uv(t) - L(t)^2 are checked exactly on [0,1]) and its open part lies in int Omega-hat
    (exact strict checks: max uv < delta, and P^2 uv - L^2 > 0 on (0,1));
  * the (c_K) threshold K*u*v <= L <= P*sqrt(u*v) at every harvest point;
  * the barycentre identities;
  * the final point is the kappa-rescaled copy (kappa*u0, v0/kappa, L0, A0) of the start and the
    accumulated coefficient equals 1/kappa, so that g = B/u satisfies g(start) >= g(end) + net;
  * net equals the closed-form expression of the write-up and is > 0; it reports the number of
    cycles after which g(start) > 1 would be forced (contradiction with B <= u).
Usage: python3 chain_check.py
"""
from fractions import Fraction as F
import math


def quad_min_max(a2, a1, a0):
    """exact min and max of a2 t^2 + a1 t + a0 over [0,1], plus the interior vertex (or None)."""
    cand, tv = [F(0), F(1)], None
    if a2 != 0:
        t = -a1 / (2 * a2)
        if 0 < t < 1:
            cand.append(t)
            tv = t
    vals = [a2 * t * t + a1 * t + a0 for t in cand]
    return min(vals), max(vals), tv


class Domain:
    def __init__(self, delta, P):
        self.delta, self.P2 = F(delta), F(P) ** 2

    def contains(self, x):
        u, v, L, A = x
        return (0 <= A <= 1 and u >= 0 and v >= 0 and L >= 0 and u * v <= self.delta
                and L * L <= self.P2 * u * v)

    def segment_ok(self, y, z):
        if not (self.contains(y) and self.contains(z)):
            return False, "endpoint outside"
        uy, vy, Ly, Ay = y
        du, dv, dL, dA = (zi - yi for yi, zi in zip(y, z))
        # linear coordinates: nonnegativity and A in [0,1] follow from the endpoints.
        a2, a1, a0 = du * dv, uy * dv + vy * du, uy * vy          # u v (t)
        _, mx, _ = quad_min_max(a2, a1, a0)
        if not mx < self.delta:
            return False, "uv reaches delta on the segment"
        b2 = self.P2 * a2 - dL * dL                                # P^2 uv - L^2
        b1 = self.P2 * a1 - 2 * Ly * dL
        b0 = self.P2 * a0 - Ly * Ly
        mn, _, tv = quad_min_max(b2, b1, b0)
        if mn < 0:
            return False, "L > P sqrt(uv) on the segment"
        # strict positivity on the open interval (0,1)
        if tv is not None and b2 * tv * tv + b1 * tv + b0 == 0:
            return False, "P^2 uv - L^2 vanishes inside"
        if b2 == 0 and b1 == 0 and b0 == 0:
            return False, "P^2 uv - L^2 identically 0"
        # open segment: u, v, L > 0 and 0 < A < 1 (linear => check at t = 1/2 and endpoint signs)
        mid = tuple(yi + (zi - yi) / 2 for yi, zi in zip(y, z))
        if not (mid[0] > 0 and mid[1] > 0 and mid[2] > 0 and 0 < mid[3] < 1):
            return False, "open segment not interior (coordinates)"
        return True, "ok"


class Chain:
    """Tracks  B(start) >= coef * B(cur) + acc ."""

    def __init__(self, dom, c, K, delta1, start):
        self.dom, self.c, self.K, self.d1 = dom, F(c), F(K), F(delta1)
        assert dom.contains(start)
        self.start, self.cur, self.coef, self.acc = start, start, F(1), F(0)
        self.steps = 0

    def harvest(self, A_new):                     # (M-c): (c_K) at the current (u,v,L)
        u, v, L, A = self.cur
        assert 0 <= A_new <= A <= 1
        assert self.K * u * v <= L and L * L <= self.dom.P2 * u * v, "(c_K) region fails"
        self.acc += self.coef * self.c * u * L * (A - A_new)
        self.cur = (u, v, L, A_new)
        self.steps += 1

    def reset(self, L_new):                       # (M-d)
        u, v, L, A = self.cur
        assert u > 0 and v > 0 and 0 <= L_new <= L and L * L <= self.dom.P2 * u * v
        self.acc -= self.coef * self.d1 * (L * L - L_new * L_new) / (2 * v)
        self.cur = (u, v, L_new, A)
        self.steps += 1

    def split(self, y, z, theta):                 # (M-e)+(M-a): cur = theta*y + (1-theta)*z, u(z)=0
        assert z[0] == 0 and 0 < theta <= 1
        bary = tuple(theta * yi + (1 - theta) * zi for yi, zi in zip(y, z))
        assert bary == self.cur, ("barycentre mismatch", bary, self.cur)
        ok, msg = self.dom.segment_ok(z, y)
        assert ok, msg
        self.coef *= theta
        self.cur = y
        self.steps += 1

    def close(self, kappa):
        u0, v0, L0, A0 = self.start
        assert self.cur == (kappa * u0, v0 / kappa, L0, A0), "end is not a rescaled copy"
        assert self.coef * kappa == 1, "u-weighted mass not preserved"
        return self.acc / u0                      # g(start) >= g(end) + net


def t1_cycle(delta, P, c, delta1, lam, ell, w=F(1)):
    dom = Domain(delta, P)
    sigma = lam * ell
    X = (w, sigma / w, ell, 1 / lam)
    Y = (lam * w, ell / w, lam * ell, F(1))
    Z = (F(0), (lam + 1) * ell / w, F(0), F(0))
    ch = Chain(dom, c, 1, delta1, X)
    ch.split(Y, Z, 1 / lam)
    ch.harvest(1 / lam)
    ch.reset(ell)
    net = ch.close(lam)
    assert net == (lam - 1) * ell * (c - delta1 * (lam + 1) / (2 * lam))
    return net


def slide_cycle(delta, P, c, K, delta1, lam, n, eps, s0, u0=F(1)):
    dom = Domain(delta, P)
    Lam = lam ** n
    L0 = K * Lam * s0                 # (c_K) threshold equality at the top of the slide
    v0 = s0 / u0
    start = (Lam * u0, Lam * v0, eps * L0, eps)               # state right after a reset
    ch = Chain(dom, c, K, delta1, start)
    y_plus = (Lam * u0 / eps, eps * v0 / Lam, L0, F(1))         # closing tower (weight eps)
    y_minus = (F(0), (Lam * v0 - eps * y_plus[1]) / (1 - eps), F(0), F(0))
    ch.split(y_plus, y_minus, eps)
    for _ in range(n):                                          # slide
        ch.harvest(1 / lam)
        u, v, L, A = ch.cur
        ch.split((lam * u, lam * v, lam * L, F(1)), (F(0), F(0), F(0), F(0)), 1 / lam)
    ch.harvest(eps)                                             # final harvest at the top
    ch.reset(eps * L0)                                          # reset
    net = ch.close(Lam / eps)
    gains = c * (L0 * (Lam - 1) / lam + Lam * L0 * (1 - eps))
    cost = delta1 * (L0 * L0 / s0) * (1 - eps * eps / (Lam * Lam)) / 2
    assert net == gains - cost
    bracket = c * ((1 - 1 / Lam) / lam + 1 - eps) - delta1 * K * (1 - eps * eps / (Lam * Lam)) / 2
    assert net == Lam * L0 * bracket
    return net, bracket


def report_t1():
    print("== T1 tower (K = 1) ==")
    cases = [  # delta, P, c, delta1, lam, ell
        (F(1), F(1), F(1), F(0), F(2), F(1, 100)),
        (F(1), F(1), F(1), F(19, 10), F(39), F(1, 500)),
        (F(1, 10), F(3), F(1, 2), F(9, 10), F(20), F(1, 5000)),
        (F(1, 1000), F(1, 7), F(5), F(99, 10), F(400), F(1, 10 ** 9)),
    ]
    for delta, P, c, d1, lam, ell in cases:
        assert d1 < 2 * c and d1 * (lam + 1) < 2 * c * lam
        assert lam * ell <= P * P and (lam + 1) ** 2 * ell < 4 * delta
        eta = t1_cycle(delta, P, c, d1, lam, ell)
        print(f"  delta={delta}, P={P}, c={c}, delta1={d1}, lam={lam}, ell={ell}: "
              f"eta={float(eta):.3e} > 0; cycles forcing g > 1: {math.floor(1 / eta) + 1}")


def report_slide():
    print("== slide scheme (threshold 4c/K) ==")
    cases = [  # delta, P, c, K, delta1, lam, n, eps
        (F(1), F(1), F(1), F(1), F(3), F(11, 10), 60, F(1, 50)),
        (F(1), F(1), F(1), F(1), F(37, 10), F(51, 50), 400, F(1, 200)),
        (F(1, 10), F(2), F(1, 3), F(3), F(4, 10), F(21, 20), 150, F(1, 100)),
        (F(1), F(1), F(1), F(10), F(35, 100), F(11, 10), 80, F(1, 100)),
        (F(1), F(1), F(1), F(3), F(5, 4), F(11, 10), 80, F(1, 100)),  # delta1 > c, K = 3
    ]
    for delta, P, c, K, d1, lam, n, eps in cases:
        assert d1 < 4 * c / K
        Lam = lam ** n
        sn = min(delta * 2 * eps * (1 - eps), P * P / (2 * K * K))   # top-of-slide product
        s0 = sn / (Lam * Lam)
        net, br = slide_cycle(delta, P, c, K, d1, lam, n, eps, s0)
        cyc = (math.floor(1 / net) + 1) if net > 0 else None
        print(f"  delta={delta}, P={P}, c={c}, K={K}, delta1={d1} (4c/K={float(4 * c / K):.3f}, "
              f"rho_K c={float(3 * K / (K + F(1, 2)) ** 2 * c):.3f}), lam={lam}, n={n}, eps={eps}: "
              f"bracket={float(br):.4f}, net={float(net):.3e}, cycles forcing g>1: {cyc}")
        assert net > 0


def recipe(delta, P, c, K, delta1, u0=F(1)):
    """Parameter recipe of the write-up: tau = 1 - delta1 K/(4c), eps = tau/2, Lam = 4/tau,
    lam = Lam^(1/n) with 1/lam >= 1 - tau/4 (here: a rational lam slightly below that bound and
    Lam := lam^n >= 4/tau), s_n = min(eps(1-eps) delta, P^2/(2K^2)), s0 = s_n / Lam^2.
    Guaranteed: net >= c*tau*K*s_n."""
    tau = 1 - F(delta1) * K / (4 * c)
    assert 0 < tau <= 1
    eps = tau / 2
    lam = 1 / (1 - tau / 4)
    n = 1
    while lam ** n < 4 / tau:
        n += 1
    Lam = lam ** n
    sn = min(eps * (1 - eps) * delta, P * P / (2 * K * K))
    s0 = sn / (Lam * Lam)
    net, br = slide_cycle(delta, P, c, K, delta1, lam, n, eps, s0, u0=u0)
    # with Lam >= 4/tau and 1/lam = 1 - tau/4 the bracket is >= c*tau
    assert br >= c * tau, (float(br), float(c * tau))
    assert net >= c * tau * K * sn
    return tau, n, net


def report_recipe():
    print("== general recipe (any delta1 < 4c/K), exact ==")
    # (tau not too small: n ~ 4 log(4/tau)/tau steps of exact rational arithmetic)
    cases = [(F(1), F(1), F(1), F(1), F(3)), (F(1, 100), F(1, 3), F(2), F(1), F(7)),
             (F(1), F(5), F(1), F(7), F(1, 2)), (F(1, 10), F(1), F(1), F(20), F(19, 100)),
             (F(1), F(1), F(1), F(1), F(0))]
    for delta, P, c, K, d1 in cases:
        for u0 in (F(1), F(7, 3)):
            tau, n, net = recipe(delta, P, c, K, d1, u0=u0)
            print(f"  delta={delta}, P={P}, c={c}, K={K}, delta1={d1}, u0={u0}: tau={float(tau):.4f}, "
                  f"n={n}, net={float(net):.3e} >= c tau K s_n")


if __name__ == "__main__":
    report_t1()
    report_slide()
    report_recipe()
    print("all exact checks passed")
