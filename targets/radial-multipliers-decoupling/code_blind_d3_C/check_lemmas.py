# Curated by Paata Ivanisvili
# Numerical sanity checks for two analytic lemmas of blind_reconstruction_d3_C.md, Section 5.
#  (1) Lemma 5.4: || V[a(omega) phi(t - pi_omega P)] ||_{L^1(R^3)} <= C r delta^2 for a cap of radius delta >= r^{-1/2}.
#  (2) Lemma 5.2 (ii): the scalar product of two packets at distance V decays faster than any power of K'
#      if the amplitude vanishes within K' V^{-1/2} of the direction of tangency.
import numpy as np
from scipy.special import j0

rng = np.random.default_rng(5)

def bump(x):
    out = np.zeros_like(x)
    m = np.abs(x) < 1
    out[m] = np.exp(1 - 1 / (1 - x[m] ** 2))
    return out

RHO = np.linspace(0.5, 1.5, 161)
DR = RHO[1] - RHO[0]
CHI = bump((RHO - 1.0) / 0.5)

def cap_l1(r, delta, nsample=4000, nalpha=400):
    # amplitude a = bump(angle/(2 delta)), axially symmetric about theta; x - y0 = (R, z3)
    al = (np.arange(nalpha) + 0.5) * 2 * delta / nalpha
    wa = bump(al / (2 * delta)) * np.sin(al) * (2 * delta / nalpha)
    sa, ca = np.sin(al), np.cos(al)
    # sample (angle of x, |x|-r) : angle in [0, 6 delta], |x| - r in [-6, 6]
    amax, tmax = 6 * delta, 6.0
    nu = rng.uniform(0, amax, nsample)
    t = rng.uniform(-tmax, tmax, nsample)
    vals = np.empty(nsample)
    for i in range(nsample):
        s = r + t[i]
        z3, R = s * np.cos(nu[i]), s * np.sin(nu[i])
        ph = np.exp(2j * np.pi * np.outer(RHO, z3 * ca - r))
        J = 2 * np.pi * j0(2 * np.pi * R * np.outer(RHO, sa))
        vals[i] = abs(np.sum((RHO * CHI)[:, None] * ph * J * wa[None, :]) * DR)
    jac = 2 * np.pi * np.sin(nu) * (r + t) ** 2
    est = np.mean(vals * jac) * amax * 2 * tmax
    return est / (r * delta ** 2)

print("Lemma 5.4: L1 norm of a cap piece divided by r*delta^2")
for r in (100.0, 400.0, 1600.0):
    row = []
    for m in (1, 2, 4, 8):
        d = m / np.sqrt(r)
        if d <= 0.25:
            row.append((m, round(cap_l1(r, d), 3)))
    print("  r=%6.0f  (delta*sqrt(r), ratio):" % r, row, flush=True)

print("Lemma 5.2: V*|<G,G'>| for |Delta y| = V + h; amplitude 1 - bump(|omega-omega_0| sqrt(V)/(2K')), h = 0, 0.5, 2")
rho = np.linspace(0.5, 1.5, 401); dr = rho[1] - rho[0]; chi2 = bump((rho - 1) / 0.5) ** 2
for V in (1e3, 1e4):
    for Kp in (0, 1, 2, 4, 8, 16):
        out = []
        for h in (0.0, 0.5, 2.0):
            R = V + h
            # 1 - <omega,omega_0> = x, |omega-omega_0|^2 = 2x, d omega = 2 pi dx ; phase rho*(V - R(1-x))
            x = np.concatenate([np.linspace(0, 4000 / V, 200001)])
            amp = np.ones_like(x) if Kp == 0 else 1 - bump(np.sqrt(2 * x * V) / (2 * Kp))
            amp = amp * np.where(x < 2000 / V, 1.0, bump((x * V - 2000) / 2000))
            dx = x[1] - x[0]
            tot = 0
            for rr, c2 in zip(rho[::4], chi2[::4]):
                tot += c2 * np.trapezoid(amp * np.exp(2j * np.pi * rr * (V - R * (1 - x))), dx=dx)
            out.append(float("%.2e" % (V * 2 * np.pi * abs(tot) * dr * 4)))
        print("  V=%7.0f K'=%2d :" % (V, Kp), out, flush=True)
