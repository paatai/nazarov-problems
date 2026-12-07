"""N2: core inequality of Theorem 5.2 (evidence only):
   N_tau(u)^2 <= C sum_gamma min(w_{k0}(gamma), tau^2 w_m(gamma)) |(Tu)_gamma|^2, uniformly in tau.
p = q = 2, Lambda = M = KNS example sign(j) sqrt(a|j|) (limsup gap product = a/2; supercritical iff a < 1;
a = 1 is the Radchenko-Viazovska node set +-sqrt(n), where uniqueness fails for odd functions).
On V_N we report c(tau) = inf_u S_tau(u)/N_tau(u)^2, and the single-level constants c_{k0}, c_m. Separately even/odd.
"""
import sys
import numpy as np
from common import hermite_matrix, grid_for, weight_gram, fourier_side, gen_eig_extremes, kns_example, phase


def setup(N, a, p=2, q=2):
    x, dx = grid_for(N)
    H = hermite_matrix(N, x)
    R = x.max()
    lam = kns_example(p, a, R)
    mu = kns_example(q, a, R)
    Hl = hermite_matrix(N, lam)
    Hm = hermite_matrix(N, mu)
    return x, dx, H, lam, mu, Hl, Hm


def sampling_gram(Hl, Hm, wl, wm, N):
    d = phase(N)
    S1 = (Hl * wl) @ Hl.T
    Hmh = d[:, None] * Hm  # hat h_n(mu) = (-i)^n h_n(mu)
    S2 = (np.conj(Hmh) * wm) @ Hmh.T
    S = S1 + S2
    return S.real if np.abs(S.imag).max() < 1e-9 * np.abs(S.real).max() else S


def run(a, k0, m, N, taus, p=2, q=2):
    x, dx, H, lam, mu, Hl, Hm = setup(N, a, p, q)
    ax = 1 + x * x
    W0, W1, V0, V1 = ax ** (p * k0), ax ** (p * m), ax ** (q * k0), ax ** (q * m)
    wl = lambda s: (1 + np.abs(lam)) ** ((2 * s - 1) * p + 1)
    wm = lambda s: (1 + np.abs(mu)) ** ((2 * s - 1) * q + 1)
    par = np.arange(N) % 2
    res = {}
    for name, (Wx, Vx, sl, sm) in {
        "k0": (W0, V0, wl(k0), wm(k0)),
        "m": (W1, V1, wl(m), wm(m)),
    }.items():
        G = weight_gram(H, Wx, dx) + fourier_side(weight_gram(H, Vx, dx), N)
        S = sampling_gram(Hl, Hm, sl, sm, N)
        res[name] = [gen_eig_extremes(S[np.ix_(par == e, par == e)], G[np.ix_(par == e, par == e)])[0] for e in (0, 1)]
    ct = []
    for t in taus:
        Gn = weight_gram(H, np.minimum(W0, t * t * W1), dx) + fourier_side(weight_gram(H, np.minimum(V0, t * t * V1), dx), N)
        S = sampling_gram(Hl, Hm, np.minimum(wl(k0), t * t * wl(m)), np.minimum(wm(k0), t * t * wm(m)), N)
        ct.append([gen_eig_extremes(S[np.ix_(par == e, par == e)], Gn[np.ix_(par == e, par == e)])[0] for e in (0, 1)])
    return res, np.array(ct)


if __name__ == "__main__":
    k0 = 0.5
    for m in [1.0, 2.0]:
        taus = np.logspace(-8, 0.5, 18) if m == 2.0 else np.logspace(-3, 0.5, 15)
        for a in [0.5, 0.8, 0.95, 1.0]:
            for N in [80, 160, 260]:
                res, ct = run(a, k0, m, N, taus)
                print(f"m={m} a={a} N={N}: c_k0(even,odd)=({res['k0'][0]:.3e},{res['k0'][1]:.3e}) "
                      f"c_m=({res['m'][0]:.3e},{res['m'][1]:.3e}) inf_tau c(tau)=({ct[:,0].min():.3e},{ct[:,1].min():.3e}) "
                      f"argmin tau=({taus[ct[:,0].argmin()]:.1e},{taus[ct[:,1].argmin()]:.1e})", flush=True)
