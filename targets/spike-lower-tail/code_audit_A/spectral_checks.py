"""Hostile audit A (N095, spike-lower-tail): checks of the spectral estimates behind S(c), S(d) and S(e) of constructor_A.md.

(a) S(c), m = 2: for p = e^{-|l|^2} + sum_k e^{(2-eps)k} [psi(e^k(l - k e1)) + psi(e^k(l + k e1))] (psi a radial smooth bump,
    1 on B(0,1/2), 0 outside B(0,1)), the ball mass at the centres k e1 bounds rho^#(r) below; compare with the bound
    pi (2e)^{eps-2} r^eps of section 8 for r in [1e-12, 1/(2e)].
(b) Lemma 9.1 and Remark 9.3(ii)(1): nu_gamma with density proportional to |sin theta|^{-gamma} on the circle: omega <= omega*
    <= 2 omega, ball masses >= omega*(2r), and the exponent of omega(delta) (expected 1 - gamma). The distribution function is
    computed exactly (incomplete beta function); a midpoint rule underestimates the mass at the singularity by about
    |zeta(gamma, 1/2)| h^(1-gamma) and biases the fitted exponent.
(c) S(e) Step 1: for the packet psi(x) = 2 J_1(r|x|)/(r|x|) of the uniform measure on B(lam0, r) in R^2, the minimum of
    h^2 + (d_{f2} h)^2 (amplitude 1) over r|x| <= 1/20 and directions f2 within 0.05 rad of lam0/|lam0| is >= 0.8 when
    |lam0| >= 1; negative control |lam0| < 1.

Run: OMP_NUM_THREADS=1 nice -n 10 python3 -B spectral_checks.py
"""
import numpy as np
from scipy import integrate, special


def psi_profile(s):
    s = np.asarray(s, dtype=float)
    out = np.zeros_like(s)
    out[s <= 0.5] = 1.0
    mid = (s > 0.5) & (s < 1.0)
    tau = (1.0 - s[mid]) / 0.5
    e1 = np.exp(-1.0 / np.maximum(tau, 1e-300))
    e2 = np.exp(-1.0 / np.maximum(1.0 - tau, 1e-300))
    out[mid] = e1 / (e1 + e2)
    return out


def part_a():
    rows = []
    # I(rho) = 2 pi int_0^rho psi(s) s ds for rho <= 1 (bump of unit width), tabulated
    sg = np.linspace(0, 1, 200001)
    integrand = 2 * np.pi * psi_profile(sg) * sg
    I = np.concatenate([[0.0], np.cumsum(0.5 * (integrand[1:] + integrand[:-1]) * np.diff(sg))])
    for eps in (0.5, 1.0, 1.5):
        rs = np.logspace(-12, np.log10(1 / (2 * np.e)), 400)
        worst = np.inf
        for r in rs:
            best = 0.0
            for k in range(1, 40):
                w, Hk = np.exp(-k), np.exp((2 - eps) * k)
                rho = min(r / w, 1.0)
                mass = Hk * w * w * np.interp(rho, sg, I)
                best = max(best, mass)
            worst = min(worst, best / (np.pi * (2 * np.e) ** (eps - 2) * r ** eps))
        rows.append((eps, worst))
    return rows


def cdf_sin_power(t, gamma):
    """Exact distribution function on [0, 2 pi] of the probability density proportional to |sin theta|^(-gamma)."""
    a = (1.0 - gamma) / 2.0
    full = special.beta(a, 0.5)  # = 2 * int_0^{pi/2} sin^(-gamma)

    def quarter(s):  # int_0^s sin^(-gamma), 0 <= s <= pi/2, via u = sin^2
        return 0.5 * full * special.betainc(a, 0.5, np.sin(s) ** 2)

    t = np.asarray(t, dtype=float)
    tt = np.mod(t, 2 * np.pi)
    k = np.floor(t / (2 * np.pi))
    per = full  # mass of [0, pi]
    h = np.mod(tt, np.pi)
    base = np.where(tt >= np.pi, per, 0.0)
    out = base + np.where(h <= np.pi / 2, quarter(np.minimum(h, np.pi / 2)),
                          full - quarter(np.clip(np.pi - h, 0, np.pi / 2)))
    return (out + k * 2 * per) / (2 * per)  # distribution function extended periodically (+1 per turn)


