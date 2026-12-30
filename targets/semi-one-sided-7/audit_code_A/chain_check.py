# Curated by Paata Ivanisvili
# Hostile test of Lemma 1, of (6.4), (6.5) and of Lemma 2 on extremal functions (double precision, moderate sizes).
# f is the function that maximizes |f^(-k0)| for given D and K (see extremal.py): f = conj(v)/delta, v = sum t_k C_k.
# We do not test the inequalities with the huge constants of the text (this would say nothing); we print the constants that are really needed:
#   c1_eff  = max_x ( log|F_i(x+iY_i)| + m - q^r P_{Y_i}D ) / W_{i-1}                       (text: c_1 = 9)
#   E_eff   = ( b_i - max{ -m + 7 kap_{i+1} y, max(-m,b_i,b_{i+1}) - kap_{i+1} y / 2 } - q^r sigma ) / W_{i+1}   (text: 2 + 18 W)
#   C1_eff  = max_{k in K_0} ( log|a_k| + m ) / l,  l = max(1, max_i 2^{-eps1 i} w_i, Lambda)      (text: 101500)
import numpy as np
rng = np.random.default_rng(12345)
N = 2**14
x = np.arange(N) / N
eps1 = 1 / 125; eps2 = 1 / 124; q = 61 / 60

def delta_coeffs(c, L):
    s = -2 * np.asarray(c[:L + 1], complex); s[0] = 0
    d = np.zeros(L + 1, complex); d[0] = 1
    a = np.arange(L + 1) * s
    for k in range(1, L + 1):
        d[k] = np.dot(a[1:k + 1], d[k - 1::-1][:k]) / k
    return d

def cuts(K):
    kap0 = max(K); K = np.array(sorted(K), float); kap = [float(kap0)]; i = 1; worst = 0
    while kap[-1] >= 1e-9 and i < 40:
        lam = kap0 * 4.0**(-i)
        sel = K[(K > lam) & (K <= 4 * lam)]
        grid = np.linspace(lam, 2 * lam, 2003)[1:-1]
        if len(sel):
            val = np.zeros_like(grid)
            for k in sel:
                with np.errstate(divide='ignore', invalid='ignore'):
                    t = np.where(grid < k, -np.log(np.maximum(1 - grid / k, 1e-300)), 0)
                val += t
            j = np.argmin(val); kap.append(grid[j]); worst = max(worst, val[j] / len(sel))
        else:
            kap.append(1.5 * lam)
        if lam < 0.2: break
        i += 1
    return kap, worst

def poisson(Dh, y):
    fr = np.abs(np.fft.fftfreq(N, 1 / N))
    return np.maximum(np.fft.ifft(Dh * np.exp(-fr * y)).real, 0)

def S_hat(Pd):
    a = np.quantile(Pd, np.linspace(0.02, 0.9999, 50)); a = a[a > 0]
    if len(a) == 0: return 0.0
    v = np.array([t * min(1, max(0, 8 * np.minimum(Pd, t).mean() / t - 1)) for t in a])
    return v.max()

