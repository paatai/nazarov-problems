"""Rearrangement lemma, Poisson-Jensen sanity check, and spread-out exceptional sets (blind reconstruction A).

(1) Lemma R: if |{xi<0 : u(xi) < lambda(t)}| <= t for t >= t0 (lambda non-decreasing, >= 0) and w is non-increasing
    on [a,b), then  int_{-b}^{-a} u(xi) w(|xi|) dxi >= int_{t0}^{b-a} lambda(t) w(a+t) dt.  Random discretised tests.
(2) Poisson-Jensen chain of the R1 proof for p = q = 2, G(z) = F(-sqrt z) on the upper half-plane; check
    log|G(i y0)| <= boundary integral against the harmonic measure of D_R (pieces: R_-, the ray, the arc).
    (2a) F(zeta) = exp(-pi zeta^2) (Gaussian, threshold case): log|G| is harmonic, so equality must hold.
    (2b) F(zeta) = exp(-pi zeta^2)(1 + exp(-10 pi zeta - 25 pi)), i.e. hat f = e^{-pi xi^2} + e^{-pi (xi+5)^2}
         (a second bump of |hat f| at xi = -5 on R_-, and zeros of F inside the sector).
(3) Spread-out exceptional sets, p = 2: hat f = sum_k a_k exp(-pi (xi - xi_k)^2), so |f| <= C exp(-pi x^2) (B = pi).
    B'_eff(window) = least-squares coefficient of t^2 in -log g*(t) on a window, g = |hat f| chi_{R_-}.
    Finitely many bumps: small windows suggest B' < pi, but on large windows B' = pi (the majorant is asymptotic,
    only C0 grows). Infinitely many bumps at -2^k with a_k = exp(-pi 4^k): pointwise exponent pi/2, distributional
    B'_eff ~ 2.18, so sqrt(B B'_eff) ~ 2.61 < pi = b_2(2), consistent with R1.
"""
import numpy as np
from scipy import integrate


def lemma_R_tests(n_tests=300, seed=3):
    rng = np.random.default_rng(seed)
    h = 1e-3
    worst = np.inf
    for _ in range(n_tests):
        q = rng.uniform(1.1, 4)
        Bp = rng.uniform(0.2, 3)
        t0 = rng.uniform(0, 1)
        N = 20000
        s = (np.arange(N) + 0.5) * h  # cells of R_- (s = |xi|)
        lam = lambda t: np.maximum(Bp * t ** q - 0.3, 0.0)
        # extremal arrangement u0(s) = lambda(s), then permute blocks and add nonnegative noise (keeps the hypothesis)
        u = lam(s)
        blocks = u.reshape(200, -1)
        u = blocks[rng.permutation(200)].reshape(-1) + rng.exponential(0.5, N) * (rng.random(N) < 0.2)
        a = rng.uniform(0, 3)
        b = a + rng.uniform(1, 15)
        mask = (s >= a) & (s < b)
        w = np.where(mask, 1.0 / (1 + (s - a) ** rng.uniform(0.5, 3)), 0.0)
        lhs = np.sum(u * w) * h
        tt = (np.arange(int((b - a) / h)) + 0.5) * h
        k = np.clip(np.searchsorted(s, a + tt), 0, N - 1)  # grid index of a + t, so w[k] = w(a + t)
        rhs = np.sum(np.where(tt >= t0, lam(tt), 0.0) * w[k]) * h
        worst = min(worst, lhs - rhs)
    print(f"(1) Lemma R: min over {n_tests} random tests of (LHS - RHS) = {worst:.4e}  (>= 0 up to discretisation)")
    # tightness: u = +large on [0,a), u(s) = lambda(s - a) on [a, inf), t0 = 0; then equality holds
    q, Bp, a, b = 2.0, 1.0, 1.5, 9.0
    N = 20000
    s = (np.arange(N) + 0.5) * h
    lam = lambda t: Bp * t ** q
    u = np.where(s < a, 1e6, lam(np.maximum(s - a, 0)))
    w = np.where((s >= a) & (s < b), 1.0 / (1 + (s - a) ** 2), 0.0)
    lhs = np.sum(u * w) * h
    tt = (np.arange(int((b - a) / h)) + 0.5) * h
    rhs = np.sum(lam(tt) / (1 + tt ** 2)) * h
    print(f"    tightness case: LHS = {lhs:.6f}, RHS = {rhs:.6f}")


