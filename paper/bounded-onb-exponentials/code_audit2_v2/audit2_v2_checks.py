"""Paper audit 2 of version 2: independent checks of Section 6 (Theorem D) and Proposition 7.2.

(1) Interval arithmetic (mpmath.iv, 50 digits; no flint, no inverse trigonometric functions: phi_0 = arccos(1/3)
    enters through sin(phi_0 - d) = (2 sqrt2 cos d - sin d)/3, arcsin v through certified values of sin) for every
    decimal inequality in the proof of Theorem D and of Proposition 7.2, and for the decimals printed in Section 6.
(2) Lemma 6.6: brute force over all admissible (p, q) (all pairs, no convex hull) for random (Lambda, phi, delta),
    ratio to a(delta) and to the sharper bound (2/pi)[log cot(delta/4) + 2 + delta] mentioned after the lemma.
(3) The sharper bound: N(delta) = (1/pi) int_0^pi delta/|1 - exp(i delta e^{i tau})| dtau < (2/pi)(2 + delta) and
    (2/pi)[log cot(delta/4) + 2 + delta] <= a(delta) on (0, pi/2].
(4) Lemma 6.9: positivity of J_nu(Lambda) and J_{nu+1}/J_nu <= r_theta for nu >= n+1, 0 < Lambda <= theta(n+1).
(5) Steps (ii)-(iv) of the case D > 1.17(n+1): Watson's inequality for nu in {n, n+1}, the bound of step (iii),
    and the true sizes of sup|S_n|, ||R||^2 and sup|g| on I, against the proved bounds.
(6) Lemma 6.5 at random parameters (mpmath, 40 digits).
(7) Theorem D: Gram-Schmidt of 1, x, ..., x^{n-1}, e_D in L^2(W_L) computed by Gauss quadrature from the monomials
    (mpmath, 60 digits), independent of Lemma 6.3; comparison with U_k o t_L and with e^{iD/2} R(t_L)/||R||;
    sup on I; the rescaled weight against Definition 1.2; the constant of (6.2).
(8) Proposition 7.2: the projection computed by quadrature against formula (7.3); sizes on I.
(9) Two clusters, W_0, n = 32: Gram-Schmidt with the cross-Gram matrix computed by quadrature (not by Bessel
    functions) at 120 and 160 digits, evaluated at the grid points reported by two_cluster_semicircle.py.
Evidence only, except (1), which certifies decimal inequalities.  Writes audit2_v2_checks_output.txt."""
import os, sys, time, math
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
from scipy.special import jv, yv
import mpmath as mp
from mpmath import iv

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "audit2_v2_checks_output.txt"), "w")
def say(s=""):
    print(s, flush=True); out.write(s + "\n"); out.flush()
T0 = time.time()

# ------------------------------------------------------------------------------------------------------------------
say("(1) Certified decimal inequalities (mpmath.iv, 50 digits)")
iv.dps = 50
def I(s): return iv.mpf(s)
PI = iv.pi
def lt(x, y): return I(x).b < I(y).a
def within(x, lo, hi): return I(lo).b <= I(x).a and I(x).b < I(hi).a
def r8(x): return iv.sqrt(iv.sqrt(iv.sqrt(x)))
def r4(x): return iv.sqrt(iv.sqrt(x))
def a_iv(d): d = I(d); return (2 / PI) * (iv.log(iv.cot(d / 4)) + d + iv.sqrt(2 * d / iv.sin(d / 2)))
def bL(L): L = I(L); return 1 / iv.sqrt(1 - 1 / (L * L))
def mM14(L): L = I(L); return 2 / iv.sqrt(PI * L) * r8(1 - 1 / (L * L))
def sphi0m(d): d = I(d); return (2 * iv.sqrt(I(2)) * iv.cos(d) - iv.sin(d)) / 3
ok_all = []
def chk(label, ok):
    ok_all.append(bool(ok)); say(f"    {label}: {bool(ok)}")
def show(label, x):
    x = I(x); say(f"    {label} in [{mp.nstr(mp.mpf(x.a._mpi_[0]), 13)}, {mp.nstr(mp.mpf(x.b._mpi_[1]), 13)}]")
from fractions import Fraction as Fr
def exact(label, ok):
    chk(label + " (exact rational arithmetic)", ok)
