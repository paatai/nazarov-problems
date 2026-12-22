# Curated by Paata Ivanisvili
"""Independent check of every inequality of Section 2 of constructor_A3.md (floating point, evidence only).

Differences from the constructor's program: general T; sets with clusters and irregular gaps; A is computed as the smallest eigenvalue of the
Gram matrix on I'; psi_j is computed in closed form on the frequency side (psi_j^#(y) = q_j^#(y) ghat(y-lambda_j), q_j^# from sinc functions)
and P_k by the series (2.7) as well as by quadrature.  For every inequality the ratio (left side)/(right side) is printed; it must be <= 1.
"""
import numpy as np


def bump(M=20001):
    s = np.linspace(-1, 1, M)[1:-1]; g = np.exp(-1 / (1 - s * s)); ds = s[1] - s[0]; g /= g.sum() * ds
    return s, g, ds


S, G0, DS = bump()
B0 = np.sqrt((G0 ** 2).sum() * DS)
XI = np.linspace(0, 40, 4001)
BB = max((1 + x * x) * abs((G0 * np.cos(2 * np.pi * x * S)).sum() * DS) for x in XI)
XG = np.linspace(0, 400, 400001)
GH = np.concatenate([(np.cos(2 * np.pi * np.outer(c, S)) @ G0) * DS for c in np.array_split(XG[:20001], 40)] + [np.zeros(len(XG) - 20001)])


def ghat(x):
    return np.interp(np.abs(x), XG, GH)


