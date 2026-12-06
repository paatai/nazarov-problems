"""(a) Fourier obstruction: hat Psi vanishes at xi_k = k pi/delta (|k|>=2) but hat Gamma does not.
(b) Sampled (compact A = diag(e^{-n h0})) version: sup of Lipschitz ratio over phase and time lag.
"""
import numpy as np
import mpmath as mp

# ---------- (a)
delta = 1 / 32
mu = delta ** 2

def psihat(z):  # Fourier transform of cos^2(pi w/2) 1_{[-1,1]}, convention int f e^{-i w z} dw
    z = mp.mpc(z)
    if abs(z) < 1e-30:
        return mp.mpf(1)
    return mp.pi ** 2 * mp.sin(z) / (z * (mp.pi ** 2 - z ** 2))

def Psihat(z):
    return delta * psihat(delta * z)

def Gammahat(xi):
    return Psihat(xi) - (1 + mu - 1j * mu * xi) * Psihat(xi + 1j)

# numeric check of psihat formula by quadrature at a couple of points
for z in [0.7, 3.0, 2 * mp.pi]:
    q = mp.quad(lambda w: mp.cos(mp.pi * w / 2) ** 2 * mp.e ** (-1j * w * z), [-1, 1])
    print("psihat check", z, q, psihat(z))
# numeric check of Gammahat by quadrature (Gamma(v) = (1-e^v)Psi + mu e^v Psi')
def Gamma(v):
    w = v / delta
    if abs(w) > 1:
        return 0
    P = mp.cos(mp.pi * w / 2) ** 2
    dP = -(mp.pi / 2) * mp.sin(mp.pi * w) / delta
    return (1 - mp.e ** v) * P + mu * mp.e ** v * dP
for xi in [5.0, 2 * mp.pi / delta]:
    q = mp.quad(lambda v: Gamma(v) * mp.e ** (-1j * v * xi), [-delta, 0, delta])
    print("Gammahat check", xi, q, Gammahat(xi))
for k in [2, 3, 5]:
    xk = k * mp.pi / delta
    print(f"k={k}: |Psihat(xi_k)|={float(abs(Psihat(xk))):.3e}, |Gammahat(xi_k)|={float(abs(Gammahat(xk))):.3e}")

# ---------- (b) sampled version
def psi(w):
    return np.where(np.abs(w) <= 1, np.cos(np.pi * w / 2) ** 4, 0.0)  # cos^4 profile (H^4)

def dpsi(w):
    return np.where(np.abs(w) <= 1, -2 * np.pi * np.cos(np.pi * w / 2) ** 3 * np.sin(np.pi * w / 2), 0.0)

def sampled_lip(d, h0, nphase=40, nh=400):
    m = d * d
    Psi = lambda v: psi(v / d)
    Gam = lambda v: (1 - np.exp(v)) * psi(v / d) + m * np.exp(v) * dpsi(v / d) / d
    worst = 0.0
    hs = np.concatenate([np.logspace(-5, np.log10(5 / d), nh), [np.inf]])
    for ph in np.linspace(0, h0, nphase, endpoint=False):
        for h in hs:
            shift = 0.0 if not np.isfinite(h) else m * h
            nmax = int((d + shift) / h0) + 3
            v = ph + h0 * np.arange(-nmax - 2, nmax + 3)  # sample points relative to centre l_1
            if np.isfinite(h):
                dX = Psi(v) - np.exp(-h) * Psi(v + m * h)
                dG = Gam(v) - np.exp(-h) * Gam(v + m * h)
            else:
                dX, dG = Psi(v), Gam(v)
            nX = np.sqrt(np.sum(dX ** 2))
            if nX == 0:
                continue
            worst = max(worst, np.sqrt(np.sum(dG ** 2)) / nX)
    return worst

for gamma in [0.5]:
    d = gamma / 16
    print(f"--- sampled version, delta={d}")
    for ratio in [0.05, 0.1, 0.25, 0.5, 1.0, 2.0]:
        h0 = ratio * d
        print(f"h0/delta={ratio}: sup Lipschitz ratio = {sampled_lip(d, h0):.5f} (gamma={gamma})")
