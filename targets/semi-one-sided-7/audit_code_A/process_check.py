# Curated by Paata Ivanisvili
# End-to-end test of Section 8 on extremal functions f (see chain_check.py): the real process (cuts, Lambda_j, l_j, h_j, D_{j+1}) with the constant
# C_1 of Lemma 2 replaced by a small number c.  We print the largest violation of the invariant of Lemma 5,
#    viol = max_j max_x ( log|f_j(x+iH_j)| + m_j - D_j(x) )     (must be <= 0 if C_1 is large enough; here c is tiny, so viol <= 0 is a strong test),
# the quotient of the total loss sum l_j by n + mean(D_0), and the check of the dichotomy of Lemma 6 (G >= eta_1 Lambda or Lambda' >= (1+eps_2/4) Lambda).
import numpy as np, sys
import chain_check as cc
from chain_check import N, x, delta_coeffs, cuts, poisson, multiscale, eps1
rng = np.random.default_rng(777)

def S_hat(Pd, m=160):
    lo, hi = max(Pd.max() * 1e-6, 1e-12), Pd.max() * 1.0001
    if Pd.max() < 1e-12: return 0.0
    a = np.unique(np.concatenate([np.quantile(Pd, np.linspace(0, 1, m)), [8 * Pd.mean() * t for t in np.linspace(.05, 1, 40)]])); a = a[a > 0]
    s = np.sort(Pd); cs = np.concatenate([[0], np.cumsum(s)]); k = np.searchsorted(s, a)
    psi = (cs[k] + a * (N - k)) / N
    return float(np.max(a * np.minimum(1, np.maximum(0, 8 * psi / a - 1))))

def Lam(Dh, kap, eps2):
    best = 0
    for y in np.geomspace(1e-2 / max(kap, 1), 12, 30):
        s = S_hat(poisson(Dh, y)); best = max(best, s * min(1, s / (kap * y))**eps2)
    return best

def extremal(D, K, k0):
    S = [0] + K; L = K[-1]; c = np.fft.fft(D) / N; d = delta_coeffs(c, L)
    A = np.zeros((len(S), L + 1), complex)
    for r, k in enumerate(S): A[r, :k + 1] = np.conj(d[k::-1])
    t = np.linalg.solve((A @ A.conj().T).T, np.eye(len(S))[S.index(k0)].astype(complex))
    v = np.fft.ifft(np.concatenate([t @ A, np.zeros(N - L - 1)])) * N
    s = -2 * c; s[0] = 0; s[N // 2:] = 0
    f = np.conj(v) / np.exp(np.fft.ifft(s) * N)
    return f / np.sqrt(np.mean(np.abs(f)**2 * np.exp(-2 * D)))

def process(name, f, K, c, eps1=eps1):
    eps2 = eps1 / (1 - eps1); eta1 = eps2 / 64
    fh = np.fft.fft(f) / N; k_all = -np.fft.fftfreq(N, 1 / N)
    fh[(k_all >= 1) & ~np.isin(k_all, K)] = 0
    kap, _ = cuts(K); w = [sum(1 for k in K if kap[i + 1] < k <= kap[i]) for i in range(len(kap) - 1)]
    J = max(i for i in range(len(w)) if w[i])
    H, m = 0.0, 0.0; D = np.maximum(np.log(np.abs(f) + 1e-300), 0); D0 = D.mean(); tot = 0; viol = -np.inf; dich = True; Lsum = 0
    LamNext = None
    for j in range(J + 2):
        val = np.fft.ifft(np.where(fh != 0, fh * np.exp(np.minimum(k_all * H, 500)), 0)) * N
        viol = max(viol, np.max(np.log(np.abs(val) + 1e-300) + m - D))
        if j == J + 1: break
        if w[j] == 0: continue
        Dh = np.fft.fft(D); L = Lam(Dh, kap[j], eps2)
        l = max(1, max(2**(-eps1 * (i - j)) * w[i] for i in range(j, len(w))), L); h = 4 * l / kap[j]
        D1 = np.maximum(poisson(Dh, h) - l, 0); G = D.mean() - D1.mean()
        L1 = Lam(np.fft.fft(D1), kap[j + 1], eps2)
        if L > 1e-3 and not (G >= eta1 * L * .999 or L1 >= (1 + eps2 / 4) * L * .999): dich = False
        fh[(k_all > kap[j + 1])] = 0
        D = D1; H += h; m -= (c + 4) * l; tot += l; Lsum += L
    g0 = np.log(abs(fh[0]) + 1e-300)
    n = len(K)
    print(f"{name:52s} n={n:3d} int={D0:6.2f} blocks={w[:J+1]} viol={viol:8.2f}  sum l/(n+int)={tot/(n+D0):5.2f}  sum Lambda/int={Lsum/max(D0,1e-9):5.2f}  dichotomy={'ok' if dich else 'FAILS'}", flush=True)
    return viol, dich

if __name__ == "__main__":
    c = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
    print("constant c used in place of C_1 = 101500:", c, flush=True)
    sets = [("arc 1/8", x < 1 / 8), ("multi 2^i, 1/4", multiscale(1 / 4, [2**i for i in range(9)], rng)), ("multi 4^i, 1/8", multiscale(1 / 8, [4**i for i in range(5)], rng)), ("arc 1/64", x < 1 / 64)]
    Ks = [("2^i, i<10", [2**i for i in range(10)]), ("4^i+{0,1,2}", [4**i + t for i in range(1, 5) for t in range(3)]), ("4^i, 3*4^i", sorted(t * 4**i for i in range(5) for t in (1, 3))), ("1..8", list(range(1, 9)))]
    for Kname, K in Ks:
        for l in [16, 8]:
            for Dname, E in sets:
                D = poisson(np.fft.fft(l * E.astype(float)), 0.004)
                for k0 in [0, max(K)]:
                    process(f"l={l} {Dname}; K={Kname}; k0={k0}", extremal(D, K, k0), K, c)
