"""Blind reconstruction B -- numerical checks for R1 (nu = t_+^gamma dt).

Paper numbering: R1 = Lemma lem:powerfield and Theorem I; the gamma = beta/2-1 control is Proposition G.

(a) Renormalised field W(t) = int_0^oo [k(t-tau) + tau^{-beta} 1_{tau>1}] tau^gamma dtau
    for t>0 and t<0, compared with the closed forms
        t>0: W = A(gamma) t^p - 1/p,      p = 1+gamma-beta,
        t<0: W = A_-(gamma) |t|^p - 1/p,
    A(gamma)  = 2 cos(pi b/2) G(1-b) G(1+g) sin(pi(b/2-g)) / (G(2+g-b) sin(pi(b-g))),
    A_-(gamma)= -G(1+g) G(b-g-1) / G(b).
(b) Direct evaluation of the pairing ell_nu(g) from the localisation formula
        ell = 1/2 iint_{JxJ} k(t-tau)[g(tau)-g(t)] dnu dnu + int_{R\\J} k(g nu) dnu,
    with J=(-1,3), g(t)=(2-t)^2(a+bt) on [0,2], g(0)=1, int g dnu = 0.
    gamma = beta/2 should give 0; gamma = beta/2-1 (Prop. G of the paper) should give
    Theta = pi cot(pi beta/2) B(beta/2, 1-beta)  (calibration of the code).
"""
import sys
import mpmath as mp

mp.mp.dps = 30


def k(x, b):
    if x > 0:
        return x ** (-b)
    if x < 0:
        return -((-x) ** (-b))
    return mp.mpf(0)


MPOW = 24


def qsing(f, L, m=MPOW):
    """int_0^L f(v) dv for f with an algebraic singularity at v=0: v = L w^m."""
    if L <= 0:
        return mp.mpf(0)
    return mp.quad(lambda w: f(L * w ** m) * L * m * w ** (m - 1) if w > 0 else mp.mpf(0), [0, 1])


def qsplit(f, L, jump):
    """int_0^L f, singular at 0, with a jump discontinuity at `jump` (if inside (0,L))."""
    if jump is not None and 0 < jump < L:
        return qsing(f, jump) + mp.quad(f, [jump, L])
    return qsing(f, L)


def tail_series(t, b, g, T, nmax=400):
    """int_T^oo [k(t-tau) + tau^{-b}] tau^g dtau for T > 2|t| (binomial series, exact)."""
    s = mp.mpf(0)
    for n in range(1, nmax):
        term = -mp.rf(b, n) / mp.factorial(n) * t ** n * T ** (g - b - n + 1) / (n + b - g - 1)
        s += term
        if abs(term) < mp.mpf(10) ** (-mp.mp.dps - 5):
            break
    return s


def W_field(t, b, g):
    """renormalised field of t_+^g dt at t != 0 by quadrature (independent of closed forms)."""
    t = mp.mpf(t)
    T = 4 * max(abs(t), 1)

    def F(tau, s):  # s = t - tau, supplied without cancellation
        val = k(s, b)
        if tau > 1:
            val += tau ** (-b)
        return val * tau ** g

    s = mp.mpf(0)
    if t > 0:
        s += qsplit(lambda tau: F(tau, t - tau), t / 2, mp.mpf(1))       # tau in [0, t/2]
        s += qsplit(lambda v: F(t - v, v), t / 2, t - 1)                 # tau = t - v
        s += qsplit(lambda v: F(t + v, -v), T - t, 1 - t)                # tau = t + v
    else:
        s += qsing(lambda tau: F(tau, t - tau), mp.mpf(1)) + mp.quad(lambda tau: F(tau, t - tau), [1, T])
    s += tail_series(t, b, g, T)
    return s


def A_plus(b, g):
    return (2 * mp.cos(mp.pi * b / 2) * mp.gamma(1 - b) * mp.gamma(1 + g) * mp.sin(mp.pi * (b / 2 - g))
            / (mp.gamma(2 + g - b) * mp.sin(mp.pi * (b - g))))


def A_minus(b, g):
    return -mp.gamma(1 + g) * mp.gamma(b - g - 1) / mp.gamma(b)


