"""Check of Prop. 4.7 / Cor. 4.8 in constructor_C.md: the explicit gauge g = eps*chi*phi_U.

For a log-spiral cone T = {y3 > |y'| psi(theta - beta log|y'|)} put
K_beta = {cot(vartheta) >= psi(varphi - beta log sin(vartheta))} on S^2, and for a gauge g
tau_g^2 = (1+u^2)((1-u p1)^2 + p1^2 + p2^2) - 1,  u = beta sin(vartheta),
p1 = d_varphi g / sin(vartheta),  p2 = d_vartheta g   (Lemma 4.5(c)).
g = eps * sum_k chi_k * (varphi - varphi_k), chi_k a smooth plateau bump around the k-th
component of Z = {omega in K_beta : |X| = m_X}.  The script evaluates max_{K_beta} tau_g on a
fine (vartheta, varphi) grid, at the threshold beta_0 = 1/m_X of Theorem U and beyond.
"""
import sys

sys.dont_write_bytecode = True
import numpy as np


def hfun(x):
    out = np.zeros_like(x)
    m = x > 0
    out[m] = np.exp(-1.0 / x[m])
    return out


def dhfun(x):
    out = np.zeros_like(x)
    m = x > 0
    out[m] = np.exp(-1.0 / x[m]) / x[m] ** 2
    return out


def step(x):
    a, b = hfun(x), hfun(1.0 - x)
    return a / (a + b)


def dstep(x):
    a, b = hfun(x), hfun(1.0 - x)
    da, db = dhfun(x), dhfun(1.0 - x)
    return (da * b + a * db) / (a + b) ** 2


def bump(s):
    """1 on |s| <= 1/2, 0 on |s| >= 1, smooth; returns (b, b')."""
    x = 2.0 - 2.0 * np.abs(s)
    return step(x), -2.0 * np.sign(s) * dstep(x)


def wrap(a):
    return (a + np.pi) % (2 * np.pi) - np.pi


def max_tau(psi, beta, centers, r_th, r_ph, eps, n_th=1500, n_ph=3000, th_rng=None, ph_rng=None):
    if th_rng is None:
        th = np.linspace(1e-4, np.pi - 1e-4, n_th)[:, None]
    else:
        th = np.linspace(th_rng[0], th_rng[1], n_th)[:, None]
    if ph_rng is None:
        ph = np.linspace(0.0, 2 * np.pi, n_ph, endpoint=False)[None, :]
    else:
        ph = np.linspace(ph_rng[0], ph_rng[1], n_ph)[None, :]
    s = np.sin(th)
    inK = (np.cos(th) / s) >= psi(ph - beta * np.log(s))
    dg_th = np.zeros((n_th, n_ph))
    dg_ph = np.zeros((n_th, n_ph))
    for (thc, phc) in centers:
        bt, dbt = bump((th - thc) / r_th)
        d = wrap(ph - phc)
        bp, dbp = bump(d / r_ph)
        chi = bt * bp
        dg_ph += eps * (bt * dbp / r_ph * d + chi)
        dg_th += eps * (dbt / r_th * bp * d)
    u = beta * s
    p1 = dg_ph / s
    p2 = dg_th
    t2 = (1 + u ** 2) * ((1 - u * p1) ** 2 + p1 ** 2 + p2 ** 2) - 1
    t2 = np.where(inK, t2, -np.inf)
    return np.sqrt(max(t2.max(), 0.0))


def run(name, psi, minpsi, centers_of_beta, r_th, r_ph, eps_list, betas):
    mX = 1.0 / np.sqrt(1 + max(minpsi, 0.0) ** 2)
    b0 = 1.0 / mX
    print(f"=== {name}: m_X = {mX:.6f}, threshold of Theorem U beta_0 = 1/m_X = {b0:.6f}")
    print("  max_K tau_g for g = eps*chi*phi_U (rows: beta, columns: eps)")
    print("  beta     " + "  ".join(f"eps={e:<6.3f}" for e in eps_list))
    for beta in betas:
        vals = [max_tau(psi, beta, centers_of_beta(beta), r_th, r_ph, e) for e in eps_list]
        print(f"  {beta:.4f}  " + "  ".join(f"{v:10.6f}" for v in vals))
    print()


if __name__ == "__main__":
    print("Explicit gauges of Prop. 4.7 at and beyond the threshold of Theorem U (constructor_C.md, Cor. 4.8)\n")

    P5 = lambda x: 1.0 + 0.3 * np.cos(2 * x)
    th1 = np.arctan2(1.0, 0.7)

    def centers_P5(beta):
        return [(th1, np.pi / 2 + beta * np.log(np.sin(th1)) + k * np.pi) for k in (0, 1)]

    b0 = np.sqrt(1.49)
    run("P5: psi=1+0.3cos(2x); Z = two points on the circle cot(vartheta)=0.7", P5, 0.7, centers_P5,
        0.3, 0.8, [0.0, 0.01, 0.02, 0.04], [b0, b0 + 0.01, b0 + 0.02, b0 + 0.04])

    P1 = lambda x: 0.3 + 0.5 * np.cos(2 * x)

    def centers_P1(beta):
        return [(np.pi / 2, np.pi / 2), (np.pi / 2, 3 * np.pi / 2)]

    run("P1: psi=0.3+0.5cos(2x); Z = two equatorial arcs {psi<=0}", P1, -0.2, centers_P1,
        0.3, 1.2, [0.0, 0.01, 0.02, 0.04], [1.0, 1.01, 1.02, 1.04])

    print("=== Refinement at beta_0, eps=0.01: fine grid on one bump patch (the two patches are congruent,")
    print("    psi being pi-periodic); outside the patches g=0 and tau = |beta| sin(vartheta)")
    for name, psi, beta, centers, r_th, r_ph in [
            ("P5", P5, b0, centers_P5(b0), 0.3, 0.8),
            ("P1", P1, 1.0, centers_P1(1.0), 0.3, 1.2)]:
        thc, phc = centers[0]
        th_rng = (max(thc - r_th - 0.01, 1e-4), min(thc + r_th + 0.01, np.pi - 1e-4))
        ph_rng = (phc - r_ph - 0.01, phc + r_ph + 0.01)
        for n in (1000, 2000, 3000):
            v = max_tau(psi, beta, [centers[0]], r_th, r_ph, 0.01, n_th=n, n_ph=n,
                        th_rng=th_rng, ph_rng=ph_rng)
            print(f"  {name}: patch grid {n}x{n} (spacing {(th_rng[1]-th_rng[0])/n:.1e} x {(ph_rng[1]-ph_rng[0])/n:.1e}):"
                  f" max tau_g on the patch = {v:.6f}")
        th = np.linspace(1e-4, np.pi - 1e-4, 2000)[:, None]
        ph = np.linspace(0.0, 2 * np.pi, 4000, endpoint=False)[None, :]
        s = np.sin(th)
        inK = (np.cos(th) / s) >= psi(ph - beta * np.log(s))
        off = np.ones_like(inK)
        for (tc, pc) in centers:
            off &= ~((np.abs(th - tc) < r_th) & (np.abs(wrap(ph - pc)) < r_ph))
        print(f"  {name}: off the patches, max_K |beta| sin(vartheta) = {beta * s.repeat(4000, 1)[inK & off].max():.6f}")
    print()