def part_b():
    rows = []
    n = 400_000
    grid = np.arange(n) * (2 * np.pi / n)
    for gamma in (0.0, 0.5, 0.8):
        res = []
        for delta in (1e-4, 1e-3, 1e-2, 1e-1):
            # arcs [s, s + len]: grid of left ends plus the arcs centred at the singular points 0 and pi
            starts = np.concatenate([grid, [-delta / 2, np.pi - delta / 2, 2 * np.pi - delta / 2]])
            def arc_max(length, wrap):
                s = starts if wrap else starts[(starts >= 0) & (starts + length <= 2 * np.pi)]
                return float(np.max(cdf_sin_power(s + length, gamma) - cdf_sin_power(s, gamma)))
            omega = arc_max(delta, wrap=False)       # Lakshmi Priya's omega_nu (no wrap-around through angle 0)
            omega_star = arc_max(delta, wrap=True)   # closed arcs anywhere on the circle
            r = delta / 2
            ball = arc_max(4 * np.arcsin(r / 2), wrap=True)  # nu(B(e^{i theta}, r)) = arc of length 4 arcsin(r/2)
            res.append((delta, omega, omega_star, ball,
                        omega <= omega_star + 1e-12 and omega_star <= 2 * omega + 1e-12, ball >= omega_star - 1e-12))
        d = np.array([q[0] for q in res])
        om = np.array([q[1] for q in res])
        slope = np.polyfit(np.log(d), np.log(om), 1)[0]
        rows.append((gamma, res, slope))
    return rows


def part_c():
    rows = []
    rng = np.random.default_rng(3)
    for lam in (0.3, 0.6, 1.0, 2.0, 5.0):
        for r in (0.01, 0.001):
            Rmax = 1 / (20 * r)
            nx = 400000
            rad = Rmax * np.sqrt(rng.uniform(0, 1, nx))
            ang = rng.uniform(0, 2 * np.pi, nx)
            # lam0 = lam * e2 with e2 = (0, 1); sample also a dense line along e2 to resolve the phase
            x1 = np.concatenate([rad * np.cos(ang), np.zeros(20001)])
            x2 = np.concatenate([rad * np.sin(ang), np.linspace(-Rmax, Rmax, 20001)])
            rr = np.sqrt(x1 ** 2 + x2 ** 2)
            z = np.maximum(r * rr, 1e-12)
            psi = 2 * special.j1(z) / z
            dpsi_dr = -2 * r * special.jv(2, z) / z
            ux, uy = np.where(rr > 0, x1 / np.maximum(rr, 1e-300), 0), np.where(rr > 0, x2 / np.maximum(rr, 1e-300), 0)
            phase = lam * x2
            a = np.cos(phase) * psi
            worst = np.inf
            for alpha in np.linspace(-0.05, 0.05, 11):
                f2 = np.array([np.sin(alpha), np.cos(alpha)])
                # d_{f2} Re(e^{i lam x2} psi) = Re(i lam f2[1] e^{i phase} psi + e^{i phase} d_{f2} psi)
                d_psi = dpsi_dr * (f2[0] * ux + f2[1] * uy)
                dh = -lam * f2[1] * np.sin(phase) * psi + np.cos(phase) * d_psi
                worst = min(worst, float(np.min(a ** 2 + dh ** 2)))
            rows.append((lam, r, worst))
    return rows


if __name__ == "__main__":
    print("(a) S(c), m = 2: min over r in [1e-12, 1/(2e)] of [max_k mass(B(k e1, r))] / [pi (2e)^(eps-2) r^eps]  (>= 1 expected)")
    for eps, worst in part_a():
        print(f"    eps = {eps}: {worst:.4f}")
    print("(b) Lemma 9.1, nu_gamma ~ |sin theta|^(-gamma):  delta, omega, omega*, ball mass at r = delta/2, "
          "[omega <= omega* <= 2 omega], [ball >= omega*]; fitted exponent of omega (expected 1 - gamma)")
    for gamma, res, slope in part_b():
        print(f"    gamma = {gamma}: exponent {slope:.3f}")
        for q in res:
            print(f"      {q[0]:.0e} {q[1]:.5f} {q[2]:.5f} {q[3]:.5f} {q[4]} {q[5]}")
    print("(c) S(e) Step 1: min of h^2 + (d_f2 h)^2 over r|x| <= 1/20, |angle(f2, lam0)| <= 0.05 (>= 0.8 needed; "
          "the proof uses |lam0| >= 1)")
    for lam, r, worst in part_c():
        print(f"    |lam0| = {lam}, r = {r}: {worst:.4f}  {'>= 0.8' if worst >= 0.8 else '< 0.8'}")