b124, b3 = bL("1.24"), bL(3)
show("b_1.24", b124); show("(m M)^(1/4), L = 1.24", mM14("1.24")); show("b_3", b3); show("(m M)^(1/4), L = 3", mM14(3))
chk("printed b_1.24 = 1.69118...", within(b124, "1.69118", "1.69119"))
chk("b_1.24^(1/2) < 1.3005", lt(iv.sqrt(b124), "1.3005"))
chk("printed (m_1.24 M_1.24)^(1/4) = 0.88857...", within(mM14("1.24"), "0.88857", "0.88858"))
chk("printed b_3 = 1.06066...", within(b3, "1.06066", "1.06067"))
chk("b_3 = (9/8)^(1/2)", within(b3 - iv.sqrt(I(9) / 8), "-1e-45", "1e-45"))
chk("printed (m_3 M_3)^(1/4) = 0.64194...", within(mM14(3), "0.64194", "0.64195"))
chk("(m_L M_L)^(1/4) = 2/(pi L)^(1/2) (1 - L^-2)^(1/8) equals ((4/(pi L))^2 (1 - L^-2)^(1/2))^(1/4), L = 1.24",
    within(mM14("1.24") - r4((4 / (PI * I("1.24"))) ** 2 * iv.sqrt(1 - 1 / I("1.5376"))), "-1e-40", "1e-40"))
say("  case D <= 1.17(n+1), L = 1.24")
exact("0.62 * 1.17 = 0.7254", Fr("0.62") * Fr("1.17") == Fr("0.7254"))
th = I("0.7254")
r = (1 - iv.sqrt(1 - th * th)) / th
show("r_theta", r)
chk("(35/36)^(1/2) > 0.98", lt("0.98", iv.sqrt(I(35) / 36)))
chk("r_theta < 0.42966", lt(r, "0.42966"))
chk("r = theta/(2 - theta r)", within(r - th / (2 - th * r), "-1e-40", "1e-40"))
tail = 1 / (1 - r) + r / (3 * (1 - r) ** 2)
show("1/(1-r) + r/(3(1-r)^2)", tail)
chk("b_1.24 (1/(1-r) + r/(3(1-r)^2)) < 3.7098", lt(b124 * tail, "3.7098"))
chk("b_1.24 < 3.7098", lt(b124, "3.7098"))
chk("3.7098 (m_1.24 M_1.24)^(1/4) < 3.2965", lt(I("3.7098") * mM14("1.24"), "3.2965"))
say("  case D > 1.17(n+1), L = 3")
exact("1.5 * 1.17 = 1.755 and 3 * 1.755 = 5.265", Fr("1.5") * Fr("1.17") == Fr("1.755") and 3 * Fr("1.755") == Fr("5.265"))
chk("0.62 < phi_0 (cos 0.62 > 1/3)", lt(I(1) / 3, iv.cos(I("0.62"))))
s62 = sphi0m("0.62"); v = 1 / I("1.755")
show("sin(phi_0 - 0.62)", s62); show("1/1.755", v)
chk("phi_0 - 0.62 > 0 and pi - phi_0 + 0.62 < pi (cos(0.62) < 1)", lt(iv.cos(I("0.62")), 1))
chk("printed sin(phi_0 - 0.62) = 0.57365...", within(s62, "0.57365", "0.57366"))
chk("printed 1/1.755 = 0.56980...", within(v, "0.56980", "0.56981"))
chk("sin(phi_0 - 0.62) > 1/1.755", lt(v, s62))
a62 = a_iv("0.62"); show("a(0.62)", a62)
chk("printed a(0.62) = 2.85995...", within(a62, "2.85995", "2.85996"))
chk("a(0.62) < 2.86", lt(a62, "2.86"))
wat = iv.sqrt(2 / (PI * I("5.265"))) / r4(1 - v * v)
show("(2/(5.265 pi))^(1/2) (1 - 1.755^-2)^(-1/4)", wat)
chk("Watson term < 0.3836", lt(wat, "0.3836"))
chk("2.86 + 2*0.3836*b_3 < 3.6738", lt(I("2.86") + 2 * I("0.3836") * b3, "3.6738"))
mp.mp.dps = 40
s_mid = mp.asin(1 / mp.mpf("1.755"))
s_up = mp.nstr(mp.ceil(s_mid * 10 ** 12) / 10 ** 12, 15); s_lo = mp.nstr(mp.floor(s_mid * 10 ** 12) / 10 ** 12, 15)
chk(f"arcsin(1/1.755) < {s_up} (sin({s_up}) > 1/1.755) and > {s_lo}", lt(v, iv.sin(I(s_up))) and lt(iv.sin(I(s_lo)), v))
root = iv.sqrt(1 - v * v)
kb_up = (4 / PI) * (I(s_up) - v * root); kb_lo = (4 / PI) * (I(s_lo) - v * root)
say(f"    (4/pi)(arcsin v - v(1-v^2)^(1/2)) at v = 1/1.755 in [{mp.nstr(mp.mpf(kb_lo.a._mpi_[0]), 13)}, {mp.nstr(mp.mpf(kb_up.b._mpi_[1]), 13)}]")
chk("printed value 0.175720...", lt("0.175720", kb_lo) and lt(kb_up, "0.175721"))
chk("(4/pi)(arcsin v - v(1-v^2)^(1/2)) < 0.17573", lt(kb_up, "0.17573"))
exact("1 - 0.17573 = 0.82427", 1 - Fr("0.17573") == Fr("0.82427"))
chk("(1 + 3.6738)/0.82427^(1/2) < 5.1480", lt((1 + I("3.6738")) / iv.sqrt(I("0.82427")), "5.1480"))
chk("b_3 < 5.1480", lt(b3, "5.1480"))
chk("5.1480 (m_3 M_3)^(1/4) < 3.3048", lt(I("5.1480") * mM14(3), "3.3048"))
chk("(9/8)^(1/4) < 3.3048 < 3.31 and 3.2965 < 3.31", lt(r4(I(9) / 8), "3.3048") and lt("3.3048", "3.31") and lt("3.2965", "3.31"))
say("  Proposition 7.2 (delta = 0.2)")
s02 = sphi0m("0.2"); show("sin(phi_0 - 0.2)", s02)
chk("0.2 < phi_0", lt(I(1) / 3, iv.cos(I("0.2"))))
chk("printed sin(phi_0 - 0.2) = 0.85779...", within(s02, "0.85779", "0.85780"))
chk("sin(phi_0 - 0.2) > 4/(3*1.56)", lt(I(4) / (3 * I("1.56")), s02))
exact("1.5*1.56 = 2.34 and 2.34 * 4/(3*1.56) = 2", Fr("1.5") * Fr("1.56") == Fr("2.34") and Fr("2.34") * 4 / (3 * Fr("1.56")) == 2)
rb = b3 * (1 + a_iv("0.2")); show("b_3 (1 + a(0.2))", rb)
chk("printed b_3(1 + a(0.2)) = 4.5695...", within(rb, "4.5695", "4.5696"))
chk("b_3 (1 + a(0.2)) < 4.6", lt(rb, "4.6"))
chk("sin(phi_0) = (8/9)^(1/2) = 1/b_3", within(iv.sqrt(1 - I(1) / 9) * b3 - 1, "-1e-45", "1e-45"))
say(f"  all {len(ok_all)} certified checks True: {all(ok_all)}")

