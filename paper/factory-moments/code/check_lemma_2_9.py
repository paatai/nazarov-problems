# Evidence only (Section 6 of main.tex). (1) Lemma 2.9: for P in Pi_m the degree-n Bernstein coefficients at
# n = 4m^2 satisfy |c_k| <= 2||P|| and |c_k - P(k/n)| <= (4m^2/n)||P||; exact rational arithmetic.
# (2) An auxiliary hypergeometric tail bound, P(|2I-k|>R_n) <= 2 n^-2 with R_n = ceil(2 sqrt(n ln n)) and
# I ~ H_{2n,n}(k,.); it is not used in main.tex.
from fractions import Fraction as Fr
from math import comb, ceil, sqrt, log
import random

def cheb_monomial(m):
    # T_m(2x-1) in monomial basis (exact integers)
    # T_0=1, T_1=t, T_{k+1}=2tT_k - T_{k-1}, t=2x-1
    t = [-1, 2]
    def mul(a, b):
        r = [0]*(len(a)+len(b)-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                r[i+j] += x*y
        return r
    def add(a, b, s=1):
        n = max(len(a), len(b)); r = [0]*n
        for i in range(n):
            r[i] = (a[i] if i < len(a) else 0) + s*(b[i] if i < len(b) else 0)
        return r
    T0, T1 = [1], t
    if m == 0: return T0
    for _ in range(m-1):
        T0, T1 = T1, add(mul([2*c for c in t], T1), T0, -1)
    return T1

def bern_coeffs(a, n):
    return [sum(Fr(a[i]*comb(k, i), comb(n, i)) for i in range(len(a)) if i <= k) for k in range(n+1)]

def supnorm(a, grid=4000):
    best = 0.0
    for g in range(grid+1):
        x = g/grid; v = 0.0
        for c in reversed(a): v = v*x + c
        best = max(best, abs(v))
    return best

print("Lemma 2.9 check (Chebyshev T_m(2x-1), ||P||=1):")
for m in range(1, 13):
    a = cheb_monomial(m); n = 4*m*m
    c = bern_coeffs(a, n)
    mx = max(abs(float(x)) for x in c)
    dev = max(abs(float(c[k]) - sum(float(a[i])*(k/n)**i for i in range(len(a)))) for k in range(n+1))
    print(f"m={m:2d} n={n:4d} max|c_k|={mx:.4f} (bound 2)  max|c_k-P(k/n)|={dev:.4f} (bound {4*m*m/n:.2f})")

random.seed(1)
print("Lemma 2.9 check (random integer polynomials):")
worst = 0
for trial in range(40):
    m = random.randint(2, 9); a = [random.randint(-50, 50) for _ in range(m+1)]
    P = supnorm(a); n = 4*m*m
    c = bern_coeffs(a, n); r = max(abs(float(x)) for x in c)/P
    worst = max(worst, r)
print("worst ratio max|c_k|/||P|| at n=4m^2:", round(worst, 4))

print("Hypergeometric tail check:")
for l in range(2, 11):
    n = 2**l; R = ceil(2*sqrt(n*log(n))); worst = 0.0
    for k in range(2*n+1):
        tot = comb(2*n, n); bad = 0
        for i in range(max(0, k-n), min(k, n)+1):
            if abs(2*i-k) > R:
                bad += comb(k, i)*comb(2*n-k, n-i)
        worst = max(worst, bad/tot)
    print(f"n={n:5d} R={R:4d} max_k P(|2I-k|>R)={worst:.3e}  bound 2n^-2={2/n/n:.3e}")
