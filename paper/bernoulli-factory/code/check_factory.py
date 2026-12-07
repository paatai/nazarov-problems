"""End-to-end exact construction of the families of Theorem 1.1 for one smoothness r (evidence only).

f = a0 + c G_r, so f^(r) = c g has Zygmund constant at most M = 32c/5; alpha = q = r + 1; theta = 1.
Dyadic levels n = n0 2^l <= N:
    a(n,k) = lambda_{n,k}(f) - D phibar_n(k/n),   b(n,k) = lambda_{n,k}(f) + D phibar_n(k/n),
where phibar_n(k/n) = phi_n(k/n) for even alpha, and for odd alpha a rational upper bound of phi_n(k/n)
with error below 2^-200.  Other degrees: a = 0, b = 1 below n0, elevation inside the blocks [n', 2n');
then the rounding of Lemma 7.3 to dyadic coefficients (condition (ii')).
D is chosen from the data (1.25 times the largest ratio needed, rounded up), not from the constants of
the proof, and n0 is the smallest candidate for which condition (i) holds at the computed levels.
Verified exactly (integer or Fraction arithmetic, no floating point in any comparison):
  - the dyadic consistency g_m <=_{2m} g_{2m}, h_{2m} <=_{2m} h_m and (i) for the unrounded family;
  - (iii) at the test points for the unrounded family at the dyadic levels;
  - (i), (ii') and the consecutive consistency g_{n-1} <=_n g_n, h_n <=_n h_{n-1} for all n <= N and all k,
    and (iii) at the test points for all n <= N, for the rounded family.
Floats are used only for the printed ratios.
usage: python3 check_factory.py r [N] > check_factory_r{r}.txt   (r = 0, 1, 2; N = 1024 by default)
"""
import sys
import time
from fractions import Fraction as Fr
from math import comb, lcm, ceil

from bfexact import delta2, delta_float, lambdas, elevate_coeffs, G, M_G, phi_bounds

T0 = time.time()
r = int(sys.argv[1])
q = alpha = r + 1
A0, CC = {0: (Fr(1, 2), Fr(1)), 1: (Fr(1, 2), Fr(4)), 2: (Fr(7, 20), Fr(16))}[r]
M = CC * M_G
N = int(sys.argv[2]) if len(sys.argv) > 2 else 1024
THETA = 1
NOS = [16, 32, 64, 128]
XS = [Fr(0), Fr(1), Fr(1, 2), Fr(1, 3), Fr(2, 3), Fr(1, 7), Fr(3, 10), Fr(5, 16), Fr(1, 97), Fr(96, 97),
      Fr(1, 1024), Fr(1023, 1024), Fr(1, 65536)]
gamma = (2 ** (alpha / 2) - 1) / 2


def f(y):
    return A0 + CC * G(r, y)