# ------------------------------------------------------------------------------------------------------------------
say("\n(2) Lemma 6.6, brute force over all admissible (p, q): for fixed (Lambda, phi, delta) the admissible p are p >= -M,")
say("    M = floor(Lambda min_{|psi - phi| <= delta} sin psi); all q >= p; partial sums from scipy jv (checked against mpmath)")
def a_np(d): return (2 / np.pi) * (np.log(1 / np.tan(d / 4)) + d + np.sqrt(2 * d / np.sin(d / 2)))
def sharp_np(d): return (2 / np.pi) * (np.log(1 / np.tan(d / 4)) + 2 + d)
rng = np.random.default_rng(20261209)
worst_a, worst_s, worst_inst, maxerr = 0.0, 0.0, None, 0.0
ntr = 0
for trial in range(700):
    Lam = math.exp(rng.uniform(math.log(0.3), math.log(250.0)))
    phi = rng.uniform(0.01, math.pi - 0.01)
    dmax = min(phi, math.pi - phi, 1.45)
    d = dmax * (rng.uniform(0.02, 0.999) if trial % 3 else rng.uniform(0.9, 0.9999))
    M = int(math.floor(Lam * min(math.sin(phi - d), math.sin(phi + d))))
    K = int(Lam + 15 * Lam ** (1 / 3) + 40)
    ks = np.arange(-K, K + 1)
    Jk = jv(np.abs(ks), Lam) * np.where((ks < 0) & (ks % 2 == 1), -1.0, 1.0)
    terms = (1j) ** (ks % 4) * Jk * np.exp(1j * ks * phi)
    P = np.concatenate([[0j], np.cumsum(terms)])          # P[i] = sum_{k < ks[0] + i}
    maxerr = max(maxerr, abs(P[-1] - np.exp(1j * Lam * math.cos(phi))))
    i0 = max(-M, -K) + K                                   # index of the smallest admissible p
    pts = P[i0:]                                           # A_{p,q} = P[q + K + 1] - P[p + K]
    dmat = np.abs(pts[:, None] - pts[None, :]).max()
    ntr += 1
    if dmat / a_np(d) > worst_a:
        worst_a, worst_inst = dmat / a_np(d), (Lam, phi, d, M)
    worst_s = max(worst_s, dmat / sharp_np(d))
