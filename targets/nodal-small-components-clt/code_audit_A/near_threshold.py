# Curated by Paata Ivanisvili
# (1) check of the second-order expansion of the width of the component of J_0 + sum u_k-modes;
# (2) Metropolis/Gibbs simulation of the law of the modes at the maximum of a component with diam <= 2j + D0, D0 -> 0,
#     in the homogeneous model D(u) = max_phi [2 h_e(phi) + 2 Q_phi(v_o)] <= D0; output <X> = 24 b_rho/nu_rho(0), M_k = <|a_k|^2>.
import numpy as np, sys
from scipy.special import jv, jvp, jn_zeros
from scipy.optimize import brentq

j = jn_zeros(0, 1)[0]; J1 = jv(1, j)


def exact_width_minus_2j(u, phis):
    """u = {k: complex}; exact support function of the nodal curve around 0 (fine polar grid + parabola)"""
    t = np.linspace(0, 2 * np.pi, 20001)[:-1]; rr = np.full(t.shape, j)
    for _ in range(60):
        F = jv(0, rr); dF = -jv(1, rr)
        for k, c in u.items():
            e = 2 * (c * np.exp(1j * k * t)).real; F = F + e * jv(k, rr); dF = dF + e * jvp(k, rr)
        rr = rr - F / dF
    H = lambda p: (lambda g, i: g[i] + (g[i - 1] - g[(i + 1) % len(g)]) ** 2 / (8 * (2 * g[i] - g[i - 1] - g[(i + 1) % len(g)])))(rr * np.cos(t - p), int(np.argmax(rr * np.cos(t - p))))
    return np.array([H(p) + H(p + np.pi) for p in phis]) - 2 * j


def model_width(u, phis):
    he = np.zeros_like(phis); v = np.zeros_like(phis); vr = np.zeros_like(phis); vt = np.zeros_like(phis)
    for k, c in u.items():
        e = 2 * (c * np.exp(1j * k * phis)).real
        if k % 2 == 0: he += e * jv(k, j) / J1
        else:
            v += e * jv(k, j) / J1; vr += e * jvp(k, j) / J1; vt += 2 * (1j * k * c * np.exp(1j * k * phis)).real * jv(k, j) / J1 / j
    return 2 * he + v ** 2 / j + 2 * v * vr + j * vt ** 2


rng = np.random.default_rng(5); ph = np.linspace(0, np.pi, 9)
for eps in (1e-2, 1e-3, 1e-4):
    u = {k: (rng.standard_normal() + 1j * rng.standard_normal()) * J1 / jv(k, j) / 6 * (eps if k % 2 == 0 else np.sqrt(eps) / k) for k in (2, 3, 4, 5, 6, 7)}
    ex, mo = exact_width_minus_2j(u, ph), model_width(u, ph)
    print(f'eps={eps:.0e}: max|width-2j|={np.abs(ex).max():.3e}, max|exact-model|={np.abs(ex-mo).max():.2e}  (expected O(eps^1.5) or smaller = {eps**1.5:.0e})')


def simulate(D0, m, chains=3000, sweeps=1500, burn=500, seed=0):
    rng = np.random.default_rng(seed); ks = np.arange(2, m + 1); n = len(ks); np_ = 96
    ph = 2 * np.pi * np.arange(np_) / np_; E = np.exp(1j * np.outer(ks, ph))
    ka = jv(ks, j) / J1; kr = jvp(ks, j) / J1; ev = ks % 2 == 0
    u = np.zeros((chains, n), complex); a0 = np.sqrt(rng.chisquare(2 * n + 3, chains))
    he = np.zeros((chains, np_)); v = he.copy(); vr = he.copy(); vt = he.copy()
    width = lambda he, v, vr, vt: (2 * he + v * v / j + 2 * v * vr + j * vt * vt).max(1)
    step = np.where(ev, D0 / ka / 4, np.sqrt(D0) / ka / ks); step = np.minimum(step, .5)
    rot = 2 * np.pi * np.arange(24) / 24; Er = np.exp(1j * np.outer(ks, rot)); sg = np.array([(-1) ** (k // 2) for k in ks])
    Xs = []; Ms = np.zeros(n); cnt = 0; acc = np.zeros(n); tries = 0; Ve, Vo = 1 + 2 * ev.sum(), 2 + 2 * (~ev).sum()
    for s in range(burn + sweeps):
        a0 = np.sqrt(rng.chisquare(2 * n + 3, chains) / (1 + 2 * (np.abs(u) ** 2).sum(1)))
        for i in range(n):
            du = step[i] * (rng.standard_normal(chains) + 1j * rng.standard_normal(chains)) * np.where(rng.random(chains) < .3, .2, 1)
            un = u[:, i] + du; e = 2 * (du[:, None] * E[i][None]).real
            if ev[i]: hen, vn, vrn, vtn = he + e * ka[i], v, vr, vt
            else: hen, vn, vrn, vtn = he, v + e * ka[i], vr + e * kr[i], vt + 2 * (1j * ks[i] * du[:, None] * E[i][None]).real * ka[i] / j
            ok = (width(hen, vn, vrn, vtn) <= D0) & (rng.random(chains) < np.exp(np.minimum(0, a0 ** 2 * (np.abs(u[:, i]) ** 2 - np.abs(un) ** 2))))
            u[ok, i] = un[ok]
            if ev[i]: he[ok] = hen[ok]
            else: v[ok], vr[ok], vt[ok] = vn[ok], vrn[ok], vtn[ok]
            acc[i] += ok.mean()
        tries += 1
        if s < burn and s % 20 == 19: step *= np.clip(acc / tries / .35, .5, 2); acc[:] = 0; tries = 0
        if s >= burn and s % 5 == 0:
            a = u * a0[:, None]; U = 2 * (a[:, :, None] * Er[None] * sg[None, :, None]).real
            P, R = a0[:, None] + U[:, ev].sum(1), U[:, ~ev].sum(1)
            Xs.append((P**4 - 6*Ve*P**2 + 3*Ve**2 + R**4 - 6*Vo*R**2 + 3*Vo**2 + 2*(P**2 - Ve)*(R**2 - Vo)).mean())
            Ms += (np.abs(a) ** 2).mean(0); cnt += 1
    Ms /= cnt; Xs = np.array(Xs); bl = Xs[:len(Xs) // 10 * 10].reshape(10, -1).mean(1)
    ve, vo = 1 + 2 * (1 - Ms[ev]).sum(), 2 + 2 * (1 - Ms[~ev]).sum()
    print(f'D0={D0:.0e} m={m}: <X>={Xs.mean():.1f}+-{bl.std()/np.sqrt(9):.1f}; effective V_e={ve:.2f}, V_o={vo:.2f}, -2(V_e^2+2V_eV_o-V_o^2)={-2*(ve*ve+2*ve*vo-vo*vo):.1f}; M_k (k=2..): ' + ' '.join(f'{x:.2f}' for x in Ms), flush=True)


# usage: python3 near_threshold.py chains sweeps indices-of-jobs (comma separated)
if len(sys.argv) > 1:
    jobs = ((1e-1, 7), (1e-2, 8), (1e-3, 9), (1e-4, 10), (1e-6, 12), (1e-8, 13), (1e-12, 16))
    for i in map(int, sys.argv[3].split(',')):
        simulate(*jobs[i], chains=int(sys.argv[1]), sweeps=int(sys.argv[2]), burn=int(sys.argv[2]))
