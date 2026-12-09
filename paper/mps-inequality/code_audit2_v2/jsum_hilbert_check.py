"""Paper audit 2 (version 2): Lemma 6.6, the two ranges of the J-sum in the proof of Proposition 6.7(c),
and the discrete Hilbert double sum in the proof of Proposition 6.7(d).

J(K, d) = int_0^1 r^K dr/(1 - r + d) is computed exactly (up to rounding) by the backward recurrence
J_{K-1} = (J_K + 1/K)/(1 + d), started from an mpmath quadrature at the top index; this is a different
method from the quadratures of the project's scripts.
Usage: nice -n 10 timeout 600 python3 jsum_hilbert_check.py > jsum_hilbert_check.txt
"""
import math
import numpy as np
import mpmath as mp

mp.mp.dps = 30


def J_quad(K, d):
    pts = sorted({0.0, 1.0, max(0.0, 1 - 10.0 / (K + 1)), max(0.0, 1 - 1.0 / (K + 1)), max(0.0, 1 - d)})
    return mp.quad(lambda r: r ** K / (1 - r + d), pts)


def J_table(Kmax, d):
    """J(K, d) for K = 0..Kmax by backward recurrence from an accurate top value."""
    c = 1.0 + d
    out = np.empty(Kmax + 1)
    out[Kmax] = float(J_quad(Kmax, d))
    for K in range(Kmax, 0, -1):
        out[K - 1] = (out[K] + 1.0 / K) / c
    return out


# ---------------- Lemma 6.6 on a grid ----------------
print("(1) Lemma 6.6: J(K,d) <= min{1/((K+1)d), log(1+1/((K+1)d)) + 0.56}; recurrence vs quadrature")
worst, worst_at, maxdev = 1e9, None, 0.0
for d in [10.0 ** e for e in np.arange(-8, 1.01, 0.5)]:
    tab = J_table(20000, d)
    for K in (0, 1, 2, 3, 5, 10, 30, 100, 300, 1000, 3000, 10000, 20000):
        J = tab[K]
        if K in (0, 10, 1000, 20000):
            maxdev = max(maxdev, abs(J - float(J_quad(K, d))) / J)
        x = 1.0 / ((K + 1) * d)
        b = min(x, math.log1p(x) + 0.56)
        if b - J < worst:
            worst, worst_at = b - J, (K, d, J, b)
print(f"  min(bound - J) = {worst:.3e} at (K, d, J, bound) = {worst_at}")
print(f"  max relative deviation recurrence/quadrature at spot checks = {maxdev:.1e}")

# ---------------- J-sum of Proposition 6.7(c), both ranges ----------------
print("\n(2) J-sum of Prop. 6.7(c): S = sum_i J(m-i, delta_{j(i)})/(l+i), delta_j = eps^2 2^-j, 2^{j(i)} <= l+i < 2^{j(i)+1}")
print("    first range i <= (m+1)/2 must be <= eps^-2; second range must be <= 2 log(1/eps) + 2.47")
ok_all = True
for eps in (0.05, 0.1201, 0.122, 0.25, 0.5, 1.0):
    worst1 = worst2 = 0.0
    for l in (0, 1, 2, 7, 100, 1000, 10 ** 5):
        mmax = 4096
        js = {}
        for i in range(1, mmax + 1):
            j = (l + i).bit_length() - 1
            js.setdefault(j, None)
        tabs = {j: J_table(mmax, eps ** 2 * 2.0 ** (-j)) for j in js}
        for m in (1, 2, 3, 4, 5, 7, 8, 15, 16, 17, 31, 64, 100, 255, 256, 511, 1000, 2047, 4096):
            s1 = s2 = 0.0
            for i in range(1, m + 1):
                j = (l + i).bit_length() - 1
                t = tabs[j][m - i] / (l + i)
                if i <= (m + 1) / 2:
                    s1 += t
                else:
                    s2 += t
            r1 = s1 * eps ** 2
            r2 = s2 / (2 * math.log(1 / eps) + 2.47)
            worst1, worst2 = max(worst1, r1), max(worst2, r2)
            ok_all &= (r1 <= 1) and (r2 <= 1)
    print(f"  eps={eps:6.4f}: max first-range/eps^-2 = {worst1:.4f};  max second-range/(2log(1/eps)+2.47) = {worst2:.4f}")
print("  all ranges within their bounds:", ok_all)

print("\n(3) (2/m) sum_{k<=m/2} log(1+m/k) <= 2 int_0^{1/2} log(1+1/y) dy = 1.90954 (used with 0.955)")
worst = max((2.0 / m) * float(np.sum(np.log1p(m / np.arange(1, m // 2 + 1)))) for m in range(1, 20001))
print(f"  max over m <= 20000: {worst:.6f}")

# ---------------- Hilbert double sum of Proposition 6.7(d) ----------------
print("\n(4) (1/pi) sum_{k=1}^l sum_{i>=1} 1/((l+i)(i+k-1)) = (1/pi) sum_{j=1}^l (H_l - H_{l-j})/j  vs  (H_l/l + pi^2/6)/pi")
Lmax = 10 ** 6
Hn = np.concatenate(([0.0], np.cumsum(1.0 / np.arange(1, Lmax + 1))))
worst_gap, viol = 1e9, 0
for l in list(range(1, 3001)) + [10 ** 4, 10 ** 5, 10 ** 6]:
    jj = np.arange(1, l + 1)
    val = np.sum((Hn[l] - Hn[l - jj]) / jj) / math.pi
    bnd = (Hn[l] / l + math.pi ** 2 / 6) / math.pi
    worst_gap = min(worst_gap, bnd - val)
    viol += val > bnd
    if l in (1, 10, 100, 500, 1000, 10 ** 4, 10 ** 5, 10 ** 6):
        print(f"  l={l:8d}: exact double sum/pi = {val:.6f}   bound = {bnd:.6f}")
print(f"  violations for l <= 3000 and l = 1e4, 1e5, 1e6: {viol};  min(bound - value) = {worst_gap:.2e}")
l = 10 ** 4
v = mp.fsum([(mp.harmonic(l) - mp.harmonic(l - j)) / j for j in range(1, l + 1)]) / mp.pi
print(f"  l=10^4 in mpmath: {mp.nstr(v, 10)}  (paper: 'at least 0.5234', bound 0.5239)")
# spot check of the closed form against the literal double sum for small l
for l in (1, 3, 8):
    lit = mp.fsum([mp.nsum(lambda i: 1 / ((l + i) * (i + k - 1)), [1, mp.inf]) for k in range(1, l + 1)]) / mp.pi
    cf = mp.fsum([(mp.harmonic(l) - mp.harmonic(l - j)) / j for j in range(1, l + 1)]) / mp.pi
    print(f"  closed form check l={l}: literal {mp.nstr(lit, 12)}  closed {mp.nstr(cf, 12)}")
