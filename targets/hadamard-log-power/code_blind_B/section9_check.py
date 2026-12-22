# Curated by Paata Ivanisvili
# Sanity check of Section 9 on a dyadic grid: E = random union of dyadic intervals of length 2^-J,
# blocks of B dyadic levels, frequencies in block interiors (margin b), Lambda_0 with ratio >= 1.5.
import numpy as np
rng = np.random.default_rng(7)
J, B, b, o = 16, 4, 1, 1
N = 2 ** J
x = np.arange(N) / N
levels = [0] + [o + k * B for k in range(0, (J - o) // B + 1)]
levels = [l for l in levels if l <= J]
def cond(u, l):           # E_lambda[u | D_l]
    m = N >> l
    return np.repeat(u.reshape(-1, m).mean(axis=1), m)
def cond_nu(u, l, dens):  # E_nu[u | D_l], nu = 1_E / |E|
    m = N >> l
    num = (u * dens).reshape(-1, m).sum(axis=1); den = dens.reshape(-1, m).sum(axis=1)
    return np.repeat(np.where(den > 0, num / np.where(den > 0, den, 1), 0), m)
freqs, blocks = [], []
for k in range(2, len(levels)):
    lo, hi = 2 ** (levels[k - 1] + b), 2 ** (levels[k] - b)
    n = int(1.5 * lo) + 1
    while n < hi:
        for s in (1, -1):
            freqs.append(s * n); blocks.append(k)
        n = int(1.5 * n) + 1
freqs, blocks = np.array(freqs), np.array(blocks)
E_ex = np.exp(2j * np.pi * np.outer(freqs, x))        # exponentials on the grid
for delta in (0.5, 0.1, 0.02):
    mask = rng.random(N) < delta
    # give E some structure: thin it by a lacunary-ish pattern in one block
    mask &= (np.cos(2 * np.pi * freqs[len(freqs)//2] * x) > -0.2)
    dens = mask.astype(float); m_E = dens.mean(); nu = dens / dens.sum()
    # block entropies h_k
    h = {}
    for k in range(1, len(levels)):
        a = dens.reshape(-1, N >> levels[k]).sum(1); p = a / a.sum()
        a0 = dens.reshape(-1, N >> levels[k - 1]).sum(1); p0 = np.repeat(a0 / a0.sum(), 2 ** (levels[k] - levels[k - 1]))
        cond_p = np.where(p0 > 0, p / np.where(p0 > 0, p0, 1), 0); u = 2.0 ** (levels[k - 1] - levels[k])
        h[k] = np.sum(np.where(p > 0, p * np.log(np.where(cond_p > 0, cond_p, 1) / u), 0))
    # operators on exponentials: mu_k(e_n), S e_n, T e_n
    HS, Ssup = 0.0, 0.0
    for n, k, e in zip(freqs, blocks, E_ex):
        mu = cond(e, levels[k]) - cond(e, levels[k - 1])
        HS += np.sum(np.abs(cond_nu(mu, levels[k - 1], dens)) ** 2 * nu)
        Ssup = max(Ssup, np.max(np.abs(e - mu)))
    NB = max(np.sum(blocks == k) for k in set(blocks))
    # decomposition for a random G
    c = rng.normal(size=len(freqs)) + 1j * rng.normal(size=len(freqs)); c /= np.linalg.norm(c)
    G = c @ E_ex; Gt = np.zeros(N, complex); TG = np.zeros(N, complex); M2 = 0.0
    for k in set(blocks):
        gk = c[blocks == k] @ E_ex[blocks == k]
        mu = cond(gk, levels[k]) - cond(gk, levels[k - 1]); d = cond_nu(mu, levels[k - 1], dens)
        Gt += mu; TG += d; M2 += np.sum((np.abs(mu) ** 2 - np.abs(d) ** 2) * nu)
    M = Gt - TG; S = G - Gt
    err = np.max(np.abs(G - (M + TG + S)))
    print(f"|E|={m_E:.4f} log(1/|E|)={np.log(1/m_E):.3f} sum h_k={sum(h.values()):.3f}  ||T||_HS^2={HS:.3f} <= 8 N_B sum h={8*NB*sum(h.values()):.3f}"
          f"  ||M||_nu^2={np.sum(np.abs(M)**2*nu):.4f} vs sum={M2:.4f}  sup|e-mu|={Ssup:.3f}  identity err={err:.1e}")