def run(lam, T, rho, name, seed=0, eps=None, M=2 ** 14, sub=None, weights=None, gamma=None):
    """sub: indices of the set S used for the dual function (default: all); weights: ranks r(lambda) of all points"""
    lam = np.sort(np.asarray(lam, float)); lam = lam - lam[len(lam) // 2]; n_all = len(lam)
    r = np.arange(1, n_all + 1) if weights is None else np.asarray(weights)
    sub = np.arange(n_all) if sub is None else np.asarray(sub)
    ls, rs = lam[sub], r[sub]; N = len(ls); Lp = T - 2 * rho
    d = ls[:, None] - ls[None, :]; Gram = Lp * np.sinc(Lp * d); A = np.linalg.eigvalsh(Gram)[0]
    C = np.linalg.inv(Gram)                                       # q_j = sum_i C_ij e(-l_i t) on I'
    kap = 2 + np.sqrt(2); A0 = B0 / np.sqrt(rho * A)
    gam = np.sqrt(6 * A) / (np.pi * T ** 1.5) if gamma is None else gamma
    W, W1 = 2 + np.pi / (rho * gam), 2 + np.pi * T / rho
    C1 = kap / np.sqrt(T * A) / A0 + 8 * kap * BB * np.sqrt(W * W1) / (A0 * A) + 8 / np.sqrt(3) * kap ** 2 * np.sqrt(T) * BB / rho ** 2 / gam ** 1.5 / (A0 * A)
    e_th = min(1.0, 1 / (2 * C1)); eps_used = e_th if eps is None else eps
    # psi_j on the grid of the circle R/TZ via its Fourier series: psi_j(t) = (1/T) sum_n psi_j^#(n/T) e(-n t/T)
    nn = np.arange(-M // 2, M // 2); y = nn / T
    qs = lambda yy: Lp * np.sinc(Lp * (yy[:, None] - ls[None, :])) @ C            # q_j^#(y), columns j
    psh = qs(y) * ghat(rho * (y[:, None] - ls[None, :]))
    t = np.arange(M) * T / M; t = np.where(t >= T / 2, t - T, t)                  # grid points m T/M mod T
    psi = np.fft.fft(np.fft.ifftshift(psh, axes=0), axis=0) / T                   # sum_n psh(n) e(-n m/M)
    dt = T / M; rng = np.random.default_rng(seed); out = {}
    out['(2.1)  1/min gap*gamma'] = (np.sqrt(6 * A) / (np.pi * T ** 1.5)) / np.min(np.diff(ls)) if N > 1 else 0
    ex = psi.T @ np.exp(2j * np.pi * np.outer(t, ls)) * dt; out['exactness'] = np.abs(ex - np.eye(N)).max()
    out['support'] = np.abs(psi[np.abs(t) > T / 2 - 1e-3 * rho]).max() / A0
    yy = rng.uniform(ls[0] - 5, ls[-1] + 5, 400); lhs = np.abs(qs(yy) * ghat(rho * (yy[:, None] - ls[None, :])))
    out['(2.3)'] = (lhs * (1 + rho ** 2 * (yy[:, None] - ls[None, :]) ** 2)).max() / (np.sqrt(T / A) * BB)
    out['sup psi/A0'] = np.abs(psi).max() / A0
    G2 = (psi.conj().T @ psi) * dt; out['(2.4)'] = np.sqrt(np.linalg.eigvalsh(G2)[-1] * A)
    mm = int(np.log2(rs.max())); blocks = [np.where((rs >= 2 ** m) & (rs < 2 ** (m + 1)))[0] for m in range(mm + 1)]
    worst = {}
    for kind in ('random', 'constant', 'alternating', 'adapted'):
        u = {'random': np.exp(2j * np.pi * rng.random(N)), 'constant': np.ones(N, complex), 'alternating': (-1.0) ** np.arange(N) + 0j,
             'adapted': np.conj(np.exp(1j * np.angle(psi[np.argmax(np.abs(psi).sum(1))]))) }[kind]
        p = [psi[:, b] @ (u[b] / rs[b]) for b in blocks]; F = np.zeros(M, complex); tail = np.zeros(M, complex); Gs = [None] * len(p)
        for m in range(len(p) - 1, -1, -1):
            Gs[m] = np.exp(-eps_used * tail); F += p[m] * Gs[m]
            x = np.abs(p[m]) / A0; c = np.fft.fft(x) / M; c[1:M // 2] *= 2; c[M // 2:] = 0; h = np.fft.ifft(c) * M          # spectrum in {0,1,2,...}
            worst['Re h=x'] = max(worst.get('Re h=x', 0), np.abs(h.real - x).max()); tail = tail + h
        for m in range(len(p)):
            worst['(2.5)'] = max(worst.get('(2.5)', 0), np.sqrt((np.abs(Gs[m] - 1) ** 2).sum() * dt) / (kap * eps_used / A0 / np.sqrt(A) * 2 ** (-m / 2)))
            c = np.fft.fft(Gs[m]) / M; worst['neg. spectrum of G'] = max(worst.get('neg. spectrum of G', 0), np.sqrt((np.abs(c[M // 2:]) ** 2).sum()))
            worst['norm p_m'] = max(worst.get('norm p_m', 0), np.sqrt((np.abs(p[m]) ** 2).sum() * dt) * np.sqrt(A) * 2 ** (m / 2))
        worst['(2.6)'] = max(worst.get('(2.6)', 0), np.abs(F).max() * eps_used / (np.e * A0))
        P = np.exp(2j * np.pi * np.outer(lam, t)) @ F * dt; Ps = P[sub]
        err = np.abs(rs * Ps - u); worst['(2.8)'] = max(worst.get('(2.8)', 0), err.max() / (C1 * eps_used)); worst['max error / eps'] = max(worst.get('max error / eps', 0), err.max() / eps_used)
        rest = np.setdiff1d(np.arange(n_all), sub)
        if len(rest):
            C2 = BB / np.sqrt(A) * (2 * W + 4 / rho ** 2) + .5; worst['r|P| on R'] = max(worst.get('r|P| on R', 0), (r[rest] * np.abs(P[rest])).max()); worst['r|P| on R / C2'] = worst['r|P| on R'] / C2
    out.update(worst)
    print("%s: N=%d (S: %d) T=%g rho=%g A=%.3g A0=%.3g C1=%.3g eps=%.2g" % (name, n_all, N, T, rho, A, A0, C1, eps_used))
    print("    " + "; ".join("%s %.2g" % kv for kv in out.items()), flush=True)
    return out


if __name__ == '__main__':
    print("b0=%.4f B=%.4f" % (B0, BB)); rng = np.random.default_rng(1)
    gaps = lambda pat, N: np.cumsum(np.concatenate([[0.], np.resize(pat, N - 1)]))
    for eps in (None, .1):
        run(gaps([1, 1, 1, 1.5], 200), 1, .04, "gaps 1,1,1,3/2", eps=eps)
        run(gaps([.3, .3, 2.6, 1.7], 160), 1, .05, "clusters of 3, gaps .3", eps=eps)
        run(gaps([.15, 3.0], 120), 1, .1, "pairs at distance .15", eps=eps)
        run(np.cumsum(.7 + rng.exponential(.8, 150)), 1, .05, "random gaps .7+Exp(.8)", eps=eps)
        run(gaps([.5, .5, 1.5], 200), 2.3, .2, "T=2.3, gaps .5,.5,1.5", eps=eps)
        run(np.arange(1, 60) ** 1.7, .4, .08, "T=.4, k^1.7", eps=eps)
        run(gaps([1.0], 64), 1.2, .05, "integers, T=1.2", eps=eps, gamma=1.0)