mp.mp.dps = 30
spot = max(abs(float(mp.besselj(k, x)) - jv(k, x)) for k, x in ((0, 0.3), (5, 7.7), (40, 41.0), (200, 249.0), (310, 249.0)))
say(f"    {ntr} instances; Lambda in [0.3, 250], delta up to min(phi, pi - phi, 1.45), one third of them with delta near its maximum")
say(f"    |sum_k c_k e^(ik phi) - e^(i Lambda cos phi)| <= {maxerr:.1e};  max |scipy jv - mpmath| on spot values {spot:.1e}")
say(f"    worst |A_pq| / a(delta) = {worst_a:.4f} at (Lambda, phi, delta, M) = ({worst_inst[0]:.3f}, {worst_inst[1]:.4f}, {worst_inst[2]:.4f}, {worst_inst[3]})")
say(f"    worst |A_pq| / ((2/pi)[log cot(delta/4) + 2 + delta]) = {worst_s:.4f}")

# ------------------------------------------------------------------------------------------------------------------
say("\n(3) The bound mentioned after Lemma 6.6: N(delta) against (2/pi)(2 + delta), and the comparison with a(delta)")
mp.mp.dps = 20
worst_gap, worst_cmp = None, None
for d in [0.001, 0.01, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.62, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, float(mp.pi / 2)]:
    dd = mp.mpf(d)
    N = mp.quad(lambda tau: dd / abs(1 - mp.exp(1j * dd * mp.exp(1j * tau))), [0, mp.pi]) / mp.pi
    gap = (2 / mp.pi) * (2 + dd) - N
    cmp_ = a_np(d) - sharp_np(d)
    worst_gap = gap if worst_gap is None else min(worst_gap, gap)
    worst_cmp = cmp_ if worst_cmp is None else min(worst_cmp, cmp_)
    if d in (0.001, 0.2, 0.62, 1.0, float(mp.pi / 2)):
        say(f"    delta = {d:.4f}: N = {mp.nstr(N, 8)}, (2/pi)(2+delta) = {mp.nstr((2 / mp.pi) * (2 + dd), 8)}; a(delta) = {a_np(d):.6f}, sharper = {sharp_np(d):.6f}")
say(f"    min over the grid of (2/pi)(2+delta) - N(delta) = {mp.nstr(worst_gap, 6)} (> 0); min of a(delta) - sharper = {worst_cmp:.3e} (>= 0)")

# ------------------------------------------------------------------------------------------------------------------
say("\n(4) Lemma 6.9(b): J_nu(Lambda) > 0 and J_{nu+1}/J_nu <= r_theta for n+1 <= nu <= n+60, 0 < Lambda <= theta(n+1)")
mp.mp.dps = 30
for theta in (0.7254, 0.9, 0.98):
    rt = (1 - math.sqrt(1 - theta ** 2)) / theta
    worst, allpos = 0.0, True
    for n in (2, 3, 4, 5, 8, 13, 21, 34, 55, 89, 144):
        for frac in (0.001, 0.05, 0.2, 0.5, 0.8, 0.95, 0.999, 1.0):
            Lam = mp.mpf(frac) * mp.mpf(theta) * (n + 1)
            Js = [mp.besselj(nu, Lam) for nu in range(n + 1, n + 62)]
            allpos = allpos and all(x > 0 for x in Js)
            worst = max(worst, max(float(Js[i + 1] / Js[i]) for i in range(len(Js) - 1)))
    say(f"    theta = {theta}: r_theta = {rt:.7f}; all J_nu > 0: {allpos}; max ratio = {worst:.7f}; ratio <= r_theta: {worst <= rt}")

