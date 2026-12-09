"""Paper auditor 2, version 2: independent numerical spot checks of Section 8 of main.tex.

Evidence only; written independently of code/. Run:  nice -n 10 timeout 600 python3 -B audit2_v2_checks.py
Labels refer to the numbering of the 22-page version 2 (Cor 8.6, Prop 8.8, Prop 8.10, Prop 8.12, Prop 8.13).
"""
import math
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

from fractions import Fraction as Fr

import mpmath as mp
import numpy as np

W = 1


def hdr(s):
    print("\n# " + s)


def max_gap_circle(x):
    """Largest gap of a finite subset of R/Z (x in [0,1))."""
    x = np.sort(np.mod(x, 1.0))
    gaps = np.diff(x)
    return max(gaps.max() if gaps.size else 0.0, 1.0 - x[-1] + x[0])


def sumset_mod1(fracs, A):
    """{sum_j m_j f_j mod 1 : |m_j| <= A} as float64 array, fracs = frac(k_j/c) (j in the truncation)."""
    pts = np.zeros(1)
    digits = np.arange(-A, A + 1, dtype=float)
    for f in fracs:
        pts = np.mod((pts[:, None] + digits[None, :] * f).ravel(), 1.0)
    return pts


# ---------------------------------------------------------------- A. (S1), (S2) and closed forms
hdr("A. (S1)/(S2) for k_j = W theta^j, A_j = A (Cor 8.6(i)); exact rationals, J <= 200")
for theta, A in [(Fr(11, 2), 1), (Fr(21, 4), 1), (Fr(19, 2), 2), (Fr(27, 2), 3), (Fr(41, 4), 2)]:
    assert theta > 4 * A + 1
    r, ok_closed, ok_chain, margins = Fr(0), True, True, []
    for J in range(1, 201):
        kJ = W * theta**J
        m = (kJ - 4 * (r + W)) / kJ
        closed = 1 - Fr(4 * A) / (theta - 1) + 4 * theta ** (-J) * ((A - 1) * theta + 1) / (theta - 1)
        ok_closed &= (m == closed)
        # chain in the proof of Cor 8.6(i): 4 r_J <= W(theta^J - theta), 4(r_J+W) <= W theta^J - W(theta-4) < k_J
        ok_chain &= (4 * r <= W * (theta**J - theta)) and (4 * (r + W) <= W * theta**J - W * (theta - 4) < kJ)
        margins.append(m)
        r += A * kJ
    C200 = Fr(2 * A + 1) ** 199
    print(f"theta={theta} A={A}: margin closed form exact: {ok_closed}; proof chain holds: {ok_chain}; "
          f"min_J margin = {float(min(margins)):.6f} > inf = 1-4A/(theta-1) = {float(1 - Fr(4 * A) / (theta - 1)):.6f}; "
          f"C_200/k_200 = {float(C200 / theta**200):.3e}")
th = Fr(11, 2)
r, ok72, okP75 = Fr(0), True, True
for J in range(1, 101):
    kJ = th**J
    ok72 &= ((r + 1) / kJ == (1 - th ** (-J)) / (th - 1))
    q = kJ / (r + 1)
    okP75 &= (q == th**J * (th - 1) / (th**J - 1)) and (th - 1 < q <= th)
    r += kJ
print(f"Remark 8.7(2) (r_J+W)/k_J = (1-theta^-J)/(theta-1), theta=11/2, J<=100: {ok72}")
print(f"after Cor 8.11: k_J/(r_J+W) = theta^J(theta-1)/(theta^J-1) in (theta-1, theta], J<=100: {okP75} "
      f"(so k_J >= 32(r_J+W) for all J iff theta-1 >= 32)")
ok71 = all((11**(j - 1) - 1) % 2 == 0 and Fr(11, 2**j) == Fr(11**j, 2**j) - Fr(11**(j - 1) - 1, 2) * Fr(11, 2**(j - 1))
           and Fr(11**j, 2**j) == 11**(j - 1) * Fr(11, 2**j) for j in range(2, 61))
print(f"Remark 8.7(1): 11W/2^j = k_j - ((11^(j-1)-1)/2)(11W/2^(j-1)), integer coefficient, j=2..60: {ok71}")

