r"""Hostile audit G, evidence only: the window functionals of constructor_G.md, section 2, on measures WITHOUT (H1).

nu = A t_+^lam dt + B t_+^sig dt,  lam = beta/2 - 1,  sig = beta/2.
* t_+^lam violates (H1) at 0, and 0 is not admissible; the paper's Prop. G gives ell(g) = Theta g(0).
* t_+^sig is k-reflectionless (Theorem I); W = -2/(2-beta) on [0, inf).
* Lemma 6.3 of constructor_G: ell_nu(g) = A^2 Theta g(0) (the cross term AB vanishes).
The field of nu is constant on (0, inf): c = 2A/beta - 2B/(2-beta).

Prediction from Lemma 2.1, Lemma 2.2, Prop. 2.3 and Lemma 2.4 of constructor_G (which need only restricted growth and
admissible cut points), combined with ell(g) = A^2 Theta g(0):
    Gamma_Omega(g) = c int_Omega g dnu - A^2 Theta g(0) 1[0 in interior of Omega].
Here Gamma_Omega(g) = 1/2 iint_{Omega^2} k(t-tau)(g(t)-g(tau)) + int_Omega g W^Omega, where
W^Omega(t) = int_{R \ Omega} [k(t-tau) - k(-tau) 1{|tau|>1}] dnu(tau) - int_Omega k(-tau) 1{|tau|>1} dnu(tau).
Everything is computed directly by iterated quadrature; nothing uses Lemma 2.2, Prop. 2.3 or Lemma 6.3.
"""
import mpmath as mp

mp.mp.dps = 18


def setup(beta):
    lam, sig = beta / 2 - 1, beta / 2
    theta = mp.pi * mp.cot(mp.pi * beta / 2) * mp.beta(beta / 2, 1 - beta)
    return lam, sig, theta


def int_rho(f, lo, hi, A, B, beta):
    """int_lo^hi f(tau) (A tau^lam + B tau^sig) dtau, 0 <= lo < hi; substitution tau = s^q, q = 2/beta, if lo = 0."""
    lam, sig, _ = setup(beta)
    if lo == 0:
        q = 2 / beta
        # tau^lam dtau = q ds, tau^sig dtau = q s^{q(sig+1)-1} ds
        g = lambda s: f(s ** q) * q * (A + B * s ** (q * (sig + 1) - 1))
        S = hi ** (1 / q)
        return mp.quad(g, [0, S / 2, S])
    return mp.quad(lambda tau: f(tau) * (A * tau ** lam + B * tau ** sig), [lo, (lo + hi) / 2, hi])


def W_window(t, a, b, A, B, beta):
    """Exterior field W^Omega(t) for Omega = (a, b], t in (max(a,0), b]; nu lives on (0, inf)."""
    tot = mp.mpf(0)
    if a > 0:  # exterior mass on (0, a]; there tau < t
        tot += int_rho(lambda tau: (t - tau) ** (-beta), 0, min(a, 1), A, B, beta)
        if a > 1:
            tot += int_rho(lambda tau: (t - tau) ** (-beta) + tau ** (-beta), 1, a, A, B, beta)
    # exterior mass on (b, inf); there k(t-tau) = -(tau-t)^-beta
    if b < 1:
        tot += int_rho(lambda tau: -(tau - t) ** (-beta), b, 1, A, B, beta)
        start = mp.mpf(1)
    else:
        start = mp.mpf(b)
    # tau^-beta - (tau-t)^-beta = -tau^-beta expm1(-beta log1p(-t/tau)) ~ -beta t tau^{-1-beta}
    lam, sig, _ = setup(beta)
    f = lambda tau: -tau ** (-beta) * mp.expm1(-beta * mp.log1p(-t / tau)) * (A * tau ** lam + B * tau ** sig)
    M = start + 10
    tot += mp.quad(f, [start, start + 1, M])
    # tail: tau = M v^{-2/beta} makes the leading term tau^{-1-beta/2} dtau constant in v
    p = 2 / beta
    tot += mp.quad(lambda v: f(M * v ** (-p)) * M * p * v ** (-p - 1), [0, mp.mpf(1) / 4, 1])
    # - C_Omega = + int_{Omega, tau > 1} tau^-beta dnu
    if b > 1:
        tot += int_rho(lambda tau: tau ** (-beta), max(a, 1), b, A, B, beta)
    return tot


def Gamma(g, a, b, A, B, beta, self_kernel=None):
    """Gamma_Omega(g); self_kernel(t, tau) = k(t-tau)(g(t)-g(tau)) for tau < t (None if g is constant)."""
    lo = max(a, 0)
    ext = int_rho(lambda t: g(t) * W_window(t, a, b, A, B, beta), lo, b, A, B, beta)
    if self_kernel is None:
        return ext
    inner = lambda t: int_rho(lambda tau: self_kernel(t, tau), lo, t, A, B, beta)
    return ext + int_rho(inner, lo, b, A, B, beta)


def moment(m, a, b, A, B, beta):
    """int_Omega t^m dnu, exactly."""
    lam, sig, _ = setup(beta)
    lo = max(a, 0)
    e1, e2 = m + lam + 1, m + sig + 1
    return A * (b ** e1 - lo ** e1) / e1 + B * (b ** e2 - lo ** e2) / e2


if __name__ == "__main__":
    worst = 0
    for beta_f in [0.3, 0.5, 0.8]:
        beta = mp.mpf(beta_f)
        lam, sig, theta = setup(beta)
        print(f"beta = {beta_f}: Theta = {mp.nstr(theta, 14)}")
        gs = {
            "1": (lambda t: mp.mpf(1), None, 0, 1),
            "t": (lambda t: t, lambda t, tau: (t - tau) ** (1 - beta), 1, 0),
            "t^2": (lambda t: t * t, lambda t, tau: (t - tau) ** (1 - beta) * (t + tau), 2, 0),
        }
        for (A, B) in [(1, 0), (0, 1), (1, 1), (1, 3), (2, 1)]:
            c = 2 * mp.mpf(A) / beta - 2 * mp.mpf(B) / (2 - beta)
            for (a, b) in [(-1, 1), (-0.5, 0.7), (-1, 2.5), (0.25, 1), (0.5, 2), (1.5, 3)]:
                a, b = mp.mpf(a), mp.mpf(b)
                for name, (g, sk, m, g0) in gs.items():
                    if name != "1" and not ((A, B) in [(1, 1), (1, 0)] and b <= 1):
                        continue
                    G = Gamma(g, a, b, A, B, beta, sk)
                    inside = 1 if (a < 0 < b) else 0
                    defect = inside * A * A * theta * g0
                    pred = c * moment(m, a, b, A, B, beta) - defect
                    err = abs(G - pred) / (1 + abs(pred))
                    worst = max(worst, err)
                    print(f"  (A,B)=({A},{B}) Omega=({mp.nstr(a,3)},{mp.nstr(b,3)}] g={name:3s}: "
                          f"Gamma={mp.nstr(G, 14):>20s} predicted={mp.nstr(pred, 14):>20s} "
                          f"rel.err={mp.nstr(err, 2):>8s} defect={mp.nstr(defect, 10)}")
    print("max relative error:", mp.nstr(worst, 3))
