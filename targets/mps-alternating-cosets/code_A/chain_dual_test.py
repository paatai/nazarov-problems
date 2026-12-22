# Curated by Paata Ivanisvili
# Evidence only (no proof uses this file).  Dyadic chain: blocks theta_i + {2^i,...,2^(i+1)-2}, theta_i = 0 (i even), 1/2 (i odd), i = 1..n.
# For a block k we build E_k(y) = S(y) sum_{lambda in block k} b_lambda/(S'(lambda)(y-lambda)) with
#   S(y) = sin(pi(y-p_s)) prod_i Gamma(y-p_i+1)/Gamma(y-p_i+g_i) * V(y),   V(y) = prod_n (y+y_n)/(y+n),  y_n = n + beta(n),
#   beta' = sum_i alpha_i chi_{p_i} + DEC chi_{2^k},  chi_P(s) = 1/(2 log(SPR) s) on [P/SPR, SPR P]
# (in the proof DEC = 2 and SPR = 2; the output is given for that choice and for the gentler choice DEC = 1, SPR = 8),
# and print ||T_k||_2 2^(k/2) and max|T_k| for the worst of several flat data b (|b| = 2^-k), and the decay above the block.
import numpy as np, time, sys
from scipy.special import gammaln, gammasgn
A0 = 16.0; DEC = 2.0; SPR = 2.0

def chain(n):
    # translated by -3/2, so that lambda_1 = 1 and the free half-axis carries the lattice Z
    return [(i, 0.5 * (i % 2), 2 ** i + 0.5 * (i % 2) - 1.5 + np.arange(2 ** i - 1)) for i in range(1, n + 1)]

def zeros_data(n):
    bl = chain(n); p = []; al = []
    for (i0, t0, x0), (i1, t1, x1) in zip(bl[:-1], bl[1:]):
        G = x1[0] - x0[-1]; q = int(np.ceil(G - 1.25 - 1e-12)); g = G - q
        p.append(x1[0]); al.append(1 - g)
    return bl, np.array(p), np.array(al)

def primitive_chi(s, P):                      # int_0^s chi_P
    return np.clip(np.log(np.maximum(s, 1e-300) / (P / SPR)) / (2 * np.log(SPR)), 0, 1)

def beta(s, p, al, k):
    b = DEC * primitive_chi(s, max(2.0 ** k, A0))
    for pi, a in zip(p, al): b = b + a * primitive_chi(s, max(pi, A0))
    return b

def logS(y, p, al, ps, yn, M, binf):
    """log|S| and sign at real y; the zeros are removed by the caller"""
    L = np.zeros_like(y); sg = np.ones_like(y)
    for pi, a in zip(p, al):
        u = y - pi
        L += gammaln(u + 1) - gammaln(u + 1 - a); sg *= gammasgn(u + 1) * gammasgn(u + 1 - a)
    L += gammaln(y + M) - gammaln(y + M + binf); sg *= gammasgn(y + M) * gammasgn(y + M + binf)
    return L, sg

def build(n, k, offs=1e-6):
    bl, p, al = zeros_data(n); ps = p[-1]
    smax = int(2 * SPR * max(p[-1], 2 ** k, A0)) + 8; M = smax
    nn = np.arange(M, dtype=float); yn = nn + beta(nn, p, al, k); binf = beta(np.array([1e18]), p, al, k)[0]
    lam = bl[k - 1][2]; coset = lam[0] % 1.0
    # frequencies: the other coset relative to the data is not needed; use the coset of the data for the Fourier series: c_n = E_k(n), n in coset+Z
    return bl, p, al, ps, yn, M, binf, lam, coset

def S_all(y, p, al, ps, yn, M, binf):
    y = np.asarray(y, float); L, sg = logS(y, p, al, ps, yn, M, binf)
    sn = np.sin(np.pi * (y - ps)); L = L + np.log(np.abs(sn)); sg = sg * np.sign(sn)
    out = np.empty_like(y)
    nn = np.arange(M, dtype=float); ch = 4000
    for a in range(0, len(y), ch):
        yy = y[a:a + ch, None]
        num = yy + yn[None, :]; den = yy + nn[None, :]
        r = num / den
        out[a:a + ch] = np.log(np.abs(r)).sum(1); sg[a:a + ch] *= np.prod(np.sign(r), axis=1)
    return L + out, sg

if __name__ == "__main__":
    rng = np.random.default_rng(3)
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    if len(sys.argv) > 3: DEC, SPR = float(sys.argv[2]), float(sys.argv[3])
    print('DEC = %g, SPR = %g' % (DEC, SPR))
    for k in range(2, nmax + 1):
        n = k + 2; t0 = time.time()
        bl, p, al, ps, yn, M, binf, lam, coset = build(n, k)
        h = 1e-5
        Lp, sp = S_all(lam + h, p, al, ps, yn, M, binf); Lref = Lp.max()
        dS = sp * np.exp(Lp - Lref) / h                              # S'(lambda), up to the common factor exp(-Lref)
        X = 2 ** (k + 4)
        freq = coset + np.arange(-X, X) + 1e-7                       # c_n = E_k(n) for n in the coset of the data
        LS, sS = S_all(freq, p, al, ps, yn, M, binf); Sf = sS * np.exp(LS - Lref)
        K = Sf[:, None] / (dS[None, :] * (freq[:, None] - lam[None, :]))
        best2 = 0; bestinf = 0
        C2 = K.T @ K; w = 2.0 ** (-k)
        tests = [np.ones(len(lam)), (-1.0) ** np.arange(len(lam))] + [np.exp(2j * np.pi * rng.random(len(lam))) for _ in range(6)]
        res = []
        for b in tests:
            for it in range(12):                                    # power-type ascent of ||sum b K||_2 over |b_j| = 1
                v = C2 @ b; b = np.where(np.abs(v) > 0, v / np.maximum(np.abs(v), 1e-300), 1)
            c = w * (K @ b); T = np.fft.fft(np.concatenate([c, np.zeros(6 * len(c))])); res.append((np.sqrt((np.abs(c) ** 2).sum() * 2 ** k), np.abs(T).max()))
        res = np.array(res)
        # values on the other blocks (should vanish) and decay above the block, for the last test sequence
        far = coset + 2.0 ** (k + 3) + np.arange(2 ** (k + 2)) + 1e-7
        print("k=%2d  L=%5d: sup over flat b of 2^(k/2)||T_k||_2 = %.3f,  max|T_k| = %.3f   (%.0fs)" % (k, len(lam), res[:, 0].max(), res[:, 1].max(), time.time() - t0), flush=True)
