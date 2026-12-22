"""Curated by Paata Ivanisvili
Why the L^2 estimate used for d >= 4 fails for d = 3 without structure.
P_n = (n e_1 + W_n, r_0 + n), n = 1..N, W_n a Gaussian random walk in e_1^perp (steps N(0,I_2)), r_0 >> N, coefficients 1.
Normalized scalar product for lag l and D = |y_n - y_m| = sqrt(l^2 + 2 l E), E ~ Exp(1):
  2 Re <F_n,F_m>/(r_n r_m) = (2/D) int chi^2(rho)/rho [ sin 2 pi rho (D-l) + sin 2 pi rho (D+l) ] d rho.
We compute the expectation of ||sum F_{P_n}||_2^2/(r_0^2 N) by quadrature in E (no sampling), and the same for the light ray (E=0)."""
import numpy as np
rho = np.linspace(0.5, 1.5, 801)[1:-1]; dr = rho[1] - rho[0]
chi2 = np.exp(-2.0 / (1 - (2 * (rho - 1)) ** 2) + 2.0)
XMAX = 60.0
xs = np.linspace(0, XMAX, 30001)
tab = np.array([np.sum(np.sin(2 * np.pi * rho * x) * chi2 / rho) * dr for x in xs])
S = lambda x: np.where(np.abs(x) < XMAX, np.sign(x) * np.interp(np.abs(x), xs, tab), 0.0)
E = (np.arange(6000) + 0.5) * (30 / 6000); wE = np.exp(-E) * (30 / 6000)
slope = 4 * np.pi * np.sum(chi2 / (1 + 4 * np.pi ** 2 * rho ** 2)) * dr
diag = 4 * np.pi * np.sum(chi2) * dr
NMAX = 2 ** 17
lags = np.arange(1, NMAX)
lagw = np.empty(NMAX - 1)
for i, l in enumerate(lags):
    if l <= 4096:
        D = np.sqrt(l * l + 2.0 * l * E); lagw[i] = np.sum(wE * 2 * (S(D - l) + S(D + l)) / D)
    else:
        lagw[i] = slope / l
ray = 2 * (S(0.0 * lags) + S(2.0 * lags)) / lags
print("predicted coefficient of log N:", round(slope, 5))
print("check of the lag weights: l*E[..] at l = 16, 256, 4096:", [round(float(l * lagw[l - 1]), 5) for l in (16, 256, 4096)])
print("      N   light ray   random walk (exact expectation)   slope")
old = None
for e in range(4, 18):
    N = 2 ** e
    a = diag + np.sum((1 - lags[: N - 1] / N) * ray[: N - 1]); b = diag + np.sum((1 - lags[: N - 1] / N) * lagw[: N - 1])
    print(f"{N:7d} {a:10.4f} {b:14.4f}", "" if old is None else f"      {(b-old)/np.log(2):.4f}"); old = b
