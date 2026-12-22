"""Numerical evidence for item (C).

phi(z)=sum_{j!=k} z^(n_j+n_k)/(j-k) E_jk,  nu = phi'^* phi' dv,  dv = 2 log(1/|z|) dA,  int |z^(q-1)|^2 dv = 1/q^2.

Exact constants through Fourier modes.
* nu:     for a fixed integer m the unknowns b_k = fhat_k(m-n_k), n_k<=m, give the matrix
          [ (1/(j-k)) (n_j+n_k)/(n_j+m) ]_{j,k}.   Its norm is largest at m=n_i (row contraction).
* conj nu: for a fixed integer m the unknowns b_k = conj fhat_k(n_k-m), n_k>=m, give the Gram matrix
          sum_j a_jk a_jk' (n_j+n_k)(n_j+n_k')/(n_j+n_k+n_k'-m)^2 .
"""
import numpy as np
from math import pi, log

rng = np.random.default_rng(7)


def n(j):
    return 4.0 * 16.0 ** (np.asarray(j, dtype=float) - 1)


def H(m):
    return float(sum(1.0 / s for s in range(1, m + 1)))


def a(d):
    J, K = np.meshgrid(np.arange(1, d + 1), np.arange(1, d + 1), indexing="ij")
    with np.errstate(divide="ignore"):
        A = 1.0 / (J - K)
    A[J == K] = 0.0
    return A


print("== C1. norm of (1/(j-k))_{j!=k} (bound: pi =", pi, ")")
for d in (2, 5, 20, 100, 400):
    print(f"   d={d:4d}: {np.linalg.norm(a(d), 2):.6f}")

print("\n== C2. size of the j-th coordinate on the annulus |z|=1-t/n_j, 1<=t<=2 (d=20)")
d = 20
t = np.linspace(1, 2, 2001)
mn, mx, future, factor, partial = np.inf, 0.0, 0.0, np.inf, np.inf
for j in range(2, d + 1):
    lz = np.log1p(-t / n(j))
    s_all = np.zeros_like(t)
    s_past = np.zeros_like(t)
    s_fut = np.zeros_like(t)
    for k in range(1, d + 1):
        if k == j:
            continue
        term = (n(j) + n(k)) / (j - k) * np.exp(2 * n(k) * lz)
        s_all += term
        if k < j:
            s_past += term
            assert np.all(term >= 0.75 * n(j) / (j - k) * (1 - 1e-12))
            assert np.all(term >= n(j) / (j - k) * (1 - 4 * n(k) / n(j)) * (1 - 1e-12))
        else:
            s_fut += np.abs(term)
            assert np.all(np.abs(term) <= 2 * n(k) * np.exp(-2 * n(k) / n(j)) * (1 + 1e-9) + 1e-300)
    pre = np.exp((n(j) - 1) * lz)
    r = pre * np.abs(s_all) / (n(j) * H(j - 1))
    mn, mx = min(mn, r.min()), max(mx, r.max())
    future = max(future, (s_fut / n(j)).max())
    factor = min(factor, pre.min())
    partial = min(partial, (s_past / (n(j) * H(j - 1))).min())
print("   min of |coordinate| d^(1/2)/(n_j H_{j-1}) =", mn, " max =", mx)
print("   min of (terms k<j)/(n_j H_{j-1}) =", partial, " (claimed >= 0.75)")
print("   max of (sum of moduli k>j)/n_j   =", future, " (claimed <= 0.01)")
print("   min of |z|^(n_j-1) =", factor, ";  (1-2/64)^64 =", (1 - 2 / 64) ** 64, " (>= 1/8)")

print("\n== C3. v-measure of the annulus times n_j^2 (claimed >= 2)")


def vmeas(N):
    # int_{r1}^{r2} 4 r log(1/r) dr with r=exp(-x): 4 int x exp(-2x) dx = [ -(2x+1) exp(-2x) ]
    x1, x2 = -np.log1p(-1.0 / N), -np.log1p(-2.0 / N)
    x, w = np.polynomial.legendre.leggauss(30)
    X = (x1 + x2) / 2 + (x2 - x1) / 2 * x
    return np.sum(w * (x2 - x1) / 2 * 4 * X * np.exp(-2 * X))


print("  ", [round(float(vmeas(n(j)) * n(j) ** 2), 5) for j in range(2, 9)])