# ------------------------------------------------------------------------------------------------------------------
say("\n(5) Case D > 1.17(n+1), L = 3: Watson for nu in {n, n+1}, step (iii), and the true sizes against the proved bounds")
w_ok, b_ok, iii_ok = True, True, True
mx = {"J": 0.0, "Sn": 0.0, "sumg2": 0.0, "Bg": 0.0, "wat": 0.0}
tg = np.linspace(-1 / 3, 1 / 3, 2001); ph = np.arccos(tg); sp = np.sin(ph)
for n in (2, 3, 4, 5, 7, 10, 16, 25, 40, 64, 100, 160, 256, 400, 640, 1024):
    for fac in (1 + 1e-9, 1.001, 1.01, 1.05, 1.1, 1.3, 1.6, 2.0, 3.0, 5.0, 10.0, 30.0):
        Lam = 1.755 * (n + 1) * fac; vv = (n + 1) / Lam
        for nu in (n, n + 1):
            lhs = jv(nu, Lam) ** 2 + yv(nu, Lam) ** 2; rhs = 2 / (np.pi * math.sqrt(Lam ** 2 - nu ** 2))
            mx["wat"] = max(mx["wat"], lhs / rhs); w_ok = w_ok and lhs <= rhs * (1 + 1e-12)
            mx["J"] = max(mx["J"], abs(jv(nu, Lam)))
        k = np.arange(n)
        gam = (2 / Lam) * (1j) ** (k % 4) * (k + 1) * jv(k + 1, Lam)
        sg = float(np.sum(np.abs(gam) ** 2)); bnd = (4 / np.pi) * (math.asin(vv) - vv * math.sqrt(1 - vv ** 2))
        iii_ok = iii_ok and sg <= bnd + 1e-15 and bnd < 0.17573
        mx["sumg2"] = max(mx["sumg2"], sg)
        Sn = np.zeros(len(tg), dtype=complex)
        for i0 in range(0, n, 256):
            kk = k[i0:i0 + 256]
            Sn += gam[i0:i0 + 256] @ (np.sin(np.outer(kk + 1, ph)) / sp)
        mx["Sn"] = max(mx["Sn"], np.abs(Sn).max())
        mx["Bg"] = max(mx["Bg"], np.abs(np.exp(1j * Lam * tg) - Sn).max() / math.sqrt(1 - sg))
b_ok = mx["J"] < 0.3836 and mx["Sn"] < 3.6738 and mx["sumg2"] < 0.17573 and mx["Bg"] < 5.1480
say(f"    16 values of n in [2, 1024], 12 values of Lambda/(1.755(n+1)) in [1, 30]")
say(f"    Watson J^2 + Y^2 <= 2/(pi (Lambda^2 - nu^2)^(1/2)): {w_ok} (max ratio {mx['wat']:.10f}); max |J_nu| = {mx['J']:.4f} (bound 0.3836)")
say(f"    step (iii) sum_(k<n)|gamma_k|^2 <= (4/pi)(arcsin v - v(1-v^2)^(1/2)) < 0.17573: {iii_ok}; max sum = {mx['sumg2']:.4f}")
say(f"    max sup_I |S_n| = {mx['Sn']:.4f} (bound 3.6738); max sup_I |g| = {mx['Bg']:.4f} (bound 5.1480); all within bounds: {b_ok}")

# ------------------------------------------------------------------------------------------------------------------
say("\n(6) Lemma 6.5 at random parameters (mpmath, 40 digits)")
mp.mp.dps = 40
worst = mp.mpf(0)
for (n, Lam, phi) in ((2, "0.013", "0.05"), (3, "2.5", "3.1"), (6, "17.25", "1.7"), (11, "4.0", "0.9"), (30, "120.5", "2.2"), (57, "33.3", "0.333")):
    Lam, phi = mp.mpf(Lam), mp.mpf(phi)
    c = lambda m: (1j) ** (m % 4) * mp.besselj(m, Lam)
    U = lambda k: mp.sin((k + 1) * phi) / mp.sin(phi)
    Sn = mp.fsum((c(k) - c(k + 2)) * U(k) for k in range(n))
    A = mp.fsum(c(abs(k)) * mp.exp(1j * k * phi) for k in range(-(n - 1), n))
    worst = max(worst, abs(Sn - (A - c(n) * U(n - 2) - c(n + 1) * U(n - 1))))
