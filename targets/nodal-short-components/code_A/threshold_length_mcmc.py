# Curated by Paata Ivanisvili
"""Markov chain for the sign of b_chi for SHORT components, length <= 2 pi j + eta (evidence only).
Variant of threshold_sign_mcmc.py with the length of the loop in place of the diameter.

Target law (Kac-Rice at the critical point inside a small loop): modes A_1 = 0, A_0 = a (real), A_k = z_k (2 <= k <= KMAX),
density proportional to exp(-a^2/2 - sum |z_k|^2) |a^2 - |z_2|^2| 1{the zero loop around 0 has diameter <= 2j + eta}.
The loop depends only on s = z/a, so a joint rescaling (a, z) -> (la a, la z) needs no loop computation.
Output: <a^2>, <|z_k|^2>, the second-order test E_phi <X^2 - 2Y> (must be 0) and
R4 = E_phi <X^4 - 12 X^2 Y + 12 Y^2>/24, so that b_rho = (8/3) nu_rho(0) R4.
"""
import sys
import numpy as np
from scipy.special import jv, jn_zeros

j = jn_zeros(0, 1)[0]
KMAX = 10
ks = np.arange(2, KMAX + 1)
nk = len(ks)
NTH = 24
NF = 384
th = 2 * np.pi * np.arange(NTH) / NTH
E = np.exp(1j * np.outer(ks, th))
# tables on r in [0.6 j, 1.5 j]
RT = np.linspace(0.6 * j, 1.5 * j, 3001)
dR = RT[1] - RT[0]
T0 = jv(0, RT)
D0 = -jv(1, RT)
TK = np.array([jv(k, RT) for k in ks])
DK = np.array([0.5 * (jv(k - 1, RT) - jv(k + 1, RT)) for k in ks])
NEW = int(sys.argv[4]) if len(sys.argv) > 4 else 4


def interp(tab, x):
    i = np.clip(x.astype(int), 0, tab.shape[-1] - 2)
    f = x - i
    return tab[..., i] * (1 - f) + tab[..., i + 1] * f


def looplength(s):
    """s: (N, nk) complex. Returns loop diameter, inf if Newton fails."""
    N = s.shape[0]
    cof = 2 * np.real(s[:, :, None] * E[None])  # (N, nk, NTH)
    r = np.full((N, NTH), j)
    for _ in range(NEW):
        x = (r - RT[0]) / dR
        U = interp(T0, x) + np.einsum('nkt,knt->nt', cof, interp(TK, x))
        V = interp(D0, x) + np.einsum('nkt,knt->nt', cof, interp(DK, x))
        r = np.clip(r - U / np.where(np.abs(V) < 1e-3, 1e-3, V), 0.61 * j, 1.49 * j)
    x = (r - RT[0]) / dR
    U = interp(T0, x) + np.einsum('nkt,knt->nt', cof, interp(TK, x))
    ok = (np.abs(U) < 1e-5).all(axis=1) & (np.abs(r - j) < 0.38 * j).all(axis=1)
    # trigonometric interpolation to NF rays
    R = np.fft.rfft(r, axis=1)
    rf = np.fft.irfft(R, n=NF, axis=1) * (NF / NTH)
    k = np.arange(R.shape[1])
    dr = np.fft.irfft(1j * k * R, n=NF, axis=1) * (NF / NTH)
    L = np.sqrt(rf * rf + dr * dr).mean(axis=1) * 2 * np.pi
    L[~ok] = np.inf
    return L


