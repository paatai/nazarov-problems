"""Hostile audit B: independent numerical tests of Lemmas B3, B4 and of the Step B bookkeeping (evidence only).

T1  E_lambda from its definition (Xi-integral) == (Phi_lambda[cap areas] - Phi_0)/lambda^2      (B3(a), independent route)
T2  E_lambda -> Psi_2 (paper eq:Psi2) as lambda -> 0
T3  Lemma lem:FFpsi: F - F o psi >= 0 for random bodies (also far from the disc)
T4  bounds of B3(b)-(e) at the extreme of (SA) (||f||_{C^4} = 1/10), for lambda in {0.2, 0.05, 0.01, 0.003}:
      ||N_Phi|| <= (cPhi/2) a1^2,  ||N_E|| <= (cE/2) a3^2,  ||E'|| <= cE' a3,  ||psi-psi0|| <= cpsi0 a1,
      ||1-psi'|| <= cpsi1 a2,  min psi' >= 9/11
T5  Step B bookkeeping: for k = 2 mod 4, Ghat_k = -(2 m_k/lam^2) fhat_k - 2 Nhat^E_k + (E o psi - T E)hat_k  (exact)
    and for k = 0 mod 4, (T E - E)hat_k = 0;  identity B4(a)
"""
import numpy as np
from hb import TrigBody, m_k, random_body, spectral_deriv

rng = np.random.default_rng(20261208)
cPhi, cE, cEp, cpsi0, cpsi1 = 9.25843621399, 4043.53203838, 82.8999571187, 110 / 81, 220 / 81
disc = TrigBody({})

print("T1: E_def vs E_cap (independent cap-area route)")
th = np.linspace(0, np.pi, 24, endpoint=False) + 0.0123
for trial in range(3):
    B = random_body(rng, rng.choice([4, 6, 8, 10, 12, 14, 16], size=4, replace=False), c4=0.1)
    for lam in [0.2, 0.05, 0.01]:
        Ed, Ec = B.E_def(lam, th), B.E_cap(lam, th)
        print(f"  body {trial} lam={lam:5.3f}: max|E_def - E_cap| = {np.max(np.abs(Ed - Ec)):.2e}   (|E| ~ {np.max(np.abs(Ed)):.3f})")

print("\nT2: E_lam -> Psi_2 as lam -> 0 (paper eq:Psi2)")
B = random_body(rng, [4, 6, 10], c4=0.1)
for lam in [0.1, 0.01, 0.001]:
    print(f"  lam={lam:6.3f}: max|E_def - Psi2| = {np.max(np.abs(B.E_def(lam, th) - B.Psi2(th))):.3e}")

print("\nT3: Lemma lem:FFpsi, min over a grid of F - F o psi (must be >= 0 up to rounding)")
tg = np.linspace(0, np.pi, 2000, endpoint=False)
worst = np.inf
for trial in range(12):
    ks = rng.choice([2, 4, 6, 8, 10, 12, 14, 18, 22, 30], size=4, replace=False)
    scale = [0.1, 0.3, 0.6][trial % 3]  # ||f||_{C^2}-scale; checked to stay in the class r > 0
    B0 = random_body(rng, ks, c4=1.0)
    B = B0.scaled(scale / B0.cnorm(2))
    tt = np.linspace(0, np.pi, 4000)
    if np.min(B.r(tt)) <= 0.05 or np.min(B.h(tt)) <= 0.05:
        continue
    F = B.Phi0(tg)
    Fpsi = B.Phi0(B.psi(tg))
    d = F - Fpsi
    worst = min(worst, np.min(d))
    print(f"  trial {trial:2d} ||f||_C2={scale:.1f} min r={np.min(B.r(tt)):.3f}: min(F - F o psi) = {np.min(d): .3e},"
          f" max = {np.max(d):.3e}")
print(f"  overall min = {worst:.3e}")

