"""Curated by Paata Ivanisvili.

Toy run of the iteration in the proof of P1 (evidence only, never proof).

System: pairs psi_i^{+-} = cos(N_i x) +- sin(N_i x) phi(x - x_i) (blocks of n = 2 functions, as in P4(iii)).
The correction into U is replaced by the elementary one into L^infinity (truncation at a deliberately low
level), so this tests only the combinatorial part of the proof: the choice of b_i good for both signs and for
both functionals of a block, the decreasing thresholds t_k, and the decay of the damaged mass sigma_k.
"""
import numpy as np

rng = np.random.default_rng(1)
M = 2 ** 17
x = 2 * np.pi * np.arange(M) / M
I, m = 60, 100
Ns = 400 * np.arange(1, I + 1)
norm2 = 1 + m * (2 * m + 1) / (3 * (m + 1))
k = np.arange(-m, m + 1)


def phi(shift):
    s = np.sin((x - shift) / 2)
    small = np.abs(s) < 1e-12
    with np.errstate(divide="ignore", invalid="ignore"):
        F = (np.sin((m + 1) * (x - shift) / 2) / s) ** 2 / (m + 1)
    F[small] = m + 1
    return F / np.sqrt(norm2)


freq = np.abs(np.fft.fftfreq(M, 1 / M))
psi = np.zeros((I, 2, M))
G = np.zeros((I, M))
for i in range(I):
    p = phi(rng.uniform(0, 2 * np.pi))
    c, s = np.cos(Ns[i] * x), np.sin(Ns[i] * x)
    psi[i, 0], psi[i, 1] = c + s * p, c - s * p
    while True:
        t = rng.uniform(-1, 1, 2)
        h = np.fft.fft(t[0] * np.sign(psi[i, 0]) + t[1] * np.sign(psi[i, 1]))
        h[(freq < Ns[i] - m) | (freq > Ns[i] + m)] = 0
        g = np.fft.ifft(h).real
        if np.abs(psi[i] @ g / M).min() >= 0.08:      # beta/(2n) with beta = 1/3, n = 2
            G[i] = g
            break
flat = psi.reshape(2 * I, M)
print("Gram error:", np.abs(flat @ flat.T / M - np.eye(2 * I)).max())
Gc = np.einsum("lam,im->ila", psi, G, optimize=True) / M      # Gc[i,l,a] = (G_i, psi_l^a)
off = Gc.copy()
off[np.arange(I), np.arange(I)] = 0
print("max |(G_i,psi_j)| over j outside the block:", np.abs(off).max())
gd = Gc[np.arange(I), np.arange(I)]                           # (G_i, psi_i^{+-})
kappa = np.abs(gd).min()
print("kappa =", kappa, " max ||G_i||_4 =", (np.mean(G ** 4, axis=1) ** 0.25).max())

for level in (0.8, 1.2, 2.0):
    a = 1 / np.arange(1, 2 * I + 1) ** 0.75
    a = rng.permutation(a / np.sqrt((a ** 2).sum())).reshape(I, 2)
    A = a.max(axis=1)
    F = np.zeros(M)
    print(f"\ntruncation level {level} * ||Phi||_2")
    for step in range(40):
        tk = 1 + 2.0 ** (-step)
        coef = np.einsum("iam,m->ia", psi, F) / M
        bad = np.where((np.abs(coef) < tk * A[:, None]).any(axis=1))[0]
        sigma = np.sqrt((A[bad] ** 2).sum())
        print(f"  step {step}: |B_k| = {len(bad):2d}, sigma_k = {sigma:.3e}, ||F_k||_inf = {np.abs(F).max():.3f}")
        if len(bad) == 0:
            break
        Phi = np.zeros(M)
        for i in bad:
            L = 9 * 2 / kappa
            for b in np.linspace(0, L * A[i], 4001):          # smallest admissible b on a grid
                if min(np.abs(coef[i] + b * gd[i]).min(), np.abs(coef[i] - b * gd[i]).min()) >= 2 * A[i]:
                    break
            else:
                raise RuntimeError("no admissible b: contradicts step (a)")
            Phi += rng.choice([-1, 1]) * b * G[i]
        lam = level * np.sqrt(np.mean(Phi ** 2)) * (step + 1)
        F = F + np.clip(Phi, -lam, lam)
    coef = np.einsum("iam,m->ia", psi, F) / M
    print("  final min |(F,psi_j)|/a_j =", (np.abs(coef) / a).min())