def run(eta, chains, sweeps, burn, rng):
    rho = 2 * np.pi * j + eta
    J1 = jv(1, j)
    Jk = np.array([jv(k, j) for k in ks])
    Lam = np.array([0.5 * (jv(k - 1, j) - jv(k + 1, j)) for k in ks]) / Jk
    mu = (2 * np.pi / j) * (ks**2 + 1 + 2 * j * Lam) * (Jk / J1) ** 2
    win = np.sqrt(eta / mu)
    Nc = 1 + np.sum(1.0 / (1.0 + (2.5 * win) ** 2))
    a = np.full(chains, np.sqrt(2 * Nc + 1)) * rng.choice([-1.0, 1.0], size=chains)
    s = np.zeros((chains, nk), complex)
    phis = 2 * np.pi * np.arange(16) / 16
    acc2 = acc4 = acca = 0.0
    zz = np.zeros(nk)
    rec2, rec4, reca, recf = [], [], [], []
    amp = np.sqrt(2 * Nc + 1)
    step = np.minimum(1.2 * win, 1.0 / amp)
    acr = np.zeros(nk)
    for sw in range(burn + sweeps):
        # joint rescaling moves (three per sweep)
        for _ in range(3):
            lam = np.exp(0.35 * rng.standard_normal(chains))
            z2 = np.sum(np.abs(s) ** 2, axis=1)
            q = np.abs(1 - np.abs(s[:, 0]) ** 2)
            # density in (a, s): |a|^{2 nk} a^2 q exp(-a^2 (1/2 + z2)); Jacobian of a -> lam a: lam
            lr = (2 * nk + 3) * np.log(lam) - a * a * (lam**2 - 1) * (0.5 + z2)
            ac = np.log(rng.random(chains)) < lr
            a = np.where(ac, a * lam, a)
        # single-site moves in s_k
        for i in range(nk):
            prop = s.copy()
            if win[i] * amp > 1.5:  # nearly free: independence sampler from the Gaussian, z = a s
                prop[:, i] = (rng.standard_normal(chains) + 1j * rng.standard_normal(chains)) / np.sqrt(2) / np.abs(a)
                lr = np.zeros(chains)
            else:
                prop[:, i] += step[i] * (rng.standard_normal(chains) + 1j * rng.standard_normal(chains)) / np.sqrt(2)
                lr = -a * a * (np.abs(prop[:, i]) ** 2 - np.abs(s[:, i]) ** 2)
            if i == 0:
                lr = lr + np.log(np.abs(1 - np.abs(prop[:, 0]) ** 2) + 1e-300) - np.log(np.abs(1 - np.abs(s[:, 0]) ** 2) + 1e-300)
            cand = np.log(rng.random(chains)) < lr
            okd = looplength(prop[cand]) <= rho
            idx = np.nonzero(cand)[0][okd]
            s[idx] = prop[idx]
            acr[i] += len(idx) / chains
        if sw < burn:
            continue
        z = a[:, None] * s
        zz += np.mean(np.abs(z) ** 2, axis=0)
        x2 = x4 = 0.0
        for p in phis:
            c = np.cos(p + ks * np.pi / 2)
            X = a * np.cos(p) + 2 * (z.real * c).sum(axis=1)
            Y = np.cos(p) ** 2 / 2 + np.sin(p) ** 2 + (c * c).sum()
            x2 = x2 + (X * X - 2 * Y)
            x4 = x4 + (X**4 - 12 * X * X * Y + 12 * Y * Y)
        Rk = np.abs(z) ** 2
        De = (1 - Rk[:, ks % 2 == 0]).sum(axis=1)
        Do = (1 - Rk[:, ks % 2 == 1]).sum(axis=1)
        recf.append(-a * a * De + De**2 + Do**2 + Do + (0.5 - 0.75 * Rk**2).sum(axis=1) + 0.5)
        rec2.append(x2 / len(phis))
        rec4.append(x4 / len(phis) / 24)
        reca.append(a * a)
    rec2, rec4, reca, recf = map(np.array, (rec2, rec4, reca, recf))  # (sweeps, chains)
    m = lambda q: q.mean()
    se = lambda q: q.mean(axis=0).std(ddof=1) / np.sqrt(q.shape[1])
    v = zz / sweeps
    al = 1 + np.sum((1 - v)[ks % 2 == 1])
    be = 0.5 + np.sum((1 - v)[ks % 2 == 0])
    pred = (2 * al**2 - 4 * al * be - 2 * be**2 + al + be) / 16
    print(f"eta={eta:<8g} <a^2>={m(reca):7.3f}+-{se(reca):.3f}  test2={m(rec2):+.3f}+-{se(rec2):.3f}  "
          f"3b/nu=8R4={8*m(rec4):+.2f}+-{8*se(rec4):.2f}  formula={m(recf):+.2f}+-{se(recf):.2f}  model={8*pred:+.2f}", flush=True)
    print("   <|z_k|^2>, k=2..: " + " ".join(f"{x:.3f}" for x in v) + "   accept " + " ".join(f"{x/(burn+sweeps):.2f}" for x in acr), flush=True)


if __name__ == "__main__":
    chains, sweeps, burn = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = np.random.default_rng(20261222)
    for eta in [float(x) for x in sys.argv[5:]]:
        run(eta, chains, sweeps, burn, rng)