def run(name, D, K, k0):
    K = sorted(K); S = [0] + K; L = K[-1]; M = D.mean()
    c = np.fft.fft(D) / N
    d = delta_coeffs(c, L)
    A = np.zeros((len(S), L + 1), complex)
    for r, k in enumerate(S): A[r, :k + 1] = np.conj(d[k::-1])
    G = A @ A.conj().T
    t = np.linalg.solve(G.T, np.eye(len(S))[S.index(k0)].astype(complex))
    vc = t @ A                                      # coefficients of v
    v = np.fft.ifft(np.concatenate([vc, np.zeros(N - L - 1)])) * N
    s = -2 * c; s[0] = 0; s[N // 2:] = 0
    dl = np.exp(np.fft.ifft(s) * N)
    f = np.conj(v) / dl
    f = f / np.sqrt(np.mean(np.abs(f)**2 * np.exp(-2 * D)))
    fh = np.fft.fft(f) / N                          # f^(j)
    neg = {k: fh[-k] for k in range(1, N // 2)}
    leak = max(abs(neg[k]) for k in range(1, N // 2) if k not in set(K))
    a = {k: neg[k] for k in K}
    m = 0.0; D0 = np.maximum(np.log(np.abs(f) + 1e-300), 0); D0h = np.fft.fft(D0)
    kap, wc = cuts(K)
    blocks = [[k for k in K if kap[i + 1] < k <= kap[i]] for i in range(len(kap) - 1)]
    w = [len(b) for b in blocks]
    # Lemma 1 (b)
    bad = -9
    for i in range(1, len(blocks)):
        for j in range(i):
            ks = np.array([k for b in blocks[j:i] for k in b], float)
            if len(ks) and sum(w[j:i + 1]):
                bad = max(bad, -np.log(np.prod(1 - kap[i] / ks)) / sum(w[j:i + 1]))
    b = [max([np.log(abs(a[k])) for k in bl if abs(a[k]) > 0], default=-np.inf) for bl in blocks]
    # Step A and Step B with j = 0
    freqs = np.fft.fftfreq(N, 1 / N)               # frequency j of e^{ijx}; k = -j
    k_all = -freqs
    F = fh.copy()
    ok = (k_all <= 0) | np.isin(k_all, K); F[~ok] = 0       # rounding noise at the forbidden frequencies
    Y = 0.0; W = np.cumsum(w); c1 = -np.inf; Ee = -np.inf
    for i in range(len(blocks)):
        r = i
        if i > 0 and w[i - 1] > 0:
            for kk in blocks[i - 1]: F = F * (1 - k_all / kk)
            for kk in blocks[i - 1]: F[-kk] = 0
            Y += w[i - 1] / kap[i - 1]
        if i > 0 and W[i - 1] > 0:
            val = np.fft.ifft(F * np.where(F != 0, np.exp(np.minimum(k_all * Y, 600)), 0)) * N
            c1 = max(c1, np.max(np.log(np.abs(val) + 1e-300) + m - q**r * poisson(D0h, Y)) / W[i - 1])
        if i + 1 < len(blocks) and b[i] > -np.inf:
            for mult in [1.01, 2, 5, 20, 60]:
                y = max(Y * mult, mult / kap[i + 1])
                Pd = poisson(D0h, y); sig = np.quantile(Pd, 0.75)
                rhs = max(-m + 7 * kap[i + 1] * y, max(-m, b[i], b[i + 1]) - 0.5 * kap[i + 1] * y)
                Ee = max(Ee, (b[i] - rhs - q**r * sig) / W[i + 1])
    ys = np.geomspace(1e-2 / max(K), 3, 24)
    Lam = 0
    for y in ys:
        s1 = S_hat(poisson(D0h, y)); Lam = max(Lam, s1 * min(1, s1 / (kap[0] * y))**eps2)
    ell = max(1, max(2**(-eps1 * i) * w[i] for i in range(len(w))), Lam)
    C1 = (b[0] + m) / ell
    print(f"{name:44s} n={len(K):3d} M={M:5.1f} int log+|f|={D0.mean():6.2f} leak={leak:.0e} blocks={w} Lemma1: {wc:.2f},{bad:.2f}(<=4)  c1_eff={c1:6.2f}  E_eff={Ee:6.2f}  C1_eff={C1:6.2f} max log|a|/(n+int)={max(max(b), np.log(abs(fh[0])))/(len(K)+D0.mean()):.2f}", flush=True)

def multiscale(beta, freqs, rng):
    w = np.zeros(N)
    for fr in freqs: w += (0.5 + rng.random()) * np.cos(2 * np.pi * (fr * x + rng.random()))
    return w > np.quantile(w, 1 - beta)

if __name__ == "__main__":
    import sys
    for l in [float(t) for t in sys.argv[1:]] or [6, 12, 16]:
        for Dname, E in [("arc 1/4", x < 1 / 4), ("arc 1/16", x < 1 / 16), ("arc 1/64", x < 1 / 64), ("multi 2^i, 1/4", multiscale(1 / 4, [2**i for i in range(9)], rng)),
                         ("multi 4^i, 1/8", multiscale(1 / 8, [4**i for i in range(5)], rng)), ("multi 2^i, 1/32", multiscale(1 / 32, [2**i for i in range(9)], rng))]:
            D = poisson(np.fft.fft(l * E.astype(float)), 0.004)      # smooth, so that aliasing is negligible
            for Kname, K in [("1..8", range(1, 9)), ("2^i, i<9", [2**i for i in range(9)]), ("33..40", range(33, 41)), ("4^i+{0,1,2}", [4**i + t for i in range(1, 5) for t in range(3)]),
                             ("5*{1..6}", [5 * t for t in range(1, 7)]), ("4^i, 3*4^i", [c * 4**i for i in range(5) for c in (1, 3)])]:
                for k0 in [0, max(K)]:
                    run(f"l={l} {Dname}; K={Kname}; k0={k0}", D, list(K), k0)
