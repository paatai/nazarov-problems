# Curated by Paata Ivanisvili
# Integrator's check (support only, no proof depends on it) of the test function of McGehee-Pigno-Smith type
#   F = sum_i f_i prod_{q>i} exp(-h_q),  f_i = sum_{y in B_i} w_y G_y e(-yt),  u_i = |f_i|,  Re h_i = u_i,  frequencies of h_i <= 0,
# with G_y = conj(sgn a_y) psi(|a_y|) for given complex numbers a_y (y in E), psi(v) = min(1, v/lam).  Tested:
#   |F| <= 2;  the coefficients c_y of e(-yt) vanish below the last block;
#   Re sum_{y in E} a_y c_y >= (1/2) sum_i kappa_i sum_{y in B_i} w_y phi(|a_y|),  phi(v) = v psi(v).
# Case A: E = H (all rows full), ratio 1024.  Case B: E contains Lambda-1 intermediate rows per full row, ratio 4096 Lambda^2.
import numpy as np
rng = np.random.default_rng(7)
def completion(u):                                   # h with Re h = u and frequencies <= 0
    n = len(u); c = np.fft.fft(u) / n                # u(t_j) = sum_k c_k e(k t_j)
    d = np.zeros(n, complex); d[0] = c[0].real; d[n // 2 + 1:] = 2 * c[n // 2 + 1:]
    return np.fft.ifft(d) * n
def run(name, k, Lam, kind, n=2 ** 20):
    m = k[-1]; J = len(k); full = np.zeros(Lam * m + 40, bool)
    pos = np.sort(rng.choice(Lam * m, m, replace=False)) if kind == "random" else np.arange(0, Lam * m, Lam) + Lam - 1
    if Lam > 1: pos = np.arange(0, Lam * m, Lam) + rng.integers(0, Lam, m) if kind == "random" else pos       # at most Lam*k rows of E above the k-th full one
    y_top = Lam * m + 200; H = y_top - pos; E = y_top - np.arange(Lam * m + 40) if Lam > 1 else np.concatenate([H, y_top - Lam * m - 40 - np.arange(40)])
    if Lam == 1: E = np.concatenate([H, H[-1] - 1 - np.arange(40)])
    inH = np.isin(E, H); lam = 5.0
    a = {"random": lambda: rng.exponential(9, len(E)) * np.exp(2j * np.pi * rng.random(len(E))), "coherent": lambda: np.where(inH, 20.0, 4.9) * np.ones(len(E), complex)}[kind]()
    psi = np.minimum(1, abs(a) / lam); G = np.conj(a) / np.maximum(abs(a), 1e-300) * psi; phi = abs(a) * psi
    F = np.zeros(n, complex); W = np.zeros(len(E)); blk = -np.ones(len(E), int); hs, k0 = [], 0
    for i, ki in enumerate(k):
        hi = E.max() + 1 if i == 0 else H[k[i - 1] - 1]; sel = (E >= H[ki - 1]) & (E < hi); ni = ki - k0; k0 = ki
        W[sel] = np.where(inH[sel], 1 / (2 * ni) if Lam == 1 else 1 / (4 * ni), 1 / (8 * Lam * ni)); blk[sel] = i
        c = np.zeros(n, complex); np.add.at(c, (-E[sel]) % n, W[sel] * G[sel]); f = np.fft.ifft(c) * n
        h = completion(abs(f)); F = F * np.exp(-h) + f; hs.append(h[:].mean().real)
    kap = np.exp(-np.array([sum(hs[i + 1:]) for i in range(J)])); C = np.fft.fft(F) / n; cy = C[(-E) % n]
    low = abs(C[(-np.arange(1, E[blk >= 0].min() - 1)) % n]).max(); s = blk >= 0
    lhs, rhs = (a * cy).sum().real, sum(kap[blk[s]] * W[s] * phi[s])
    print("%-28s max|F| = %.4f, below the blocks %.1e, Re sum a c / main sum = %.4f (needed 0.5)" % (name, abs(F).max(), low, lhs / rhs), flush=True)
print("Curated by Paata Ivanisvili")
run("A: k=(8,8192), random", (8, 8192), 1, "random"); run("A: k=(8,8192), coherent", (8, 8192), 1, "coherent")
run("A: k=(1,1024,65536/2), coh.", (1, 1024, 32768), 1, "coherent")
run("B: Lam=2, k=(2,32768), random", (2, 32768), 2, "random"); run("B: Lam=2, k=(2,32768), coh.", (2, 32768), 2, "coherent")
run("B: Lam=3, k=(1,36864), random", (1, 36864), 3, "random"); run("B: Lam=3, k=(1,36864), coh.", (1, 36864), 3, "coherent")
def Phi(B, lam, n=2 ** 20):
    c = np.zeros(n, complex); c[np.array(B) % n] = 1; v = abs(np.fft.fft(c)); return np.mean(np.where(v >= lam, v, v * v / lam))
for nm, B in (("interval", np.arange(4096)), ("random", rng.choice(2 ** 18, 4096, replace=False)), ("squares", np.arange(700) ** 2)):
    print("Phi_lam(%s, %d points), lam = 1, 16, 256: " % (nm, len(B)), ", ".join("%.3f" % Phi(B, l) for l in (1, 16, 256)), "; ln(|B|/lam):", ", ".join("%.2f" % np.log(len(B) / l) for l in (1, 16, 256)))