def common(vals):
    L = 1
    for v in vals:
        L = lcm(L, v.denominator)
    return L, [v.numerator * (L // v.denominator) for v in vals]


def eval_bern(nums, L, x):
    """sum_k (nums[k]/L) p_{n,k}(x) as a Fraction."""
    n = len(nums) - 1
    s, t = x.numerator, x.denominator
    tot = sum(nums[k] * comb(n, k) * s ** k * (t - s) ** (n - k) for k in range(n + 1))
    return Fr(tot, L * t ** n)


fX = {x: f(x) for x in XS}
print(f"r = {r}, alpha = {alpha}, f = {A0} + {CC} G_{r}, f^(r) = {CC} g, M = {M} = {float(M):.2f}, theta = {THETA}, N = {N}")
print(f"min/max of f on the grid k/{N}: ", end="")
fg = [f(Fr(k, N)) for k in range(N + 1)]
print(f"{float(min(fg)):.4f} / {float(max(fg)):.4f}")

levels = []
n = NOS[0]
while n <= N:
    levels.append(n)
    n *= 2
lam = {n: lambdas(f, n, q) for n in levels}
phib = {n: [phi_bounds(n, k, alpha, THETA)[1] for k in range(n + 1)] for n in levels}
print(f"lambda_(n,k)(f) and phibar computed for n in {levels} ({time.time() - T0:.1f} s)", flush=True)

# ---------------------------------------------------------------------------------------------- dyadic statistics
print("\ndyadic levels (ratios printed as floats; Delta = Delta_n):")
print(" n    | max_k|lam-f(k/n)|sqrt(n) | max_X |f_n-f|/Delta^a | max_k|defect|/Delta^a | min_k incr/phi | D needed (iv) | D needed (iii)")
Dneed_iv, Dneed_iii, Elam, Ephi = {}, {}, {}, {}
for n in levels:
    cerr = max(abs(float(lam[n][k] - f(Fr(k, n)))) for k in range(n + 1)) * n ** 0.5
    L, nums = common(lam[n])
    Lp, nump = common(phib[n])
    aerr, need3 = 0.0, 0.0
    for x in XS:
        e = eval_bern(nums, L, x) - fX[x]
        aerr = max(aerr, abs(float(e)) / delta_float(n, x) ** alpha)
        need3 = max(need3, abs(float(e)) / float(eval_bern(nump, Lp, x)))
    Dneed_iii[n] = need3
    m = n // 2
    if m in lam:
        Elam[n] = elevate_coeffs(lam[m], n)
        Ephi[n] = elevate_coeffs(phib[m], n)
        bdef, binc, need = 0.0, 10.0, 0.0
        for k in range(n + 1):
            d = lam[n][k] - Elam[n][k]
            inc = Ephi[n][k] - phib[n][k]
            assert inc > 0
            bdef = max(bdef, abs(float(d)) / delta_float(n, Fr(k, n)) ** alpha)
            binc = min(binc, float(inc / phib[n][k]))
            need = max(need, float(abs(d) / inc))
        Dneed_iv[n] = need
        print(f" {n:4d} | {cerr:10.4f} | {aerr:10.4f} | {bdef:10.4f} | {binc:7.4f} | {need:9.4f} | {need3:9.4f}", flush=True)
    else:
        print(f" {n:4d} | {cerr:10.4f} | {aerr:10.4f} |     --     |   --    |    --     | {need3:9.4f}", flush=True)
print(f"(the barrier lemma guarantees min_k incr/phi >= gamma = {gamma:.4f} when theta >= theta_0)")

# ---------------------------------------------------------------------------------------------- choose n0 and D
chosen = None
for n0 in NOS:
    if n0 >= N:
        break
    need = max([Dneed_iv[n] for n in levels if n // 2 >= n0] + [Dneed_iii[n] for n in levels if n >= n0])
    D = Fr(ceil(1.25 * need * 100), 100)
    ok = all(lam[n][k] - D * phib[n][k] >= 0 and lam[n][k] + D * phib[n][k] <= 1
             for n in levels if n >= n0 for k in range(n + 1))
    print(f"candidate n0 = {n0}: largest needed D = {need:.4f}, D = {D} = {float(D):.2f}, condition (i) at levels >= n0: {ok}")
    if ok:
        chosen = (n0, D)
        break
assert chosen, "no admissible n0 among the candidates"
n0, D = chosen
dl = [n for n in levels if n >= n0]
print(f"chosen: n0 = {n0}, D = {D}; dyadic levels used: {dl}")

# ---------------------------------------------------------------------------------------------- exact checks, dyadic family
a = {n: [lam[n][k] - D * phib[n][k] for k in range(n + 1)] for n in dl}
b = {n: [lam[n][k] + D * phib[n][k] for k in range(n + 1)] for n in dl}
cnt = 0
for n in dl:
    for k in range(n + 1):
        assert 0 <= a[n][k] <= b[n][k] <= 1
        cnt += 1
    if n // 2 in a:
        for k in range(n + 1):
            Ea = Elam[n][k] - D * Ephi[n][k]
            Eb = Elam[n][k] + D * Ephi[n][k]
            assert a[n][k] >= Ea and b[n][k] <= Eb, ("dyadic consistency fails", n, k)
            cnt += 2
    La, na = common(a[n])
    Lb, nb = common(b[n])
    for x in XS:
        assert eval_bern(na, La, x) <= fX[x] <= eval_bern(nb, Lb, x), ("(iii) fails", n, x)
        cnt += 2
print(f"unrounded dyadic family: (i), dyadic consistency, (iii) at {len(XS)} test points: {cnt} exact inequalities passed")

# ---------------------------------------------------------------------------------------------- all degrees, rounded
pw = {}
for x in XS:
    s, t = x.numerator, x.denominator
    pw[x] = ([s ** k for k in range(N + 1)], [(t - s) ** k for k in range(N + 1)], t)


def elev1(U):
    n = len(U) - 1
    return [(U[k] if k <= n else 0) + (U[k - 1] if k >= 1 else 0) for k in range(n + 2)]


cnt_i = cnt_iv = cnt_iii = 0
gap_max_all, gap_max_top = 0.0, 0.0
gap_rows = []
show = sorted(set(dl + [n + 1 for n in dl] + [3 * n // 2 for n in dl] + [2 * n - 1 for n in dl]))
show = [n for n in show if n0 <= n <= N]
prevA = prevB = None
U = V = None
Lcur = None
for n in range(0, N + 1):
    if n < n0:
        At = [0] * (n + 1)
        Bt = [2 ** n * comb(n, k) for k in range(n + 1)]
    else:
        if n in a:
            Lcur = 1
            Acoef = [comb(n, k) * a[n][k] for k in range(n + 1)]
            Bcoef = [comb(n, k) * b[n][k] for k in range(n + 1)]
            Lcur, U = common(Acoef)
            LB, V = common(Bcoef)
            LU = Lcur
        else:
            U = elev1(U)
            V = elev1(V)
        At = [(U[k] << n) // LU for k in range(n + 1)]
        Bt = [-((-(V[k] << n)) // LB) for k in range(n + 1)]
    for k in range(n + 1):
        assert 0 <= At[k] <= Bt[k] <= (comb(n, k) << n), ("(i) fails", n, k)
        cnt_i += 1
    if prevA is not None:
        for k in range(n + 1):
            pa = (prevA[k] if k < n else 0) + (prevA[k - 1] if k >= 1 else 0)
            pb = (prevB[k] if k < n else 0) + (prevB[k - 1] if k >= 1 else 0)
            assert At[k] >= 2 * pa, ("(iv) fails for g", n, k)
            assert Bt[k] <= 2 * pb, ("(iv) fails for h", n, k)
            cnt_iv += 2
    row = []
    for x in XS:
        ps, pt, t = pw[x]
        Sg = sum(At[k] * ps[k] * pt[n - k] for k in range(n + 1))
        Sh = sum(Bt[k] * ps[k] * pt[n - k] for k in range(n + 1))
        den = (t ** n) << n
        fx = fX[x]
        assert Sg * fx.denominator <= fx.numerator * den <= Sh * fx.denominator, ("(iii) fails (rounded)", n, x)
        cnt_iii += 2
        if n >= n0:
            gr = float(Fr(Sh - Sg, den)) / delta_float(n, x) ** alpha
            gap_max_all = max(gap_max_all, gr)
            if n >= N // 2:
                gap_max_top = max(gap_max_top, gr)
            row.append(gr)
    if n in show:
        gap_rows.append((n, max(row)))
    prevA, prevB = At, Bt
print(f"rounded family, all degrees n <= {N}: (i) and (ii') {cnt_i} coefficient checks; consecutive consistency "
      f"{cnt_iv} exact inequalities; (iii) at {len(XS)} test points {cnt_iii} exact inequalities: all passed")
print(f"max over test points of (h_n - g_n)/Delta_n^alpha, rounded family (first column n):")
for n, g in gap_rows:
    print(f"  {n:4d}  {g:9.4f}")
print(f"max over n0 <= n <= N: {gap_max_all:.4f};  over N/2 <= n <= N: {gap_max_top:.4f}")
print(f"total time {time.time() - T0:.1f} s")