say(f"    max |S_n(cos phi) - (A_(n-1)(phi) - c_n U_(n-2) - c_(n+1) U_(n-1))| = {mp.nstr(worst, 3)}")

# ------------------------------------------------------------------------------------------------------------------
say("\n(7) Theorem D by quadrature: Gram-Schmidt of 1, x, ..., x^(n-1), e_D in L^2(W_L) from monomials (60 digits)")
mp.mp.dps = 60
def gs_theorem_D(n, D):
    L = mp.mpf("1.24") if D <= mp.mpf("1.17") * (n + 1) else mp.mpf(3)
    Lam = L * D / 2
    Nq = int(float(Lam)) + 2 * n + 80
    nodes = [mp.cos(j * mp.pi / (Nq + 1)) for j in range(1, Nq + 1)]
    wts = [2 * mp.sin(j * mp.pi / (Nq + 1)) ** 2 / (Nq + 1) for j in range(1, Nq + 1)]
    xq = [(1 + L * t) / 2 for t in nodes]
    xg = [mp.mpf(i) / 400 for i in range(401)]
    def fvals(xs):
        return [[x ** k for x in xs] for k in range(n)] + [[mp.exp(1j * D * x) for x in xs]]
    Fq, Fg = fvals(xq), fvals(xg)
    ip = lambda f, g: mp.fsum(w * a * mp.conj(b) for w, a, b in zip(wts, f, g))
    Uq, Ug = [], []
    for k in range(n + 1):
        vq, vg = list(Fq[k]), list(Fg[k])
        for _ in range(2):
            for j in range(k):
                cj = ip(vq, Uq[j])
                vq = [a - cj * b for a, b in zip(vq, Uq[j])]; vg = [a - cj * b for a, b in zip(vg, Ug[j])]
        nr = mp.sqrt(ip(vq, vq).real)
        Uq.append([a / nr for a in vq]); Ug.append([a / nr for a in vg])
    orth = max(abs(ip(Uq[i], Uq[j]) - (1 if i == j else 0)) for i in range(n + 1) for j in range(n + 1))
    tg = [(2 * x - 1) / L for x in xg]; pg = [mp.acos(t) for t in tg]
    dU = max(abs(Ug[k][i] - mp.sin((k + 1) * pg[i]) / mp.sin(pg[i])) for k in range(n) for i in range(401))
    gam = [(2 / Lam) * (k + 1) * (1j) ** (k % 4) * mp.besselj(k + 1, Lam) for k in range(n)]
    nR = mp.sqrt(1 - mp.fsum(abs(g) ** 2 for g in gam))
    gform = [mp.exp(1j * D / 2) * (mp.exp(1j * Lam * tg[i]) - mp.fsum(gam[k] * mp.sin((k + 1) * pg[i]) / mp.sin(pg[i])
             for k in range(n))) / nR for i in range(401)]
    dg = max(abs(Ug[n][i] - gform[i]) for i in range(401))
    supg = max(abs(x) for x in Ug[n]); supU = max(abs(Ug[k][i]) for k in range(n) for i in range(401))
    bl = 1 / mp.sqrt(1 - 1 / L ** 2); q14 = 2 / mp.sqrt(mp.pi * L) * (1 - 1 / L ** 2) ** mp.mpf("0.125")
    C = max(mp.sqrt(bl), max(bl, supg) * q14)
    return float(L), orth, dU, dg, supg, supU, C
worst = {"orth": 0, "dU": 0, "dg": 0, "C": 0, "supg_below": 0, "supg_above": 0}
for n in (2, 3, 5, 8):
    for q in ("0.02", "0.3", "0.8", "1.17", "1.170001", "1.4", "2.5", "6"):
        D = mp.mpf(q) * (n + 1)
        L, orth, dU, dg, supg, supU, C = gs_theorem_D(n, D)
        worst["orth"] = max(worst["orth"], orth); worst["dU"] = max(worst["dU"], dU); worst["dg"] = max(worst["dg"], dg)
        worst["C"] = max(worst["C"], C)
        key = "supg_below" if L < 2 else "supg_above"; worst[key] = max(worst[key], supg)
