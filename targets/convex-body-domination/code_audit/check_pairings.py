"""Independent checks (hostile audit) of constructor_A.md, Section 1 constants and Section 2.4 pairings.

(A) c_n^{-1} = sqrt(pi) Gamma((n+1)/2)/Gamma(n/2) <= sqrt(pi n/2)               (Prop. 1.2)
(B) Hilbert pairing of Example H via the exact antiderivative of the kernel, no Fourier series:
    kappa(j) = <H w, v(.-j)>, c_H = sum_j kappa(j) = 4G/pi^2, boundary error |<HW,V> - N c_H| <= 1.06   (Lemma 2.9)
(C) Sibling shift S h_J = h_{J^s}: S f_k = g_k in Example S, computed with an explicit Haar transform   (Lemma 2.8)
Single-threaded.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import mpmath as mp
from scipy.special import gammaln

mp.mp.dps = 30

# (A)
ns = np.arange(1, 5001)
cinv = np.sqrt(np.pi) * np.exp(gammaln((ns + 1) / 2) - gammaln(ns / 2))
print("(A) max_n c_n^{-1}/sqrt(pi n/2), n<=5000:", (cinv / np.sqrt(np.pi * ns / 2)).max())
c3 = mp.quad(lambda t: abs(mp.cos(t)) * mp.sin(t), [0, mp.pi / 2, mp.pi]) / 2  # n=3: int |theta_1| dsigma = 1/2
print("    check n=3: c_3 (quadrature) =", mp.nstr(c3, 12), " formula 1/c_3 =", cinv[2])


# (B) exact pairing of piecewise constant functions under H
def Psi(u):
    u = mp.mpf(u)
    return mp.mpf(0) if u == 0 else u * mp.log(abs(u)) - u


def pair_H(pieces_u, pieces_v):
    """<H u, v> for u = sum c 1_[a,b), v = sum e 1_[c,d);  H u(x) = (1/pi) p.v. int u(y)/(x-y) dy."""
    tot = mp.mpf(0)
    for (a, b, cu) in pieces_u:
        for (c, d, ev) in pieces_v:
            tot += cu * ev * (Psi(d - a) - Psi(c - a) - Psi(d - b) + Psi(c - b))
    return tot / mp.pi


q = mp.mpf(1) / 4
w = [(0, q, 1), (2 * q, 3 * q, -1)]            # (1,0,-1,0)
v = [(q, 2 * q, 1), (3 * q, 1, -1)]            # (0,1,0,-1)


def kappa(j):
    return pair_H(w, [(c + j, d + j, e) for (c, d, e) in v])


J = 400
kap = {j: kappa(j) for j in range(-J, J + 1)}
G = mp.catalan
cH = 4 * G / mp.pi ** 2
S_trunc = sum(kap.values())
# tail: |kappa(j)| <= 1/(32 pi (|j|-1)^3) (constructor); also report the actual decay
print("(B) c_H = 4G/pi^2 =", mp.nstr(cH, 15))
print("    sum_{|j|<=%d} kappa(j) =" % J, mp.nstr(S_trunc, 15), " diff =", mp.nstr(S_trunc - cH, 5))
print("    kappa(0), kappa(1), kappa(-1), kappa(2), kappa(-2):",
      [mp.nstr(kap[j], 8) for j in (0, 1, -1, 2, -2)])
ratio = max(abs(kap[j]) * 32 * mp.pi * (abs(j) - 1) ** 3 for j in range(-J, J + 1) if abs(j) >= 2)
print("    max_{|j|>=2} |kappa(j)| * 32 pi (|j|-1)^3 =", mp.nstr(ratio, 6), "(must be <= 1)")
print("    |kappa(+-1)| <= 1/2 ?", mp.nstr(abs(kap[1]), 6), mp.nstr(abs(kap[-1]), 6))


def err(N):
    """<HW,V> - N c_H = -sum_{|j|<N} |j| kappa(j) - N sum_{|j|>=N} kappa(j); exact for N <= J+1,
    for N > J+1 the neglected part is <= sum_{|j|>J} |j||kappa(j)| + small < 1e-4."""
    if N <= J + 1:
        s1 = sum(abs(j) * kap[j] for j in range(-(N - 1), N))
        s0 = sum(kap[j] for j in range(-(N - 1), N))
        return -s1 - N * (cH - s0)
    return -sum(abs(j) * kap[j] for j in range(-J, J + 1))


worst = 0
for N in list(range(1, J + 2)) + [2 ** 9, 2 ** 12, 2 ** 15, 2 ** 18, 2 ** 24]:
    e = err(N)
    worst = max(worst, abs(e))
    if N in (1, 2, 3, 4, 8, 64, 256, 2 ** 9, 2 ** 24):
        print("    N=%8d  <HW,V> = %s   <HW,V>-N c_H = %s" % (N, mp.nstr(N * cH + e, 10), mp.nstr(e, 8)))
print("    max |<HW,V>-N c_H| over tested N:", mp.nstr(worst, 8), "(claimed <= 1.06)")
for (n, L) in [(1, 3), (2, 3), (3, 3), (4, 4), (8, 8), (20, 20)]:
    lam = sum(cH + err(2 ** (L * k)) / 2 ** (L * k) for k in range(1, n + 1))
    print("    Lambda_H(n=%d,L=%d) = %s   vs claimed lower bound 0.37n-0.16 = %.4f" % (n, L, mp.nstr(lam, 10), 0.37 * n - 0.16))

# (C) sibling shift on a dyadic grid
def haar_coeffs(vals, M):
    """vals: values on 2^M equal cells of [0,1). Return dict (level l, index i) -> <f, h_J>, J = [i 2^-l, (i+1) 2^-l)."""
    out = {}
    h = 2.0 ** (-M)
    for l in range(0, M):
        size = 2 ** (M - l)
        for i in range(2 ** l):
            seg = vals[i * size:(i + 1) * size]
            left, right = seg[: size // 2].sum() * h, seg[size // 2:].sum() * h
            out[(l, i)] = (left - right) / np.sqrt(2.0 ** (-l))
    return out


def haar_synth(coeffs, M):
    vals = np.zeros(2 ** M)
    for (l, i), c in coeffs.items():
        if c == 0:
            continue
        size = 2 ** (M - l)
        hv = 1 / np.sqrt(2.0 ** (-l))
        vals[i * size: i * size + size // 2] += c * hv
        vals[i * size + size // 2:(i + 1) * size] -= c * hv
    return vals


for (n, L) in [(2, 3), (3, 3)]:
    M = L * n + 2
    cells = np.arange(2 ** M)
    maxerr = 0.0
    pair = 0.0
    for k in range(1, n + 1):
        qidx = (cells >> (L * (n - k))) & 3
        fk = np.array([1, -1, 0, 0])[qidx].astype(float)
        gk = np.array([0, 0, 1, -1])[qidx].astype(float)
        c = haar_coeffs(fk, M)
        assert abs(c[(0, 0)]) < 1e-12
        cs = {}
        for (l, i), val in c.items():
            if l == 0:
                continue
            cs[(l, i ^ 1)] = cs.get((l, i ^ 1), 0.0) + val       # sibling: flip last bit
        Sf = haar_synth(cs, M)
        maxerr = max(maxerr, np.abs(Sf - gk).max())
        pair += (Sf * gk).sum() * 2.0 ** (-M)
    print("(C) n=%d L=%d: max|S f_k - g_k| = %.2e ; Lambda_S = %.6f (claimed n/2 = %.1f)" % (n, L, maxerr, pair, n / 2))