print("\nT4: bounds of B3 at ||f||_{C^4} = 1/10 (ratios must be <= 1)")
n = 512
tg = np.linspace(0, np.pi, n, endpoint=False)
ratios = {}
for trial in range(6):
    pool = [4, 6, 8, 10, 12, 14] if trial < 3 else [6, 10, 14, 18, 22, 26, 30]
    B = random_body(rng, rng.choice(pool, size=3, replace=False), c4=0.1)
    a = {j: B.cnorm(j) for j in range(5)}
    f = B.f(tg)
    psi = B.psi(tg)
    dpsi = 1 + spectral_deriv(psi - tg)
    rat = {"min psi' / (9/11)": np.min(dpsi) / (9 / 11),
           "||psi-psi0||/(cpsi0 a1)": np.max(np.abs(psi - tg - np.pi / 2)) / (cpsi0 * a[1]),
           "||1-psi'||/(cpsi1 a2)": np.max(np.abs(1 - dpsi)) / (cpsi1 * a[2])}
    for lam in [0.2, 0.05, 0.01, 0.003]:
        Lf = sum(m_k(lam, k) * (aa * np.cos(k * tg) + bb * np.sin(k * tg)) for k, (aa, bb) in B.modes.items())
        IT = sum((1 + np.cos(k * np.pi / 2)) * (aa * np.cos(k * tg) + bb * np.sin(k * tg)) for k, (aa, bb) in B.modes.items())
        Phi1, Phi00 = B.Phi_cap(lam, tg), disc.Phi_cap(lam, tg)
        NPhi = Phi1 - Phi00 - Lf
        E1, E00 = B.E_def(lam, tg), disc.E_def(lam, tg)
        NE = E1 - E00 - (Lf - IT) / lam ** 2
        dE = spectral_deriv(E1)
        rat[f"lam={lam}: ||N_Phi||/(cPhi a1^2/2)"] = np.max(np.abs(NPhi)) / (cPhi / 2 * a[1] ** 2)
        rat[f"lam={lam}: ||N_E||/(cE a3^2/2)"] = np.max(np.abs(NE)) / (cE / 2 * a[3] ** 2)
        rat[f"lam={lam}: ||E'||/(cE' a3)"] = np.max(np.abs(dE)) / (cEp * a[3])
        rat[f"lam={lam}: ||N_E||/a3^2 (raw)"] = np.max(np.abs(NE)) / a[3] ** 2
    for k_, v in rat.items():
        ratios[k_] = max(ratios.get(k_, -np.inf), v) if not k_.startswith("min psi'") else min(ratios.get(k_, np.inf), v)
for k_, v in ratios.items():
    print(f"  {k_:40s} {v:.4e}")

print("\nT5: Step B bookkeeping (exact identities; errors should be at rounding level)")
B = random_body(rng, [4, 6, 8, 10, 14], c4=0.02)
n = 256
tg = np.linspace(0, np.pi, n, endpoint=False)
for lam in [0.2, 0.02]:
    E = B.E_def(lam, tg)
    psi = B.psi(tg)
    Epsi = B.E_def(lam, psi)
    ET = B.E_def(lam, tg + np.pi / 2)
    G = Epsi - E
    Lf = sum(m_k(lam, k) * (aa * np.cos(k * tg) + bb * np.sin(k * tg)) for k, (aa, bb) in B.modes.items())
    IT = sum((1 + np.cos(k * np.pi / 2)) * (aa * np.cos(k * tg) + bb * np.sin(k * tg)) for k, (aa, bb) in B.modes.items())
    NE = E - disc.E_def(lam, tg) - (Lf - IT) / lam ** 2
    c = lambda g: np.fft.fft(g) / n   # c[j] = coefficient of e^{2ijt}
    fh, Gh, NEh, Mh, TEh, Eh = c(B.f(tg)), c(G), c(NE), c(Epsi - ET), c(ET - E), c(E)
    err2, err0, sz = 0.0, 0.0, 0.0
    for j in range(1, 16):
        k = 2 * j
        if k % 4 == 2 and k >= 6:
            resid = Gh[j] + 2 * m_k(lam, k) / lam ** 2 * fh[j] + 2 * NEh[j] - Mh[j]
            err2 = max(err2, abs(resid))
            sz = max(sz, abs(2 * m_k(lam, k) / lam ** 2 * fh[j]))
        if k % 4 == 0:
            err0 = max(err0, abs(TEh[j]))
    dpsi = 1 + spectral_deriv(psi - tg)
    lhs, rhs = np.mean(G * dpsi) * np.pi, np.mean(E * (1 - dpsi)) * np.pi
    print(f"  lam={lam}: k=2 mod 4 residual {err2:.2e} (size of linear term {sz:.2e}); k=0 mod 4 |(TE-E)hat_k| <= {err0:.2e};"
          f" B4(a): {lhs:.6e} vs {rhs:.6e}")