say(f"    n in {{2,3,5,8}}, D/(n+1) in {{0.02, 0.3, 0.8, 1.17, 1.170001, 1.4, 2.5, 6}} (L = 1.24 up to 1.17, L = 3 above)")
say(f"    max |<u_i,u_j> - delta_ij| = {mp.nstr(worst['orth'], 3)};  max |u_k - U_k o t_L| on 401 points of I = {mp.nstr(worst['dU'], 3)}")
say(f"    max |u_n - e^(iD/2) R(t_L)/||R||| (Lemma 6.3(c)) = {mp.nstr(worst['dg'], 3)}")
say(f"    max sup_I |g|: {mp.nstr(worst['supg_below'], 6)} for L = 1.24 (bound 3.7098), {mp.nstr(worst['supg_above'], 6)} for L = 3 (bound 5.1480);"
    f" max C of (6.2) = {mp.nstr(worst['C'], 6)} (< 3.31)")
say("    rescaled weight lambda W_L, lambda = (m_L M_L)^(-1/2), on 30001 points of [-1.5, 2.5], against Definition 1.2 with C = 3.31:")
xs = np.linspace(-1.5, 2.5, 30001)
for L in (1.24, 3.0):
    tL = (2 * xs - 1) / L
    WL = np.where(np.abs(tL) <= 1, 4 / (np.pi * L) * np.sqrt(np.clip(1 - tL ** 2, 0, None)), 0.0)
    mL = 4 / (np.pi * L) * math.sqrt(1 - L ** -2); ML = 4 / (np.pi * L); lam = (mL * ML) ** -0.5
    inI = (xs >= 0) & (xs <= 1); out3 = (xs < -1) | (xs > 2)
    say(f"      L = {L}: min_I = {(lam * WL[inI]).min():.6f} (b_L^(-1/2) = {(1 - L ** -2) ** 0.25:.6f}, need >= 1/3.31 = {1 / 3.31:.6f}),"
        f" max = {(lam * WL).max():.6f} (b_L^(1/2) = {(1 - L ** -2) ** -0.25:.6f}, need <= 3.31), max outside 3I = {(lam * WL[out3]).max():.1f}")