# ---------------------------------------------------------------- B. Pisot ratio (Prop 8.10(a))
hdr("B. Pisot ratio theta = (5+sqrt29)/2, A = 1, c = W theta (Prop 8.10(a))")
mp.mp.dps = 120
tp = (5 + mp.sqrt(29)) / 2
tq = (5 - mp.sqrt(29)) / 2
L = [mp.mpf(2), mp.mpf(5)]
for n in range(2, 80):
    L.append(5 * L[-1] + L[-2])
err = max(abs(tp**n + tq**n - L[n]) for n in range(80))
mp.mp.dps = 60
tp = (5 + mp.sqrt(29)) / 2
print(f"theta^2-5theta-1 = {mp.nstr(tp**2 - 5 * tp - 1, 3)}; theta*theta' = {mp.nstr(tp * tq, 10)}; "
      f"max_n<80 |theta^n+theta'^n - L_n| = {mp.nstr(err, 3)}")
bound = 1 / (tp - 1) + 1 / tp
print(f"1/(theta-1) = {mp.nstr(1 / (tp - 1), 12)}, 1/theta = {mp.nstr(1 / tp, 12)}, sum = {mp.nstr(bound, 12)}; "
      f"1 - 2*sum = {mp.nstr(1 - 2 * bound, 10)} (paper: 0.43109..., 'more than 13%')")
# three pieces of the limit Cantor set (centres -1/theta, 0, 1/theta, half-width 1/(theta(theta-1))): gaps vs smear 2/theta
gap = 1 / tp - 2 / (tp * (tp - 1))
print(f"gap between the three first-level pieces of the closure = {mp.nstr(gap, 8)} < 2/theta = {mp.nstr(2 / tp, 8)}: "
      f"{gap < 2 / tp}  (so the covered part of each period is one arc)")
for Jt in (10, 13, 15):
    fr = [float(mp.frac(tp ** (j - 1))) for j in range(1, Jt)]
    pts = sumset_mod1(fr, 1)
    d = np.minimum(pts, 1 - pts)
    # union of arcs [x - 1/theta, x + 1/theta] on R/Z
    h = float(1 / tp)
    xs = np.sort(pts)
    gaps = np.append(np.diff(xs), 1 - xs[-1] + xs[0])
    uncovered = np.clip(gaps - 2 * h, 0, None).sum()
    print(f"Lambda_<{Jt} ({pts.size} points): max ||lambda/c|| = {d.max():.9f}; uncovered fraction of "
          f"Lambda_<{Jt}+[-W,W]+cZ = {uncovered:.6f}; #uncovered arcs = {(gaps > 2 * h).sum()}")
del pts, d, xs, gaps

# ---------------------------------------------------------------- C. coverage for theta = 11/2 (Cor 8.6(ii))
hdr("C. Lambda_<J + [-W,W] + cZ = R for theta = 11/2, A = 1 (truncations), independent implementation")
for c in [Fr(5, 2), Fr(3), Fr(13, 3), Fr(7), Fr(100), Fr(1000), mp.pi, 10 * mp.sqrt(2), 100 * mp.e]:
    first = None
    for Jt in range(2, 15):
        fr = []
        for j in range(1, Jt):
            q = th**j / c if isinstance(c, Fr) else (mp.mpf(11) / 2) ** j / c
            fr.append(float(q - math.floor(q)) if isinstance(c, Fr) else float(mp.frac(q)))
        g = max_gap_circle(sumset_mod1(fr, 1))
        if g <= 2 * W / float(c):
            first = (Jt, g)
            break
    cs = str(c) if isinstance(c, Fr) else mp.nstr(c, 8)
    print(f"c = {cs}: " + (f"covered by Lambda_<{first[0]} (max gap {first[1]:.4e} <= 2W/c = {2 * W / float(c):.4e})"
                           if first else "not covered by Lambda_<15"))

