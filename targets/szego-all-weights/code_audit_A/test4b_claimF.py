# Curated by Paata Ivanisvili
# Test 4b: Claim F, sharper adversarial search for small H_A/N_6: start from KdV solitons and multi-solitons
# (slow part), optimal component at frequency pi, preconditioned variables. A=(2-y)^4.
import numpy as np
from scipy.optimize import minimize
from test4_claimF import HA, Nfun
rng = np.random.default_rng(4)
def run(M, x0, kap, dl, maxiter=1500):
    H = HA([2] * 4, M)
    j = np.arange(M)
    th = 2 * np.pi * np.fft.rfftfreq(M)
    mult = 1 / np.sqrt((2 - 2 * np.cos(th)) ** 4 + kap ** 8)
    P = lambda y: np.fft.irfft(np.fft.rfft(y) * mult, M)
    win = np.minimum(1, np.minimum(j, M - 1 - j) / (0.12 * M)) ; win = win ** 2 * (3 - 2 * win)
    def obj(y):
        w = P(y)
        x = win * dl * np.tanh(w / dl)
        h, gh = H.val_grad(x); n, gn = Nfun(x, 4)
        return h / n, P(win / np.cosh(np.clip(w / dl, -300, 300)) ** 2 * (gh - h / n * gn) / n)
    y0 = np.fft.irfft(np.fft.rfft(dl * np.arctanh(np.clip(x0 / dl, -0.98, 0.98))) / mult, M)
    v0 = obj(y0)[0]
    r = minimize(obj, y0, jac=True, method='L-BFGS-B', options={'maxiter': maxiter, 'maxfun': 2 * maxiter, 'maxcor': 30})
    x = win * dl * np.tanh(P(r.x) / dl)
    return v0, r.fun, x
for amp in ((0.2, 0.1, 0.05) if __name__ == "__main__" else ()):
    kap = np.sqrt(amp) / 2
    M = 2 * int(14 / kap / 2) * 2
    j = np.arange(M) - M / 2
    out = []
    sol = amp / np.cosh(kap * j) ** 2
    dv = np.gradient(sol)
    for name, x0 in (('soliton', sol), ('soliton+pi part', sol + 0.125 * (-1.0) ** np.arange(M) * dv ** 2),
                     ('minus soliton', -sol), ('two solitons', amp / np.cosh(kap * (j - 2 / kap)) ** 2 + 0.6 * amp / np.cosh(0.75 * kap * (j + 2.5 / kap)) ** 2),
                     ('wave', amp * np.cos(2.0 * kap * j) * np.exp(-(j * kap / 5) ** 4))):
        v0, v, x = run(M, x0, kap, 1.3 * amp)
        slow = 0.5 * x + 0.25 * (np.roll(x, 1) + np.roll(x, -1)); fast = x - slow
        out.append(f"{name}: start {v0:.4f} -> {v:.4f} (sup {np.max(np.abs(x)):.3f}, fast part {np.max(np.abs(fast)):.1e})")
    print(f"amp={amp} M={M}\n   " + "\n   ".join(out), flush=True)