# ------------------------------------------------------------------------------------------------------------------
say("\n(8) Proposition 7.2: Pi(e^(i Lambda t) U_l) by quadrature against (7.3); sizes on [-1/3, 1/3] (30 digits)")
mp.mp.dps = 30
a02 = a_np(0.2); b3f = (9 / 8) ** 0.5
worst_d, worst_Pi, worst_r, worst_X = 0, 0, 0, 0
for n in (3, 6, 10):
    for q in ("1.56", "2", "3"):
        Lam = mp.mpf("1.5") * mp.mpf(q) * n
        Nq = int(float(Lam)) + 2 * n + 70
        th_ = [j * mp.pi / (Nq + 1) for j in range(1, Nq + 1)]
        tq = [mp.cos(x) for x in th_]; wq = [2 * mp.sin(x) ** 2 / (Nq + 1) for x in th_]
        Uq = [[mp.sin((k + 1) * x) / mp.sin(x) for x in th_] for k in range(n)]
        eq = [mp.exp(1j * Lam * t) for t in tq]
        X = [[mp.fsum(w * e * a * b for w, e, a, b in zip(wq, eq, Uq[l], Uq[k])) for l in range(n)] for k in range(n)]
        c = lambda m: (1j) ** (abs(m) % 4) * mp.besselj(abs(m), Lam)
        worst_X = max(worst_X, max(abs(X[k][l] - (c(k - l) - c(k + l + 2))) for k in range(n) for l in range(n)))
        for l in (0, n // 2, n - 1):
            m = l + 1
            for i in range(41):
                t = mp.mpf(-1) / 3 + mp.mpf(2 * i) / (3 * 40); ph_ = mp.acos(t)
                direct = mp.fsum(X[k][l] * mp.sin((k + 1) * ph_) / mp.sin(ph_) for k in range(n))
                A1 = mp.fsum(c(k) * mp.exp(1j * k * ph_) for k in range(-n - m, n - m + 1))
                A2 = mp.fsum(c(k) * mp.exp(1j * k * ph_) for k in range(-n + m, n + m + 1))
                form = (mp.exp(1j * m * ph_) * A1 - mp.exp(-1j * m * ph_) * A2) / (2j * mp.sin(ph_))
                worst_d = max(worst_d, abs(direct - form)); worst_Pi = max(worst_Pi, abs(direct))
                worst_r = max(worst_r, abs(mp.exp(1j * Lam * t) * mp.sin(m * ph_) / mp.sin(ph_) - direct))
say(f"    n in {{3, 6, 10}}, D/n in {{1.56, 2, 3}}, l in {{0, n/2, n-1}}, 41 points of [-1/3, 1/3]")
say(f"    max |X_kl(quadrature) - (c_(k-l) - c_(k+l+2))| = {mp.nstr(worst_X, 3)};  max |direct - (7.3)| = {mp.nstr(worst_d, 3)}")
say(f"    max |Pi(e U_l)| = {mp.nstr(worst_Pi, 5)} (bound b_3 a(0.2) = {b3f * a02:.4f});  max |r_l| = {mp.nstr(worst_r, 5)} (bound 4.5696)")

# ------------------------------------------------------------------------------------------------------------------
say("\n(9) Two clusters, W_0, n = 32: cross-Gram matrix by quadrature, Cholesky, values at the reported grid points")
def two_cluster_at(n, q, xs_idx, dps):
    mp.mp.dps = dps
    Lam = mp.mpf(3) * q * n / 2
    Nq = int(2 * float(Lam)) + 2 * n + 120
    th_ = [j * mp.pi / (Nq + 1) for j in range(1, Nq + 1)]
    tq = [mp.cos(x) for x in th_]; wq = [2 * mp.sin(x) ** 2 / (Nq + 1) for x in th_]
    U = [[mp.mpf(1)] * Nq, [2 * t for t in tq]]
    for k in range(2, n):
        U.append([2 * t * a - b for t, a, b in zip(tq, U[k - 1], U[k - 2])])
    ew = [w * mp.exp(1j * Lam * t) for w, t in zip(wq, tq)]
    X = [[None] * n for _ in range(n)]                    # X[k][l] = <e U_l, U_k>
    for k in range(n):
        for l in range(k, n):
            X[k][l] = X[l][k] = mp.fsum(e * a * b for e, a, b in zip(ew, U[l], U[k]))
    N = 2 * n
    G = [[mp.mpc(0)] * N for _ in range(N)]               # G[a][b] = <f_a, f_b>
    for a in range(N):
        G[a][a] = mp.mpc(1)
    for k in range(n):
        for l in range(n):
            G[k][n + l] = mp.conj(X[k][l]); G[n + l][k] = X[k][l]
    Lc = [[mp.mpc(0)] * N for _ in range(N)]
    for j in range(N):
        s = G[j][j] - mp.fsum(abs(Lc[j][p]) ** 2 for p in range(j))
        d = mp.sqrt(s.real); Lc[j][j] = d
        for i in range(j + 1, N):
            Lc[i][j] = (G[i][j] - mp.fsum(Lc[i][p] * mp.conj(Lc[j][p]) for p in range(j))) / d
    res = []
    for i_x in xs_idx:
        x = mp.mpf(i_x) / 4800; t = (2 * x - 1) / 3; ph_ = mp.acos(t)
        f = [mp.sin((k + 1) * ph_) / mp.sin(ph_) for k in range(n)]
        f = f + [mp.exp(1j * Lam * t) * a for a in f]
        u = []
        for m_ in range(N):                                # forward substitution: Lc u = f
            u.append((f[m_] - mp.fsum(Lc[m_][p] * u[p] for p in range(m_))) / Lc[m_][m_])
        res.append([abs(z) for z in u])
    smin = min(Lc[j][j] for j in range(N))
    return res, smin
for q, fun, ix, val in ((3.0, 55, 56, "1.2465"), (4.0, 50, 96, "1.1966"), (6.0, 62, 275, "1.1564")):
    out_ = {}
    for dps in (120, 160):
        res, smin = two_cluster_at(32, q, [ix - 1, ix, ix + 1], dps)
        out_[dps] = res
    r120, r160 = out_[120], out_[160]
    diff = max(abs(a - b) for ra, rb in zip(r120, r160) for a, b in zip(ra, rb))
    mid = r160[1]
    say(f"    D = {q:.0f}n: |u_{fun}(x)| at x = {ix}/4800 = {mp.nstr(mid[fun], 10)} (script: {val}); max over the 64 functions at this x: "
        f"{mp.nstr(max(mid), 10)} (function {mid.index(max(mid))}); neighbours x = {ix - 1}, {ix + 1}/4800: "
        f"{mp.nstr(max(r160[0]), 6)}, {mp.nstr(max(r160[2]), 6)}; |120 - 160 digits| <= {mp.nstr(diff, 3)}; min diag of Cholesky {mp.nstr(smin, 3)}")

say(f"\ntotal time {time.time() - T0:.1f} s")
out.close()
