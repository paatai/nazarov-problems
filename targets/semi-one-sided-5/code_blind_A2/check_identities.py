# Curated by Paata Ivanisvili
# Sanity checks of Statements 1-6 (the proofs do not use them). Exact rational arithmetic for 1 and 5, high precision balls for 2, 3, 4, 6.
import random
from fractions import Fraction as Fr
from math import comb, factorial
from flint import arb, acb
from cost_tools import *

# ---------- polynomials in one variable with Fraction coefficients (lists, low degree first)
def padd(p, q, s=1):
    n = max(len(p), len(q)); return [(p[i] if i < len(p) else 0) + s * (q[i] if i < len(q) else 0) for i in range(n)]
def pmul(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q): r[i + j] += a * b
    return r
def trim(p):
    while p and p[-1] == 0: p = p[:-1]
    return p
def lag(q, al):                                             # L_q^(al)(x) = sum_j binom(q+al,q-j)(-x)^j/j!
    def gb(n, k):                                           # generalized binomial n(n-1).../k!, n integer
        r = Fr(1)
        for i in range(k): r = r * (n - i) / (i + 1)
        return r
    return [gb(q + al, q - j) * (-1) ** j / Fr(factorial(j)) for j in range(q + 1)]
N = 12
# exp(c*x*z/(1-z)) as power series in z with polynomial coefficients in x: k f_k = c x sum_{q} q f_{k-q}
def expser(c, n):
    f = [[Fr(1)]]
    for k in range(1, n + 1):
        s = [Fr(0)]
        for q in range(1, k + 1): s = padd(s, [Fr(q) * a for a in f[k - q]])
        f.append([Fr(0)] + [Fr(c) * a / k for a in s])
    return f
E = expser(2, N)                                            # E_q as polynomial in M
sub = lambda p, c: [a * Fr(c) ** i for i, a in enumerate(p)]
ok1 = all(trim(E[q]) == trim(sub(lag(q, -1), -2)) for q in range(N + 1))
S = [Fr(0)]; ok2 = True
for q in range(N + 1):
    S = padd(S, E[q]); ok2 &= trim(S) == trim(sub(lag(q, 0), -2))
print("Statement 1, q, n <= 12, exact:", ok1, ok2)
# Statement 5: Gram matrix as polynomials in a, exact
d = expser(-1, N)
def gramC(k, l):
    r = [Fr(0)]
    for i in range(min(k, l) + 1): r = padd(r, pmul(d[k - i], d[l - i]))
    return trim(r)
def shiftint(p):                                            # int_0^inf p(a+t) e^{-t} dt as polynomial in a
    r = [Fr(0)] * len(p)
    for n, c in enumerate(p):
        for j in range(n + 1): r[n - j] += c * comb(n, j) * factorial(j)
    return trim(r)
ok3 = all(gramC(k, l) == shiftint(pmul(lag(k, 0), lag(l, 0))) for k in range(N + 1) for l in range(k + 1))
ok4 = True
for k in range(N + 1):
    s = [Fr(0)]
    for q in range(k + 1): s = padd(s, d[q])
    ok4 &= trim(s) == trim(lag(k, 0))
print("Statement 5, (6.1) and C_k(1) = L_k(a), k, l <= 12, exact:", ok3, ok4)

# ---------- Statements 2, 3, 6 for random measures and sets, central differences in high precision
random.seed(1)
def rnd_measure(n):
    w = [str(round(random.uniform(0.05, 1), 4)) for _ in range(n)]; x = [str(round(random.random(), 4)) for _ in range(n)]
    return atoms(w, x)
def minnorm(p, z, M, K):                                    # independent: solve the normal equations Gamma c = e_0, cost^2 = c_0
    from flint import acb_mat
    ks = [0] + list(K); kmax = ks[-1]; dl = delta_coeffs(moments(p, z, kmax), M, kmax)
    C = [[dl[k - i].conjugate() if i <= k else acb(0) for i in range(kmax + 1)] for k in ks]
    Gm = acb_mat([[inner(C[j], C[i]) for j in range(len(ks))] for i in range(len(ks))])
    rhs = acb_mat([[1 if i == 0 else 0] for i in range(len(ks))])
    return Gm.solve(rhs)[0, 0]
hstep = arb(2) ** -60
worst2 = worst3 = worst7 = 0.0; bad4 = 0; used4 = 0
for trial in range(12):
    p, z = rnd_measure(random.randint(1, 5)); n = random.randint(1, 4)
    K = sorted(random.sample(range(1, 11), n)); M = arb(str(round(random.uniform(0.05, 3), 3)))
    f0, fp, fm = family(p, z, M, K), family(p, z, M + hstep, K), family(p, z, M - hstep, K)
    es, al, v, res = f0
    worst2 = max(worst2, float(abs(sum((abs2(a) for a in al), arb(0)) - minnorm(p, z, M, K)).upper()))
    vals = [[ev(e, zj) for zj in z] for e in es]
    G = [[sum((pj * vals[i][j].conjugate() * vals[m][j] for j, pj in enumerate(p)), acb(0)) for m in range(n + 1)] for i in range(n + 1)]
    for i in range(n + 1):
        num = (fp[1][i] - fm[1][i]) / (2 * hstep)
        rhs = (G[i][i] - 1) * al[i] + 2 * sum((G[i][m] * al[m] for m in range(i)), acb(0))
        worst3 = max(worst3, float(abs(num - rhs).upper()))
    c = lambda f: inner(f[2], f[2]).real
    J = sum((pj * abs2(ev(v, zj)) for pj, zj in zip(p, z)), arb(0))
    worst7 = max(worst7, float(abs((c(fp) - c(fm)) / (2 * hstep) - 2 * J + 2 * c(f0)).upper()))
    # Statement 4 on a grid of masses
    grid = [M * t / 40 for t in range(1, 41)]
    fam = [family(p, z, t, K) for t in grid]
    hyp = all(sum((pj * abs2(ev(f[0][i], zj)) for pj, zj in zip(p, z)), arb(0)).mid() <= 1 for f in fam for i in range(1, n + 1))
    if hyp:
        used4 += 1; EE = E_coeffs(M, n)
        bad4 += any(abs(al[i]).mid() > EE[i].real.mid() for i in range(n + 1))
print(f"Statement 2: max |sum|alpha_i|^2 - cost^2| = {worst2:.1e}")
print(f"Statement 3: max |difference quotient - right side| = {worst3:.1e}")
print(f"(7.1): max |c' - 2J + 2c| = {worst7:.1e}")
print(f"Statement 4: hypothesis satisfied on the grid in {used4} of 12 random cases, violations of the conclusion: {bad4}")