# ---------------------------------------------------------------- D. kappa_A (Cor 8.6(iii))
hdr("D. kappa_A = min_x (1-|D_A(x)|/(2A+1))/||x||^2 and 2A+1-D_A(x) >= 16||x||^2 (grid, x in (0,1/2])")
x = np.linspace(1e-6, 0.5, 2_000_001)
for A in range(1, 7):
    DA = 1 + 2 * sum(np.cos(2 * np.pi * m * x) for m in range(1, A + 1))
    kap = ((1 - np.abs(DA) / (2 * A + 1)) / x**2)
    print(f"A={A}: kappa_A ~ {kap.min():.6f} at x = {x[kap.argmin()]:.4f}; min (2A+1-D_A-16x^2) = "
          f"{(2 * A + 1 - DA - 16 * x**2).min():.3e}")

# ---------------------------------------------------------------- E. equidistribution products
hdr("E. |C_J^-1 sum_{Lambda_<J} e(h lambda/c)| = prod_j |D_1(h k_j/c)|/3 (Cor 8.6(iii) / Pisot dichotomy)")
for name, ratio, c in [("11/2", mp.mpf(11) / 2, mp.mpf(3)), ("11/2", mp.mpf(11) / 2, mp.mpf(11) / 2),
                       ("Pisot", tp, tp)]:
    for hh in (1, 2):
        prod, vals = mp.mpf(1), []
        for j in range(1, 61):
            prod *= abs(1 + 2 * mp.cos(2 * mp.pi * hh * ratio**j / c)) / 3
            if j in (10, 20, 40, 60):
                vals.append(mp.nstr(prod, 4))
        print(f"theta={name}, c={mp.nstr(c, 6)}, h={hh}: product at J=10,20,40,60: {vals}")

# ---------------------------------------------------------------- F. non-concentration (Prop 8.8)
hdr("F. P(||rho m|| < c_*) <= 1/2, c_* = 1/(4D(kappa+2)) (Prop 8.8), exact interval computation, |m| <= 400")


def prob_close(a, kap, m, cst, dens):
    """P(||rho m|| < cst) for rho with density dens(.) on [a, a+kap] (piecewise linear => Simpson exact)."""
    tot = 0.0
    lo, hi = sorted((a * m, (a + kap) * m))
    for n in range(math.floor(lo - cst), math.ceil(hi + cst) + 1):
        u, v = (n - cst) / m, (n + cst) / m
        u, v = max(min(u, v), a), min(max(u, v), a + kap)
        if v > u:
            kink = a + kap / 2
            for p, q in ([(u, kink), (kink, v)] if u < kink < v else [(u, v)]):
                tot += (q - p) / 6 * (dens(p) + 4 * dens((p + q) / 2) + dens(q))
    return tot


for a, kap in [(6.0, 1.0), (6.0, 0.01), (5.5, 3.0), (101.0, 0.5)]:
    for law in ("uniform", "triangular"):
        if law == "uniform":
            D = 1 / kap
            dens = lambda t, a=a, kap=kap: 1 / kap
        else:
            D = 2 / kap
            dens = lambda t, a=a, kap=kap: (2 / kap) * (1 - abs(2 * (t - a) / kap - 1))
        cst = 1 / (4 * D * (kap + 2))
        ps = [prob_close(a, kap, m, cst, dens) for m in list(range(1, 401)) + list(range(-400, 0))]
        print(f"a={a}, kappa={kap}, {law} (D={D:g}, c_*={cst:.4e}): max_m P = {max(ps):.4f} (<= 1/2: {max(ps) <= 0.5})")

# ---------------------------------------------------------------- G. Prop 8.10(c) nested intervals
hdr("G. Prop 8.10(c) on a test skeleton: k_j = exp(j^2/2)(1+1/(j+1)), A_j = 1 + (j mod 3), W = 1")
mp.mp.dps = 400
JMAX = 22
k = {j: mp.e ** (mp.mpf(j * j) / 2) * (1 + mp.mpf(1) / (j + 1)) for j in range(1, JMAX + 2)}
Aj = {j: 1 + (j % 3) for j in range(1, JMAX + 2)}
a_ = {j: Aj[j] * k[j] / k[j + 1] for j in range(1, JMAX + 1)}
tail = lambda N: sum(a_[j] for j in range(N, JMAX + 1)) + mp.mpf(2) * a_[JMAX]  # crude tail allowance
rN = lambda N: sum(Aj[j] * k[j] for j in range(1, N))
N = next(N for N in range(1, JMAX) if tail(N) <= mp.mpf(1) / 16 and k[N] >= 17 * max(W, rN(N)))
eta = {j: k[j] / k[j + 1] for j in range(1, JMAX + 1)}
hyp = all((1 + 2 * eta[j + 1]) * k[j] / (2 * eta[j]) <= k[j + 1] for j in range(N, JMAX))
P0 = (1 + eta[N]) / k[N]
lo, hi = (1 - eta[N]) / k[N], (1 + eta[N]) / k[N]
for j in range(N + 1, JMAX + 1):
    n = mp.ceil(lo * k[j] + eta[j])
    nlo, nhi = (n - eta[j]) / k[j], (n + eta[j]) / k[j]
    assert lo <= nlo and nhi <= hi
    lo, hi = nlo, nhi