def part_a():
    print("=== (a) field of t_+^gamma, gamma in (beta-1, beta) ===")
    worst = mp.mpf(0)
    for b in [mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.8')]:
        for g in [b / 2, b / 2 - mp.mpf('0.1'), b / 2 + mp.mpf('0.1'), b - 1 + mp.mpf('0.05'), b - mp.mpf('0.05')]:
            p = 1 + g - b
            devs = []
            for t in ['0.01', '0.3', '1', '2.7', '25', '-0.2', '-1', '-7']:
                t = mp.mpf(t)
                W = W_field(t, b, g)
                if t > 0:
                    pred = A_plus(b, g) * t ** p - 1 / p
                else:
                    pred = A_minus(b, g) * abs(t) ** p - 1 / p
                devs.append(abs(W - pred))
                worst = max(worst, abs(W - pred))
            print("   deviations:", [mp.nstr(d, 3) for d in devs])
            print(f"beta={mp.nstr(b,3)} gamma={mp.nstr(g,4)}  A(gamma)={mp.nstr(A_plus(b,g),12)}"
                  f"  W(1)={mp.nstr(W_field(1,b,g),15)}  W(2.7)={mp.nstr(W_field(mp.mpf('2.7'),b,g),15)}")
        g = b / 2
        print(f"   gamma=beta/2: W(0.01),W(25) = {mp.nstr(W_field(mp.mpf('0.01'),b,g),20)}, "
              f"{mp.nstr(W_field(25,b,g),20)};  -2/(2-beta) = {mp.nstr(-2/(2-b),20)}")
    print("max |W_quad - W_closed form| over all cases:", mp.nstr(worst, 5))


def ell_direct(b, g, dps=20):
    old = mp.mp.dps
    mp.mp.dps = dps
    b = mp.mpf(b); g = mp.mpf(g)
    # g(t) = (2-t)^2 (a0 + b0 t) on [0,2]; int_0^2 (2-t)^2 t^c dt = 2^{c+3} B(c+1,3)
    I0 = 2 ** (g + 3) * mp.beta(g + 1, 3)
    I1 = 2 ** (g + 4) * mp.beta(g + 2, 3)
    a0 = mp.mpf(1) / 4
    b0 = -a0 * I0 / I1

    def gf(t):
        if t >= 2 or t < 0:
            return mp.mpf(0)
        return (2 - t) ** 2 * (a0 + b0 * t)

    # near part (by quadrature): iint_{0<=tau<t<3} (t-tau)^{-b} [g(tau)-g(t)] (t tau)^g
    def inner(t):
        if t == 0:
            return mp.mpf(0)
        gt = gf(t)
        f1 = lambda tau: (t - tau) ** (-b) * (gf(tau) - gt) * tau ** g      # tau in [0, t/2]
        f2 = lambda v: v ** (-b) * (gf(t - v) - gt) * (t - v) ** g          # tau = t - v, v in [0, t/2]
        return (qsplit(f1, t / 2, mp.mpf(2)) + qsplit(f2, t / 2, t - 2)) * t ** g

    near = qsing(inner, mp.mpf(1), 8) + mp.quad(inner, [1, 2, 3])

    # far part: int_3^oo k(g nu)(t) t^g dt with k(g nu)(t) = sum_{n>=1} (b)_n/n! t^{-b-n} m_n,
    # m_n = int_0^2 g(tau) tau^{g+n} dtau (m_0 = 0); exact Beta moments, series ratio 2/3.
    def mom(n):
        return a0 * 2 ** (g + n + 3) * mp.beta(g + n + 1, 3) + b0 * 2 ** (g + n + 4) * mp.beta(g + n + 2, 3)

    far = mp.mpf(0)
    for n in range(1, 2000):
        term = mp.rf(b, n) / mp.factorial(n) * mom(n) * mp.mpf(3) ** (g - b - n + 1) / (n + b - g - 1)
        far += term
        if abs(term) < mp.mpf(10) ** (-dps - 3):
            break
    mean = mom(0)
    res = near + far
    mp.mp.dps = old
    return res, mean


def part_b():
    print("=== (b) direct pairing ell_nu(g), g(0)=1, int g dnu = 0 ===")
    for b in ['0.5', '0.8']:
        bb = mp.mpf(b)
        val, mean = ell_direct(bb, bb / 2)
        print(f"beta={b} gamma=beta/2     : ell = {mp.nstr(val, 12)}   (mean of g: {mp.nstr(mean, 3)})")
        val, mean = ell_direct(bb, bb / 2 - 1)
        Theta = mp.pi * mp.cot(mp.pi * bb / 2) * mp.beta(bb / 2, 1 - bb)
        print(f"beta={b} gamma=beta/2-1   : ell = {mp.nstr(val, 12)}   Theta = {mp.nstr(Theta, 12)}")
        val, mean = ell_direct(bb, bb / 2 + mp.mpf('0.1'))
        print(f"beta={b} gamma=beta/2+0.1 : ell = {mp.nstr(val, 12)}   (should be nonzero)")


def part_c():
    """Prediction ell = -A(gamma) int g(t) t^p dnu(t) for gamma = beta/2 + 0.1 (pointwise criterion)."""
    old = mp.mp.dps
    mp.mp.dps = 25
    print("=== (c) predicted ell_nu(g) for gamma = beta/2 + 0.1 ===")
    for b in ['0.5', '0.8']:
        b = mp.mpf(b); g = b / 2 + mp.mpf('0.1'); p = 1 + g - b
        mom = lambda c, a0, b0: a0 * 2 ** (c + 3) * mp.beta(c + 1, 3) + b0 * 2 ** (c + 4) * mp.beta(c + 2, 3)
        a0 = mp.mpf(1) / 4
        I0 = 2 ** (g + 3) * mp.beta(g + 1, 3); I1 = 2 ** (g + 4) * mp.beta(g + 2, 3); b0 = -a0 * I0 / I1
        print(mp.nstr(b, 2), "predicted ell =", mp.nstr(-A_plus(b, g) * mom(g + p, a0, b0), 12))
    mp.mp.dps = old


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "abc"
    if "a" in which:
        part_a()
    if "b" in which:
        part_b()
    if "c" in which:
        part_c()
