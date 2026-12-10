"""Evidence for R5: gamma * int rho2 dpi_Phi / theta over admissible radial profiles.

pi_Phi has density proportional to e^Phi, Phi = chi (-Delta)^{-1} rho2 (radial).
Admissible: 0 <= rho2 <= theta*eta, int(theta*eta - rho2) <= pi*theta/2, eta = 1 on B_1, linear ramp to 0 on [1, 1.05].
Checks the identity int rho2 dpi = (1/chi) E_pi |grad Phi|^2 and the Cramer-Rao bound 4/(chi E_pi|X|^2).
theta = 1 (the quantity gamma*int rho2 dpi/theta only depends on gamma and the shape rho2/theta).
Run: python3 static_R5.py   (single thread, < 1 min)
"""
import numpy as np

rng = np.random.default_rng(12345)
NR = 6000
r = np.linspace(0.0, 2.0, NR + 1)
rc = 0.5 * (r[1:] + r[:-1])
dr = r[1] - r[0]
eta = np.clip((1.05 - rc) / 0.05, 0.0, 1.0)
eta_mass = np.sum(eta * 2 * np.pi * rc) * dr


def stats(rho2, chi):
    """rho2 on cells rc (theta=1).  Returns (I, fisher/chi, CR bound, E|X|^2, kappa)."""
    mu = chi * np.concatenate([[0.0], np.cumsum(rho2 * rc * dr)])        # at nodes r
    kappa = mu[-1]
    gradmag_c = 0.5 * (mu[1:] + mu[:-1]) / rc                             # |grad Phi| at cells
    # Phi at nodes: Phi(r) = -int_0^r mu/s ds (trapezoid; mu/s ~ s near 0)
    integrand = np.where(r > 0, mu / np.where(r > 0, r, 1.0), 0.0)
    Phi = -np.concatenate([[0.0], np.cumsum(0.5 * (integrand[1:] + integrand[:-1]) * dr)])
    Phic = 0.5 * (Phi[1:] + Phi[:-1])
    m = Phic.max()
    w = np.exp(Phic - m) * 2 * np.pi * rc * dr                               # inner weights
    # tail |x|>=2: e^{Phi(2)} (s/2)^{-kappa}; int_2^inf s^k (s/2)^{-kappa} 2 pi s ds = 2pi 2^{k+2}/(kappa-k-2)
    e2 = np.exp(Phi[-1] - m)
    Z = w.sum() + e2 * 2 * np.pi * 4 / (kappa - 2)
    I = np.sum(rho2 * w) / Z
    fisher = (np.sum(gradmag_c ** 2 * w) + e2 * kappa ** 2 * 2 * np.pi / kappa) / Z   # tail: kappa^2/s^2
    EX2 = (np.sum(rc ** 2 * w) + e2 * 2 * np.pi * 16 / (kappa - 4)) / Z
    Emu = (np.sum(0.5 * (mu[1:] + mu[:-1]) * w) + e2 * kappa * 2 * np.pi * 4 / (kappa - 2)) / Z
    return I, fisher / chi, 4.0 / (chi * EX2), EX2, kappa, Emu


def admissible(rho2):
    return np.all(rho2 >= -1e-12) and np.all(rho2 <= eta + 1e-12) and \
        np.sum((eta - rho2) * 2 * np.pi * rc) * dr <= np.pi / 2 + 1e-9


def project(rho2):
    rho2 = np.clip(rho2, 0.0, eta)
    eaten = np.sum((eta - rho2) * 2 * np.pi * rc) * dr
    if eaten > np.pi / 2:
        # restore uniformly-in-proportion toward eta
        lam = (eaten - np.pi / 2) / eaten
        rho2 = rho2 + lam * (eta - rho2)
    return rho2


for gamma in [100.0, 1000.0, 1e4]:
    chi = gamma
    print(f"\n===== gamma = {gamma:.0f}  (R5 claim: gamma*I >= 1-16/gamma = {1 - 16 / gamma:.4f}) =====")
    rows = []
    # (a) intact
    rows.append(("intact theta*eta", eta.copy()))
    # (b) core eaten to r_a = 1/sqrt2
    rows.append(("core B_{1/sqrt2} eaten", np.where(rc < 1 / np.sqrt(2), 0.0, eta)))
    # (c) partially eaten core lam on B_a, a^2 (1-lam) <= 1/2 : optimize
    best = (np.inf, None)
    for a in np.linspace(0.3, 1.0, 36):
        lam_min = max(0.0, 1 - 0.5 / a ** 2)
        for lam in np.geomspace(max(lam_min, 1e-5), 1.0, 60):
            if lam < lam_min:
                continue
            prof = np.where(rc < a, lam * eta, eta)
            if not admissible(prof):
                continue
            I = stats(prof, chi)[0]
            if I < best[0]:
                best = (I, (a, lam), prof)
    rows.append((f"partial core, best (a,lam)=({best[1][0]:.3f},{best[1][1]:.4g})", best[2]))
    # (d) random admissible step profiles
    worst_rand = (np.inf, None)
    for k in range(300):
        nshell = 30
        edges = np.sort(rng.uniform(0, 1.05, nshell - 1))
        vals = rng.uniform(0, 1, nshell) ** rng.uniform(0.2, 5)
        idx = np.searchsorted(edges, rc)
        prof = project(vals[idx] * eta)
        I = stats(prof, chi)[0]
        if I < worst_rand[0]:
            worst_rand = (I, prof)
    rows.append(("worst of 300 random step profiles", worst_rand[1]))
    # (e) local descent from the best partial-core profile: shell-wise multiplicative perturbations
    prof = best[2].copy()
    Ibest = stats(prof, chi)[0]
    shells = np.linspace(0, 1.05, 43)
    for it in range(1500):
        i = rng.integers(0, len(shells) - 1)
        mask = (rc >= shells[i]) & (rc < shells[i + 1])
        trial = prof.copy()
        trial[mask] = trial[mask] * np.exp(rng.normal(0, 0.5)) + rng.normal(0, 0.02) * eta[mask]
        trial = project(trial)
        It = stats(trial, chi)[0]
        if It < Ibest:
            prof, Ibest = trial, It
    rows.append(("random descent from best partial core", prof))
    for name, p in rows:
        I, fish, cr, EX2, kappa, Emu = stats(p, chi)
        assert admissible(p), name
        print(f"{name:52s} gamma*I={gamma * I:9.4f}  identity err={abs(I - fish) / I:.2e}  "
              f"CR bound*gamma={gamma * cr:7.4f}  E|X|^2={EX2:.4f}  E mu={Emu:.4f} (=2)  kappa={kappa:.1f}  "
              f"gamma*I/log(gamma)={gamma * I / np.log(gamma):.3f}")