def logF(zeta):
    """log|F| for F(zeta) = exp(-pi zeta^2) (1 + exp(-10 pi zeta - 25 pi)), i.e. f = e^{-pi x^2}(1 + e^{-10 pi i x}).
    hat f = e^{-pi xi^2} + e^{-pi (xi+5)^2}: a second bump at xi = -5 on R_-. Zeros of F at
    zeta = -2.5 - i(2k+1)/10, k >= 0, inside the third quadrant (the sector for q = 2)."""
    w = -10 * np.pi * zeta - 25 * np.pi
    m = np.maximum(w.real, 0.0)
    return -np.pi * (zeta ** 2).real + m + np.log(np.abs(np.exp(-m) + np.exp(w - m)))


def P_diam(z0, t, R):
    y0 = z0.imag
    return (y0 / np.pi) * (1.0 / np.abs(t - z0) ** 2 - R ** 2 / np.abs(R ** 2 - t * z0) ** 2)


def Q_arc(z0, psi, R):
    w = R * np.exp(1j * psi)
    return (R ** 2 - abs(z0) ** 2) / (2 * np.pi) * (1.0 / np.abs(w - z0) ** 2 - 1.0 / np.abs(w - np.conj(z0)) ** 2)


def quad_pieces(fun, a, b, n):
    edges = np.linspace(a, b, n + 1)
    return sum(integrate.quad(fun, edges[i], edges[i + 1], limit=200, epsabs=1e-11)[0] for i in range(n))


def poisson_jensen_check():
    print("(2a) Gaussian f = e^{-pi x^2} (threshold case B = B' = pi, p = 2): G(z) = e^{-pi z}, equality expected")
    lg = lambda zeta: -np.pi * (zeta ** 2).real
    for y0 in [0.5, 3.0]:
        z0 = 1j * y0
        for R in [50.0, 3200.0]:
            rr = np.sqrt(R)
            pos = quad_pieces(lambda s: lg(-s + 0j) * 2 * s * P_diam(z0, s * s, R), 0, rr, 200)
            neg = quad_pieces(lambda tau: lg(-1j * tau) * 2 * tau * P_diam(z0, -tau * tau, R), 0, rr, 200)
            arc = quad_pieces(lambda ps: lg(-rr * np.exp(0.5j * ps)) * Q_arc(z0, ps, R), 0, np.pi, 200)
            print(f"   y0={y0}, R={R:6.0f}: R_- part {pos:9.4f} (vs -y0 log R = {-y0*np.log(R):9.4f}), ray part {neg:9.4f}, "
                  f"arc {arc:8.4f}, total {pos+neg+arc:+.2e} = log|G(z0)| = 0")
    print("(2b) Poisson-Jensen chain, p = q = 2, F = e^{-pi zeta^2}(1 + e^{-10 pi zeta - 25 pi}) (bump at -5, zeros inside):")
    print("    pieces are integrated in the original variable: zeta = -s on R_-, zeta = -i tau on the ray, arc |zeta| = sqrt R")
    for y0 in [0.5, 2.0, 10.0]:
        z0 = 1j * y0
        for R in [50.0, 400.0, 3200.0]:
            rr = np.sqrt(R)
            pos = quad_pieces(lambda s: logF(np.array(-s + 0j)) * 2 * s * P_diam(z0, s * s, R), 0, rr, 400)
            neg = quad_pieces(lambda tau: logF(np.array(-1j * tau)) * 2 * tau * P_diam(z0, -tau * tau, R), 0, rr, 400)
            arc = quad_pieces(lambda ps: logF(np.array(-rr * np.exp(0.5j * ps))) * Q_arc(z0, ps, R), 0, np.pi, 400)
            lhs = float(logF(np.array(-np.sqrt(z0))))
            rhs = pos + neg + arc
            print(f"   y0={y0:5.1f} R={R:6.0f}: log|G(z0)|={lhs:10.5f} <= {rhs:10.5f}  gap={rhs - lhs:8.5f} "
                  f"[R_- part {pos:9.3f}, ray part {neg:9.3f}, arc {arc:8.3f}]")