print("\n== C4. exact C(nu) (bound 4 pi^2 =", 4 * pi ** 2, ") and C(conj nu)")
print("   d | C(nu) | also at random m | C(conj nu) mode m=0 | value at f0 | value/log^2 d | paper's lower bound value")
for d in (2, 3, 5, 10, 20, 40, 80):
    A = a(d)
    J = n(np.arange(1, d + 1))
    up = 0.0
    for i in range(1, d + 1):
        m = n(i)
        X = A[:, :i] * (J[:, None] + J[None, :i]) / (J[:, None] + m)
        up = max(up, np.linalg.norm(X, 2) ** 2)
    rnd = 0.0
    for _ in range(40):
        i = rng.integers(1, d + 1)
        hi = n(i + 1) if i < d else 100 * n(d)
        m = np.exp(rng.uniform(np.log(n(i)), np.log(hi)))
        X = A[:, :i] * (J[:, None] + J[None, :i]) / (J[:, None] + m)
        rnd = max(rnd, np.linalg.norm(X, 2) ** 2)
    G = np.zeros((d, d))
    for j in range(d):
        v = A[j] * (J[j] + J)
        G += np.outer(v, v) / (J[j] + J[:, None] + J[None, :]) ** 2
    f0 = np.ones(d) / np.sqrt(d)
    val = f0 @ G @ f0
    low = 2 * (0.13 * 0.74) ** 2 / d * sum(H(j - 1) ** 2 for j in range(2, d + 1))
    print(f"  {d:3d} | {up:8.4f} | {rnd:8.4f} | {np.linalg.eigvalsh(G)[-1]:8.4f} | {val:8.4f} | {val / log(d) ** 2:7.4f} | {low:7.4f}")

print("\n== C5. brute force on a grid with small exponents: int(d conj(nu) f,f) = int |phi' conj f|^2 dv, and the mode formulas")
nn = np.array([1, 3, 8])
d = 3
A = a(d)
deg = 12
fh = rng.normal(size=(d, deg + 1)) + 1j * rng.normal(size=(d, deg + 1))
x, w = np.polynomial.legendre.leggauss(200)
r = (x + 1) / 2
wr = w / 2 * 2 * r * 2 * np.log(1 / r)
Nth = 128
th = np.exp(2j * pi * np.arange(Nth) / Nth)
I1 = I2 = I3 = I4 = 0.0
for rr, ww in zip(r, wr):
    z = rr * th
    f = np.array([np.polyval(fh[k][::-1], z) for k in range(d)])
    dphi = np.array([[A[j, k] * (nn[j] + nn[k]) * z ** (nn[j] + nn[k] - 1) if j != k else 0 * z for k in range(d)] for j in range(d)])
    dens = np.einsum("jat,jbt->abt", np.conj(dphi), dphi)               # phi'^* phi'
    I1 += ww * np.mean(np.real(np.einsum("at,abt,bt->t", np.conj(f), np.conj(dens), f)))   # (d conj(nu) f,f)
    I2 += ww * np.mean(np.sum(np.abs(np.einsum("jkt,kt->jt", dphi, np.conj(f))) ** 2, axis=0))
    I3 += ww * np.mean(np.real(np.einsum("at,abt,bt->t", np.conj(f), dens, f)))            # (d nu f,f)
    I4 += ww * np.mean(np.sum(np.abs(np.einsum("jkt,kt->jt", dphi, f)) ** 2, axis=0))
m1 = m2 = 0.0
for m in range(-deg - 20, nn.max() + 1):
    b = np.array([np.conj(fh[k, nn[k] - m]) if 0 <= nn[k] - m <= deg else 0 for k in range(d)])
    if np.any(b != 0):
        for j in range(d):
            v = A[j] * (nn[j] + nn)
            for k in range(d):
                for kk in range(d):
                    if b[k] != 0 and b[kk] != 0:
                        m1 += np.real(v[k] * v[kk] * b[k] * np.conj(b[kk])) * 4.0 / (2 * nn[j] + 2 * nn[k] + 2 * nn[kk] - 2 * m) ** 2
for m in range(0, deg + nn.max() + 1):
    b = np.array([fh[k, m - nn[k]] if 0 <= m - nn[k] <= deg else 0 for k in range(d)])
    X = A * (nn[:, None] + nn[None, :]) / (nn[:, None] + m)
    m2 += np.sum(np.abs(X @ b) ** 2)
print(f"   conj nu: density {I1:.8f}, |phi' conj f|^2 {I2:.8f}, modes {m1:.8f}")
print(f"   nu     : density {I3:.8f}, |phi' f|^2      {I4:.8f}, modes {m2:.8f};  ||f||^2 4 pi^2 = {4 * pi ** 2 * np.sum(np.abs(fh) ** 2):.4f}")

print("\n== C6. the route of [Ry1]: Schur product of Hilbert's matrix at the exponents n_j with ((1+m)/(1+m+n))^alpha, alpha=1")
for d in (2, 5, 10, 20, 40, 80):
    J = n(np.arange(1, d + 1))
    B = (1 + J[:, None]) / (1 + J[:, None] + J[None, :])
    print(f"   d={d:3d}: norm of A = {np.linalg.norm(a(d), 2):.4f}, norm of S_B(A) = {np.linalg.norm(a(d) * B, 2):.4f}, S_B/log d = {np.linalg.norm(a(d) * B, 2) / log(d):.4f}")
