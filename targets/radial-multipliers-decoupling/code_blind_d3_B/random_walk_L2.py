"""Curated by Paata Ivanisvili
L^2 norm of sums of half-wave packets, d = 3, constant coefficients.
<F_P,F_P'> = r r' int chi^2(rho) e(-rho (r-r')) 2 sin(2 pi rho D)/(rho D) d rho,  D = |y-y'|.
Printed: ||sum F_P||_2^2 / (r0^2 N) for (1) a light ray, (2) a random walk along a light ray.
(1) stays bounded, (2) grows like c log N with the predicted c."""
import numpy as np
rng = np.random.default_rng(1)
rho = np.linspace(0.5, 1.5, 801)[1:-1]; dr = rho[1] - rho[0]
chi2 = np.exp(-2.0 / (1 - (2 * (rho - 1)) ** 2) + 2.0)
XMAX = 60.0
xs = np.linspace(0, XMAX, 60001)
tab = np.array([np.sum(np.sin(2 * np.pi * rho * x) * chi2 / rho) * dr for x in xs])
S = lambda x: np.where(np.abs(x) < XMAX, np.sign(x) * np.interp(np.abs(x), xs, tab), 0.0)

def form(Y, R):
    N = len(R); tot = N * 4 * np.pi * np.sum(chi2) * dr
    for n in range(1, N):
        D = np.linalg.norm(Y[:n] - Y[n], axis=1); t = R[n] - R[:n]
        tot += np.sum(2 * (S(D - t) + S(D + t)) / D)      # = 2 Re <.,.>/(r r')
    return tot

pred = 4 * np.pi * np.sum(chi2 / (1 + 4 * np.pi ** 2 * rho ** 2)) * dr   # coefficient of log N
print("predicted slope in log N:", round(pred, 4))
print("     N    light ray   random walk (mean)")
old = None
for e in range(6, 15):
    N = 2 ** e; n = np.arange(N)
    ray = form(np.c_[n, 0 * n, 0 * n].astype(float), n.astype(float)) / N
    val = []
    for _ in range(max(2, min(40, 2 ** (15 - e)))):
        W = np.cumsum(rng.normal(size=(N, 2)), axis=0)
        val.append(form(np.c_[n, W], n.astype(float)) / N)
    v = np.mean(val)
    print(f"{N:6d} {ray:10.4f} {v:12.4f}", "" if old is None else f"  slope = {(v-old)/np.log(2):.4f}", flush=True)
    old = v