P = (lo + hi) / 2
dist = lambda y: abs(y - mp.nint(y))
okP = all(dist(P * k[j]) <= eta[j] for j in range(N, JMAX + 1))
print(f"N = {N} (sum_(j>=N) a_j <= 1/16 and k_N >= 17 max(W, r_N)); Lemma 3.5 hypotheses for j >= N: {hyp}; "
      f"P = {mp.nstr(P, 12)} in (0, P0 = {mp.nstr(P0, 12)}]: {0 < P <= P0}; ||P k_j|| <= k_j/k_(j+1), N<=j<={JMAX}: {okP}")
print(f"P r_N = {mp.nstr(P * rN(N), 6)}, P W = {mp.nstr(P * W, 6)}, sum_(j>=N) A_j||P k_j|| = "
      f"{mp.nstr(sum(Aj[j] * dist(P * k[j]) for j in range(N, JMAX + 1)), 6)} (each <= 1/16)")
Lt = N + 5
fr = [float(mp.frac(P * k[j])) for j in range(1, Lt)]
pts = np.zeros(1)
for j in range(1, Lt):
    dg = np.arange(-Aj[j], Aj[j] + 1, dtype=float)
    pts = np.mod((pts[:, None] + dg[None, :] * fr[j - 1]).ravel(), 1.0)
mx = np.minimum(pts, 1 - pts).max() + float(P * W)
print(f"max over Lambda_<{Lt} ({pts.size} points) of ||P lambda|| + PW = {mx:.6f} (proof bound 3/16 = 0.1875; need < 1/4)")
del pts
mp.mp.dps = 60

# ---------------------------------------------------------------- H. Prop 8.12 fibre counts
hdr("H. Prop 8.12: #(K(alpha) cap [M-N, M+N]) vs c_1 N^s and c_2 N^s; theta = 11/2, A = 1, W = 1")
s = math.log(3) / math.log(5.5)
rng = np.random.default_rng(20261209)
for c in (2.5, 3.0, 7.3):
    c1 = (W / c) * (2 * c / (W * 5.5**2)) ** s
    c2 = 2 * (4 * (c + W) / W) ** s
    Nlist = [10, 30, 100, 300, 1000, 10**4, 10**5, 10**6]
    bound = (max(Nlist) + 2) * c + W + 10 * max(Nlist) * c
    Jt = next(J for J in range(1, 40) if 5.5**J * (1 - 1 / 4.5) > bound)
    lam = np.zeros(1)
    for j in range(1, Jt):
        lam = (lam[:, None] + np.array([-1.0, 0.0, 1.0])[None, :] * (11.0**j / 2.0**j)).ravel()
    lam.sort()
    rows = []
    for alpha in (0.0, 0.3 * c, 0.77 * c):
        n = np.ceil((lam - W - alpha) / c)
        ok = n * c + alpha <= lam + W
        K = np.unique(n[ok]).astype(np.int64)
        lows, ups, wmax = [], [], []
        for Nn in Nlist:
            cnt = np.count_nonzero(np.abs(K) <= Nn)
            lows.append(cnt / (c1 * Nn**s))
            ups.append(cnt / (c2 * Nn**s))
            Ms = rng.uniform(-9 * Nn, 9 * Nn, size=400)
            wc = (np.searchsorted(K, Ms + Nn, side="right") - np.searchsorted(K, Ms - Nn, side="left")).max()
            wmax.append(wc / (c2 * Nn**s))
        pos = np.count_nonzero((K > 0) & (K <= max(Nlist)))
        neg = np.count_nonzero((K < 0) & (K >= -max(Nlist)))
        rows.append(f"  alpha/c={alpha / c:.2f}: min count/(c_1N^s) = {min(lows[2:]):.2f} (N>=100), "
                    f"max count/(c_2N^s) = {max(ups):.3f}, max window/(c_2N^s) = {max(wmax):.3f}, "
                    f"#pos/#neg in [-1e6,1e6] = {pos}/{neg}")
    print(f"c={c}: c_1={c1:.4f}, c_2={c2:.3f}, s={s:.4f}, 2(W+c)/c={2 * (W + c) / c:.2f}")
    print("\n".join(rows))

