# Curated by Paata Ivanisvili
# Numerical sanity checks for two analytic lemmas of blind_reconstruction_d3_C.md, Section 5.
#  (1) Lemma 5.4: || V[a(omega) phi(t - pi_omega P)] ||_{L^1(R^3)} <= C r delta^2 for a cap of radius ~ delta >= r^{-1/2}.
#      V G(y0 + sigma nu) = int_S a(omega) phi1(sigma<nu,omega> - r) d omega,  phi1^ = rho chi(rho);
#      with s = <nu,omega> this is int A_nu(s) phi1(sigma s - r) ds, A_nu(s) = int a d psi over the circle <nu,omega> = s.
#  (2) Lemma 5.2 (ii): the scalar product of two packets at distance V decays faster than any power of K'
#      if the amplitude vanishes within K' V^{-1/2} of the direction of tangency.
import numpy as np

def bump(x):
    x = np.asarray(x, float)
    out = np.zeros_like(x)
    m = np.abs(x) < 1
    out[m] = np.exp(1 - 1 / (1 - x[m] ** 2))
    return out

rho = np.linspace(0.5, 1.5, 2001)
chi = bump((rho - 1) / 0.5)
tg = np.arange(-40, 40.0001, 0.01)
phi1 = np.array([np.sum(rho * chi * np.exp(2j * np.pi * rho * t)) for t in tg]) * (rho[1] - rho[0])
f1 = lambda t: np.interp(t, tg, phi1.real, 0, 0) + 1j * np.interp(t, tg, phi1.imag, 0, 0)

def cap_l1(r, m):
    d = m / np.sqrt(r)
    betas = (np.arange(40) + 0.5) * 8 * d / 40
    ts = np.linspace(-8, 8, 65)
    psi = (np.arange(96) + 0.5) * np.pi / 96
    tot = 0.0
    for b in betas:
        X = 1 - np.cos(min(b + 2 * d, np.pi))
        n = int(r * X / 0.05) + 50
        x = (np.arange(n) + 0.5) * X / n
        ca, sa = 1 - x, np.sqrt(np.maximum(0, x * (2 - x)))
        A = np.zeros(n)
        for q in psi:
            c = ca * np.cos(b) + sa * np.sin(b) * np.cos(q)
            A += bump(np.sqrt(np.maximum(0, 2 - 2 * c)) / (2 * d))
        A *= 2 * np.pi / 96
        vals = np.array([abs(np.sum(A * f1((r + t) * ca - r))) * X / n * (r + t) ** 2 for t in ts])
        tot += np.trapezoid(vals, ts) * 2 * np.pi * np.sin(b) * 8 * d / 40
    return tot / (r * d ** 2)

print("Lemma 5.4: L1 norm of a cap piece / (r delta^2)")
for r in (1e3, 1e4, 1e5):
    print("  r=%7.0f" % r, [(m, round(float(cap_l1(r, m)), 3)) for m in (1, 2, 4, 8) if m / np.sqrt(r) <= 0.13],
          " (delta sqrt r, ratio)", flush=True)

def step(z):
    """smooth, = 0 for z <= 1, = 1 for z >= 2"""
    f = lambda x: np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-12)), 0.0)
    return f(z - 1) / (f(z - 1) + f(2 - z))

print("Lemma 5.2: V|<G,G'>| for |Delta y| = V + h, h = 0, 0.5, 2; the amplitude vanishes for |omega-omega_0| <= K' V^{-1/2}; K'=0: no cut")
rh = np.linspace(0.5, 1.5, 101); dr = rh[1] - rh[0]; chi2 = bump((rh - 1) / 0.5) ** 2
for V in (1e3, 1e5):
    for Kp in (0, 1, 2, 3, 4, 6, 8):
        out = []
        for h in (0.0, 0.5, 2.0):
            R = V + h
            x = np.linspace(0, 1500 / V, 120001)      # x = 1 - <omega,omega_0> = |omega-omega_0|^2/2
            amp = np.ones_like(x) if Kp == 0 else step(np.sqrt(2 * x * V) / Kp)
            amp = amp * (1 - step(x * V / 700))
            tot = sum(c2 * np.trapezoid(amp * np.exp(2j * np.pi * q * (V - R * (1 - x))), dx=x[1] - x[0]) for q, c2 in zip(rh, chi2))
            out.append(float("%.2e" % (V * 2 * np.pi * abs(tot) * dr)))
        print("  V=%7.0f K'=%2d :" % (V, Kp), out, flush=True)
