"""N3: tau-profiles of the min-weight frame constant c(tau) (evidence only).
 (i)  p=q=2, a=0.95 (near-critical), k0=1/2, m=2: full profile.
 (ii) p=q=2, adversarial pair: Lambda=M dense (gap product 0.2) except a window |x| in [3,5] where the gap product is
      0.49 (locally near-critical), so that the crossover radius R(tau) sweeps through the bad window.
 (iii) p=3, q=3/2 (dilated Hermite basis), KNS example with a=0.9, k0=2/3, m=2.
"""
import numpy as np
from common import hermite_matrix, weight_gram, gen_eig_extremes, phase, kns_example


def build(N, s, lam, mu, dx=0.004):
    Lx = s * (np.sqrt((2 * N + 1) / (2 * np.pi)) + 4)
    Lxi = (np.sqrt((2 * N + 1) / (2 * np.pi)) + 4) / s
    x = np.arange(-Lx, Lx + dx * s / 2, dx * s)
    xi = np.arange(-Lxi, Lxi + dx / s / 2, dx / s)
    Hx = hermite_matrix(N, x / s) / np.sqrt(s)
    Hxi = hermite_matrix(N, s * xi) * np.sqrt(s)
    d = phase(N)
    lam = lam[np.abs(lam) <= Lx]
    mu = mu[np.abs(mu) <= Lxi]
    Hl = hermite_matrix(N, lam / s) / np.sqrt(s)
    Hm = d[:, None] * hermite_matrix(N, s * mu) * np.sqrt(s)
    return x, xi, Hx, Hxi, d, lam, mu, Hl, Hm, dx


def profile(N, s, lam, mu, p, q, k0, m, taus):
    x, xi, Hx, Hxi, d, lam, mu, Hl, Hm, dx = build(N, s, lam, mu)
    ax, axi = 1 + x * x, 1 + xi * xi
    W0, W1, V0, V1 = ax ** (p * k0), ax ** (p * m), axi ** (q * k0), axi ** (q * m)
    wl = lambda k: (1 + np.abs(lam)) ** ((2 * k - 1) * p + 1)
    wm = lambda k: (1 + np.abs(mu)) ** ((2 * k - 1) * q + 1)

    def G(wx, wxi):
        B = weight_gram(Hxi, wxi, dx / s)
        B = ((np.conj(d)[:, None] * B) * d[None, :]).real
        return weight_gram(Hx, wx, dx * s) + B

    def S(a1, a2):
        M = (Hl * a1) @ Hl.T + (np.conj(Hm) * a2) @ Hm.T
        return M.real

    par = np.arange(N) % 2
    sub = lambda A, e: A[np.ix_(par == e, par == e)]
    out = []
    for t in taus:
        Gn = G(np.minimum(W0, t * t * W1), np.minimum(V0, t * t * V1))
        Sn = S(np.minimum(wl(k0), t * t * wl(m)), np.minimum(wm(k0), t * t * wm(m)))
        out.append([gen_eig_extremes(sub(Sn, e), sub(Gn, e))[0] for e in (0, 1)])
    G1 = G(W1, V1)
    S1 = S(wl(m), wm(m))
    cm = [gen_eig_extremes(sub(S1, e), sub(G1, e))[0] for e in (0, 1)]
    return np.array(out), cm


def adversarial_seq(R, base=0.2, bad=0.49, window=(3.0, 5.0)):
    """p=2: points 0 < x_1 < ... with x_{j+1} - x_j = c(x_j)/max(x_j,1), c = bad inside window, base outside."""
    pts = [0.0]
    x = 0.0
    while x < R:
        c = bad if window[0] <= x <= window[1] else base
        x = x + c / max(x, 1.0)
        pts.append(x)
    pts = np.array(pts)
    return np.concatenate([-pts[:0:-1], pts])


if __name__ == "__main__":
    taus = np.logspace(-8, 0.5, 18)
    lam = kns_example(2, 0.95, 20)
    for N in [160, 260]:
        ct, cm = profile(N, 1.0, lam, lam, 2, 2, 0.5, 2.0, taus)
        print(f"(i) a=0.95 N={N} c_m={cm[0]:.3e},{cm[1]:.3e}")
        print("   even:", " ".join(f"{v:.3f}" for v in ct[:, 0]))
        print("   odd :", " ".join(f"{v:.2e}" for v in ct[:, 1]), flush=True)
    adv = adversarial_seq(20)
    for N in [160, 260]:
        ct, cm = profile(N, 1.0, adv, adv, 2, 2, 0.5, 2.0, taus)
        print(f"(ii) adversarial N={N} c_m={cm[0]:.3e},{cm[1]:.3e}")
        print("   even:", " ".join(f"{v:.3f}" for v in ct[:, 0]))
        print("   odd :", " ".join(f"{v:.3f}" for v in ct[:, 1]), flush=True)
    lam3 = kns_example(3, 0.9, 60)
    mu3 = kns_example(1.5, 0.9, 60)
    for N, s in [(160, 0.5), (260, 0.5)]:
        ct, cm = profile(N, s, lam3, mu3, 3, 1.5, 1 / 1.5, 2.0, taus)
        print(f"(iii) p=3 a=0.9 N={N} s={s} c_m={cm[0]:.3e},{cm[1]:.3e}")
        print("   even:", " ".join(f"{v:.3f}" for v in ct[:, 0]))
        print("   odd :", " ".join(f"{v:.3f}" for v in ct[:, 1]), flush=True)