# ---------------------------------------------------------------- I. Prop 7.4 / 8.13 identity with phases
hdr("I. Props 7.4/8.13: ||F_J||^2 = int|F_0|^2 prod(1+a_j^2/2), Pythagoras, pointwise limit (sampling, exact for band-limited)")
W0, Wj = 0.5, {j: 0.5 * 2.0**-j for j in range(1, 9)}
kk = {j: 5.0**j for j in range(1, 9)}
phi = {j: v for j, v in zip(range(1, 9), rng.uniform(0, 2 * np.pi, 8))}
psi = {j: v for j, v in zip(range(1, 9), rng.uniform(0, 2 * np.pi, 8))}
bj = 1.5
rr = 0.0
okS1 = True
for J in range(1, 9):
    okS1 &= kk[J] > 4 * (rr + 1.0)
    rr += kk[J]
F0 = lambda t: np.sinc(W0 * t) ** 2
aj = lambda j, t: bj * np.sinc(Wj[j] * t / 2) ** 2 * np.cos(np.pi * Wj[j] * t / 2 + psi[j])
Jt = 4
band = 2 * (sum(kk[j] for j in range(1, Jt + 1)) + 1.0)
hstep = 1 / (1.25 * band)
T = 400.0
t = np.arange(-T, T, hstep)
FJ = F0(t)
prodfac = np.ones_like(t)
norms_D = []
for j in range(1, Jt + 1):
    u = aj(j, t) * np.cos(2 * np.pi * kk[j] * t + phi[j])
    Dj = FJ * u
    norms_D.append(hstep * np.sum(np.abs(Dj) ** 2))
    FJ = FJ + Dj
    prodfac *= 1 + aj(j, t) ** 2 / 2
lhs = hstep * np.sum(np.abs(FJ) ** 2)
rhs = hstep * np.sum(F0(t) ** 2 * prodfac)
pyth = hstep * np.sum(F0(t) ** 2) + sum(norms_D)
print(f"growth k_J > 4(r_J + W') with W' = 1, k_j = 5^j: {okS1}; amplitudes up to {bj} (factors 1+u_j change sign)")
print(f"J={Jt}: ||F_J||^2 = {lhs:.10f}; int|F_0|^2 prod(1+a_j^2/2) = {rhs:.10f}; ||F_0||^2 + sum||D_j||^2 = {pyth:.10f}; "
      f"rel. diffs {abs(lhs - rhs) / rhs:.2e}, {abs(lhs - pyth) / lhs:.2e}")
del t, FJ, prodfac
tt = np.array([0.1234, 1.7, -3.3, 12.5, 40.3])
vals = []
for Jt in (2, 4, 6, 8):
    F = F0(tt)
    for j in range(1, Jt + 1):
        F = F * (1 + 0.5**j * aj(j, tt) * np.cos(2 * np.pi * kk[j] * tt + phi[j]))
    vals.append(" ".join(f"{v:.6e}" for v in F))
print("amplitudes b_j = 1.5 * 2^-j (so sup_J ||F_J||_2 < infinity): F_J(t) at t = "
      + ", ".join(f"{v:g}" for v in tt) + " for J = 2, 4, 6, 8:")
for Jt, v in zip((2, 4, 6, 8), vals):
    print(f"  J={Jt}: {v}")
print("\nDONE")