def log_rearrangement(loga, xik, xi_max, h=1e-3):
    """log of the decreasing rearrangement of g = |sum_k a_k exp(-pi (xi - xi_k)^2)| on (-xi_max, 0), positive a_k."""
    xi = -np.arange(h / 2, xi_max, h)
    terms = np.array([la - np.pi * (xi - xk) ** 2 for la, xk in zip(loga, xik)])
    m = terms.max(axis=0)
    logg = m + np.log(np.exp(terms - m).sum(axis=0))
    ls = np.sort(logg)[::-1]
    t = (np.arange(len(ls)) + 1) * h
    return t, ls


def window_fit(t, ls, lo, hi):
    sel = (t > lo) & (t < hi)
    A = np.vstack([t[sel] ** 2, t[sel], np.ones(sel.sum())]).T
    return np.linalg.lstsq(A, -ls[sel], rcond=None)[0][0]


def spread_examples():
    print("(3) spread-out bumps, p = 2, f = e^{-pi x^2} sum_k a_k e^{2 pi i xi_k x} (so B = pi):")
    print("    B'_eff(window) = coefficient of t^2 in a fit of -log g*(t) on the window; the majorant definition is asymptotic")
    cases = {
        "one bump at 0": ([0.0], [0.0]),
        "one bump at -40": ([0.0], [-40.0]),
        "bumps at 0 and -40": ([0.0, 0.0], [0.0, -40.0]),
    }
    windows = [(6, 12), (100, 200), (300, 450)]
    for name, (la, xk) in cases.items():
        t, ls = log_rearrangement(la, xk, 520)
        vals = [window_fit(t, ls, lo, hi) for lo, hi in windows]
        print(f"   {name:22s}: " + ", ".join(f"t in {w}: B'={v:.4f}" for w, v in zip(windows, vals)))
    # infinitely many bumps spreading to -infinity (truncated): xi_k = -2^k, a_k = exp(-pi theta 4^k)
    theta = 1.0
    K = 9
    xk = [-(2.0 ** k) for k in range(K)]
    la = [-np.pi * theta * 4.0 ** k for k in range(K)]
    t, ls = log_rearrangement(la, xk, 2.0 ** (K - 1) * 1.2)
    # pointwise exponent of the same function: -log|hat f(-s)|/s^2 along s = 2^{k+1} (between bumps)
    s_pw = np.array([2.0 ** (k + 1) for k in range(2, K - 1)])
    lg = np.array([max(l - np.pi * (-s + 2.0 ** j) ** 2 for j, l in enumerate(la)) for s in s_pw])
    print(f"   bumps at -2^k, a_k=e^(-pi 4^k): pointwise -log|hat f(-s)|/s^2 at s=2^(k+1): "
          + ", ".join(f"{v:.4f}" for v in -lg / s_pw ** 2) + "  (-> pi/2)")
    for lo, hi in [(5, 10), (20, 40), (80, 160)]:
        Bp = window_fit(t, ls, lo, hi)
        print(f"   bumps at -2^k, a_k=e^(-pi 4^k): t in ({lo},{hi}): distributional B'_eff={Bp:.4f}, "
              f"sqrt(B B'_eff)={np.sqrt(np.pi * Bp):.4f} < pi")


if __name__ == "__main__":
    lemma_R_tests()
    poisson_jensen_check()
    spread_examples()
