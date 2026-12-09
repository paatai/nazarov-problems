"""Blind reconstruction B -- numerical checks for R2.

Paper numbering: R2 = Lemma lem:screening and Theorem J.

nu = delta_{-1} + c_b rho(t) dt,  rho(t) = t_+^{b/2} (1/(1+t) + C),  C = (2-b)/(2b),  c_b = sin(pi b/2)/pi.
(a) key identity  c_b int_0^oo k(t-tau) tau^{b/2} (1+tau)^{-1} dtau = -(1+t)^{-b}  (t > 0);
(b) renormalised field W_nu(t), t>0, and W_nu(-1) (self-interaction excluded) by quadrature;
    predicted common value c_b (I_1 - 1/b), I_1 = int_1^oo tau^{-b/2}/(1+tau) dtau;
(c) W_nu(-1) - W_nu(1) as a function of the coefficient C (only C=(2-b)/(2b) works).
"""
import mpmath as mp

mp.mp.dps = 30
MPOW = 24


def k(x, b):
    if x > 0:
        return x ** (-b)
    if x < 0:
        return -((-x) ** (-b))
    return mp.mpf(0)


def qsing(f, L, m=MPOW):
    if L <= 0:
        return mp.mpf(0)
    return mp.quad(lambda w: f(L * w ** m) * L * m * w ** (m - 1) if w > 0 else mp.mpf(0), [0, 1])


def qsplit(f, L, jump):
    if jump is not None and 0 < jump < L:
        return qsing(f, jump) + mp.quad(f, [jump, L])
    return qsing(f, L)


def field_density(t, b, rho, renorm=True):
    """int_0^oo [k(t-tau) + renorm*tau^{-b} 1_{tau>1}] rho(tau) dtau for t != 0 (rho on (0,oo))."""
    t = mp.mpf(t)
    T = 4 * max(abs(t), 1)

    def F(tau, s):
        val = k(s, b)
        if renorm and tau > 1:
            val += tau ** (-b)
        return val * rho(tau)

    s = mp.mpf(0)
    if t > 0:
        s += qsplit(lambda tau: F(tau, t - tau), t / 2, mp.mpf(1))
        s += qsplit(lambda v: F(t - v, v), t / 2, t - 1)
        s += qsplit(lambda v: F(t + v, -v), T - t, 1 - t)
    else:
        s += qsing(lambda tau: F(tau, t - tau), mp.mpf(1)) + mp.quad(lambda tau: F(tau, t - tau), [1, T])

    # tail tau >= T: tau = T/u, u = w^m (algebraic singularity of the integrand at u = 0)
    def ftail(u):
        if u == 0:
            return mp.mpf(0)
        tau = T / u
        if renorm:
            val = -tau ** (-b) * mp.expm1(-b * mp.log1p(-t / tau))   # k(t-tau) + tau^{-b}
        else:
            val = k(t - tau, b)
        return val * rho(tau) * T / u ** 2

    s += qsing(ftail, mp.mpf(1))
    return s


def main():
    for b in [mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.8')]:
        cb = mp.sin(mp.pi * b / 2) / mp.pi
        print(f"=== beta = {mp.nstr(b, 3)} ===")
        rho1 = lambda tau: tau ** (b / 2) / (1 + tau)
        worst = mp.mpf(0)
        for t in ['0.001', '0.2', '1', '3.5', '40']:
            t = mp.mpf(t)
            lhs = cb * field_density(t, b, rho1, renorm=False)
            rhs = -(1 + t) ** (-b)
            worst = max(worst, abs(lhs - rhs))
        print("(a) key identity, max deviation over t in {0.001,0.2,1,3.5,40}:", mp.nstr(worst, 3))

        C = (2 - b) / (2 * b)
        rho = lambda tau: tau ** (b / 2) * (1 / (1 + tau) + C)
        I1 = qsing(lambda u: u ** (b / 2 - 1) / (1 + u), mp.mpf(1))   # tau = 1/u
        pred = cb * (I1 - 1 / b)
        Wm1 = cb * field_density(-1, b, rho)                       # atom: k(0)=0, no renorm term (|-1| = 1)
        vals = []
        for t in ['0.001', '0.2', '1', '3.5', '40']:
            t = mp.mpf(t)
            vals.append(k(t + 1, b) + cb * field_density(t, b, rho))
        print("(b) W(-1) =", mp.nstr(Wm1, 22), "  predicted c_b(I_1-1/b) =", mp.nstr(pred, 22))
        print("    max_t |W(t) - W(-1)| =", mp.nstr(max(abs(v - Wm1) for v in vals), 3))

        # (c) dependence on the coefficient C
        rho_a = lambda tau: tau ** (b / 2) / (1 + tau)
        rho_b = lambda tau: tau ** (b / 2)
        Fa_m1 = field_density(-1, b, rho_a); Fb_m1 = field_density(-1, b, rho_b)
        Fa_1 = field_density(1, b, rho_a); Fb_1 = field_density(1, b, rho_b)
        for CC in [C * mp.mpf('0.5'), C, C * mp.mpf('1.5')]:
            diff = cb * (Fa_m1 + CC * Fb_m1) - (k(2, b) + cb * (Fa_1 + CC * Fb_1))
            print(f"(c) C = {mp.nstr(CC, 8)}: W(-1) - W(1) = {mp.nstr(diff, 6)}")


if __name__ == "__main__":
    main()
