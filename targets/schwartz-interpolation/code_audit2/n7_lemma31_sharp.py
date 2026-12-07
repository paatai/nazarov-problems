"""N7: sharp test of Lemma 3.1. Over V = span{sin(k pi (x+1)/2) (1-x^2)^8 1_{[-1,1]} : k=1..K} (supported in [-1,1],
in C^7, so int xi^{2 theta}|ghat|^2 < infinity for theta <= 4; a first version with the kinked sine basis produced
quadrature garbage for theta > 3/2, where that integral is infinite),
minimize  [int Phi(xi^2)|ghat|^2 + C_eps t Phi'(t^2) sum_gamma |g(gamma)|^2] / [Phi(t^2) int |g|^2]
(generalized eigenproblem). Lemma 3.1 predicts min >= 1. Gamma: gaps exactly (1-eps)/(2t) (worst admissible), random offset.
Phi: power t^theta, KNS truncated power, and Phi_tau of Lemma 5.1 with the crossover placed near t^2.
"""
import numpy as np
import scipy.linalg as sla

rng = np.random.default_rng(7)
Kb = 70
dx = 1e-4
x = np.arange(-1.0, 1.0, dx) + dx / 2
bump = (1 - x ** 2) ** 8
B = np.array([np.sin(k * np.pi * (x + 1) / 2) * bump for k in range(1, Kb + 1)])
n = 2 ** 18
Bp = np.zeros((Kb, n))
Bp[:, : x.size] = B
F = np.fft.rfft(Bp, axis=1) * dx
xi = np.fft.rfftfreq(n, d=dx)
dxi = xi[1] - xi[0]
w_half = np.full(xi.size, 2.0)
w_half[0] = 1.0  # real g: |ghat(-xi)| = |ghat(xi)|
G2 = (B * dx) @ B.T


def fourier_gram(phivals):
    W = phivals * w_half * dxi
    M = (F * W) @ np.conj(F).T
    return M.real


res = []
for trial in range(60):
    t = rng.uniform(3, 14)
    eps = rng.choice([0.02, 0.1, 0.3])
    L = (1 - eps) / (2 * t)
    off = rng.random() * L
    pts = np.arange(-1 - L + off, 1 + L, L)
    S = np.array([np.sin(k * np.pi * (pts + 1) / 2) * np.clip(1 - pts ** 2, 0, None) ** 8 for k in range(1, Kb + 1)])
    Sg = S @ S.T
    kind = trial % 3
    if kind == 0:
        th = rng.uniform(1, 4)
        Phi = lambda s: s ** th
        dPhi = lambda s: th * s ** (th - 1)
    elif kind == 1:
        th = rng.uniform(1, 4)
        T = t * t * rng.uniform(0.5, 2)
        Phi = lambda s: np.where(s <= T, s ** th, T ** th + th * T ** (th - 1) * (s - T))
        dPhi = lambda s: np.where(s <= T, th * s ** (th - 1), th * T ** (th - 1))
    else:
        th0 = rng.uniform(1, 2)
        th1 = th0 + rng.uniform(0.5, 2)
        ts = t * t * rng.uniform(0.5, 2)
        Phi = lambda s: np.where(s <= ts, (s / ts) ** th1, th1 / th0 * (s / ts) ** th0 - th1 / th0 + 1) * ts ** th0
        dPhi = lambda s: np.where(s <= ts, th1 * (s / ts) ** (th1 - 1), th1 * (s / ts) ** (th0 - 1)) * ts ** (th0 - 1)
    Ceps = (1 + 1 / eps) * (1 - eps)
    num = fourier_gram(Phi(xi ** 2)) + Ceps * t * dPhi(t * t) * Sg
    den = Phi(t * t) * G2
    ev = sla.eigh((num + num.T) / 2, (den + den.T) / 2, eigvals_only=True)
    res.append((kind, t, eps, ev.min()))
res = np.array(res)
for kind in range(3):
    r = res[res[:, 0] == kind]
    print(["power", "KNS truncated", "Phi_tau"][kind], ": min ratio", f"{r[:,3].min():.4f}",
          "| by eps:", {e: f"{r[r[:,2]==e,3].min():.4f}" for e in (0.02, 0.1, 0.3) if (r[:, 2] == e).any()})
