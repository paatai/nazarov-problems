"""Independent numerical checks for paper audit 1 (bounded-onb-exponentials).

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 audit1_checks.py
Writes audit1_checks_output.txt next to this file.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
import mpmath as mp
from scipy import special

OUT = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "audit1_checks_output.txt"), "w")


def say(s=""):
    print(s, flush=True)
    OUT.write(s + "\n")
    OUT.flush()


# ---------------------------------------------------------------------------
say("A. Constants of Lemma 4.8, Lemma 4.9, Proposition 4.10 on a grid of steps delta")
mp.mp.dps = 40
pi = mp.pi
grid = [2 * pi / 3 * mp.mpf(10) ** (-mp.mpf(k) / 400) for k in range(1, 3201)]
grid += [2 * pi / 3 * (1 - mp.mpf(10) ** (-k)) for k in range(2, 13)]
worst = {}


def upd(name, val):
    if name not in worst or val > worst[name][0]:
        worst[name] = (val, d)


for d in grid:
    a = mp.cos(3 * d / 4)
    c = mp.cos(d / 4)
    rho = mp.sin(3 * d / 4)
    y = c ** 2
    B2 = (1 - a) * c / (c - a)
    B2alt = (mp.sin(3 * d / 8) / mp.sin(d / 4)) ** 2 / 2
    h = 1 + a ** 2 / 3 + mp.mpf(4) / 3 * (1 - a) / (1 + a)
    M = d / (2 * pi) * mp.cot(3 * d / 8)
    Malt = d / (2 * pi) * rho / (1 - a)
    m = d / (2 * pi) * mp.sqrt(c ** 2 - a ** 2) / ((1 - a) * c)
    ratio2 = (M / m) ** 2
    ratio2alt = (4 * y - 1) ** 2 / (8 * (2 * y - 1))
    Cd = max(mp.sqrt(M / m), mp.sqrt(B2) * (m * M) ** mp.mpf(0.25))
    upd("|B^2 - (1/2)(sin(3d/8)/sin(d/4))^2|", abs(B2 - B2alt))
    upd("|M - (d/2pi) rho/(1-a)|", abs(M - Malt))
    upd("|1-a^2 - (1-y)(4y-1)^2|", abs(1 - a ** 2 - (1 - y) * (4 * y - 1) ** 2))
    upd("|c^2-a^2 - 8y(1-y)(2y-1)|", abs(c ** 2 - a ** 2 - 8 * y * (1 - y) * (2 * y - 1)))
    upd("|(M/m)^2 - (4y-1)^2/(8(2y-1))|", abs(ratio2 - ratio2alt))
    upd("h(a)/(7/3)          [Lemma 4.8(a), must be <= 1]", h / (mp.mpf(7) / 3))
    upd("B^2/(9/8)           [Lemma 4.8(c), must be < 1]", B2 / (mp.mpf(9) / 8))
    upd("M/(4/(3pi))         [Lemma 4.9(ii), must be < 1]", M / (4 / (3 * pi)))
    upd("(4sqrt3/(3pi^2))/m  [Lemma 4.9(iii), must be < 1]", (4 * mp.sqrt(3) / (3 * pi ** 2)) / m)
    upd("(M/m)^2/(9/8)       [Lemma 4.9(iv), must be < 1]", ratio2 / (mp.mpf(9) / 8))
    upd("B^2 M/(pi/(3sqrt3)) [Lemma 4.9(iv), must be < 1]", B2 * M / (pi / (3 * mp.sqrt(3))))
    upd("C_delta/(9/8)^(1/4) [Prop. 4.10, must be < 1]", Cd / (mp.mpf(9) / 8) ** mp.mpf(0.25))
for k, (v, dd) in worst.items():
    if "must be" in k:
        say(f"  max {k}: {mp.nstr(v, 12)}  (1 - max = {mp.nstr(1 - v, 4)})  at delta = {mp.nstr(dd, 8)}")
    else:
        say(f"  max {k}: {mp.nstr(v, 6)}  at delta = {mp.nstr(dd, 8)}")
d = mp.mpf(10) ** -6
a, c = mp.cos(3 * d / 4), mp.cos(d / 4)
M = d / (2 * pi) * mp.cot(3 * d / 8)
m = d / (2 * pi) * mp.sqrt(c ** 2 - a ** 2) / ((1 - a) * c)
say(f"  delta=1e-6: (M/m)^(1/2) = {mp.nstr(mp.sqrt(M / m), 12)}, (9/8)^(1/4) = {mp.nstr((mp.mpf(9) / 8) ** 0.25, 12)}")
say(f"  (pi/(3sqrt3))^(1/2) = {mp.nstr(mp.sqrt(pi / (3 * mp.sqrt(3))), 10)} (paper: < 0.7776)")
say()

# ---------------------------------------------------------------------------
say("B. Direct check of the Geronimus construction (Lemma 4.1(b), formula (4.7) of Lemma 4.5,")
say("   Lemma 4.8(c), Lemma 4.9(i)-(iii)), using the Szego recursion with alpha_n = -a and")
say("   quadrature against the density (4.2), not formula (4.7)")
xg, wg = np.polynomial.legendre.leggauss(600)
phi = (xg + 1) * np.pi / 2
wphi = wg * np.pi / 2
for d in [1e-3, 0.05, 0.3, 1.0, 1.7, 2.0, 2.09]:
    a = np.cos(3 * d / 4)
    rho = np.sin(3 * d / 4)
    beta = 1.5 * d
    th = np.pi + beta * np.cos(phi)
    s = np.sin(th / 2)
    wa = np.sqrt(np.maximum(s ** 2 - a ** 2, 0)) / ((1 - a) * s)
    wq = wa * beta * np.sin(phi) * wphi / (2 * np.pi)
    mass = wq.sum()
    z = np.exp(1j * th)
    nmax = 40
    P = np.empty((nmax, z.size), complex)
    p, ps = np.ones_like(z), np.ones_like(z)
    for n in range(nmax):
        P[n] = p
        p, ps = (z * p + a * ps) / rho, (ps + a * z * p) / rho
    G = (P * wq) @ P.conj().T
    gram_err = np.abs(G - np.eye(nmax)).max()
    x = np.linspace(0, 1, 2001)
    thx = np.pi + d * (x - 0.5)
    zx = np.exp(1j * thx)
    sx = np.sin(thx / 2)
    kap = np.arccos(np.cos(thx / 2) / rho)
    p, ps = np.ones_like(zx), np.ones_like(zx)
    sup, ferr = 0.0, 0.0
    for n in range(3000):
        sup = max(sup, np.abs(p).max())
        if n < 400:
            f = np.cos(n * kap) + np.sin(n * kap) / np.sin(kap) * (a * np.cos(kap) + 1j * (1 - a) * sx / rho)
            ferr = max(ferr, np.abs(np.exp(-1j * n * thx / 2) * p - f).max())
        p, ps = (zx * p + a * ps) / rho, (ps + a * zx * p) / rho
    c = np.cos(d / 4)
    B = np.sqrt((1 - a) * c / (c - a))
    xx = np.linspace(-1, 2, 300001)[1:-1]
    sxx = np.sin((np.pi + d * (xx - 0.5)) / 2)
    W = d / (2 * np.pi) * np.sqrt(np.maximum(sxx ** 2 - a ** 2, 0)) / ((1 - a) * sxx)
    inI = (xx >= 0) & (xx <= 1)
    Md = d / (2 * np.pi) / np.tan(3 * d / 8)
    md = d / (2 * np.pi) * np.sqrt(c ** 2 - a ** 2) / ((1 - a) * c)
    say(f"  delta={d:<6}: mass(mu_a)-1={mass - 1:+.1e}  max|Gram-I|(n<40)={gram_err:.1e}  "
        f"max|recursion-(4.7)|(n<400)={ferr:.1e}")
    say(f"      sup_(n<3000, x in I)|u_n| = {sup:.6f}   B_delta = {B:.6f}   ratio = {sup / B:.6f}")
    say(f"      max W = {W.max():.8f} vs M_delta = {Md:.8f};  min_I W = {W[inI].min():.8f} vs m_delta = {md:.8f}")
say()

# ---------------------------------------------------------------------------
say("C. Numerical constants (Prop. 3.1, Remarks 2.3/3.3, Theorems A and C, Remark 5.5)")
mp.mp.dps = 30
KW = mp.sqrt(2 / pi) * (mp.mpf(4) / 3) ** mp.mpf(0.25)
z32 = mp.zeta(1.5)
z43 = mp.zeta(mp.mpf(4) / 3)
cL = mp.mpf("0.7857468704")
mT = 4 / (3 * pi) * mp.sqrt(mp.mpf(8) / 9)
MT = 4 / (3 * pi)
mA = 4 * mp.sqrt(3) / (3 * pi ** 2)
rows = [
    ("Prop 3.1  (sqrt2/pi)^(1/2)  [< 0.671]", mp.sqrt(mp.sqrt(2) / pi)),
    ("Rem 2.3   min_I W0 = (4/3pi)(8/9)^(1/2)  [> 0.400]", mT),
    ("Rem 2.3   max W0 = 4/(3pi)  [<= 0.425]", MT),
    ("Rem 2.3   1/min_I W0  [> 2.49]", 1 / mT),
    ("Rem 3.3   3/cos^2(3/4)  [< 5.61]", 3 / mp.cos(0.75) ** 2),
    ("Thm A     (pi/sqrt3)^(1/2)", mp.sqrt(pi / mp.sqrt(3))),
    ("Thm A     (7/3)^(1/2) (mM)^(1/4)", mp.sqrt(mp.mpf(7) / 3) * (mA * 4 / (3 * pi)) ** 0.25),
    ("Lem 5.4   K_W  [< 0.857383]", KW),
    ("Thm C     zeta(3/2)  [< 2.61238]", z32),
    ("Thm C     (2/3)^(3/2)  [< 0.544332]", (mp.mpf(2) / 3) ** 1.5),
    ("Thm C     4 K_W zeta(3/2) (2/3)^(3/2)  [< 4.877]", 4 * KW * z32 * (mp.mpf(2) / 3) ** 1.5),
    ("Thm C     4.6^(3/2)  [> 9.8659]", mp.mpf("4.6") ** 1.5),
    ("Thm C     4.877/4.6^(3/2)  [< 0.4944]", mp.mpf("4.877") / mp.mpf("4.6") ** 1.5),
    ("Thm C     (3/2)(mM)^(1/4), m=8sqrt2/(9pi), M=4/(3pi)", mp.mpf(1.5) * (mT * MT) ** 0.25),
    ("Thm C     (9/8)^(1/4)", (mp.mpf(9) / 8) ** 0.25),
    ("Rem 5.5a  4 c_L zeta(4/3) (2/3)^(4/3)  [< 6.592]", 4 * cL * z43 * (mp.mpf(2) / 3) ** (mp.mpf(4) / 3)),
    ("Rem 5.5a  6.592/7^(4/3)  [< 0.4923]", mp.mpf("6.592") / mp.mpf(7) ** (mp.mpf(4) / 3)),
]
for name, v in rows:
    say(f"  {name:<58} = {mp.nstr(v, 12)}")
say()

# ---------------------------------------------------------------------------
say("D. Bessel bounds of Lemma 5.4 (integer nu)")
KWf = float(KW)
worst_w, worst_k, worst_l = (0, 0, 0), (0, 0, 0), (0, 0, 0)
for nu in range(1, 301):
    x = np.arange(2 * nu, 2 * nu + 3000, 0.05)
    J, Y = special.jv(nu, x), special.yv(nu, x)
    q = np.sqrt(x) * np.abs(J) / KWf
    i = q.argmax()
    if q[i] > worst_k[0]:
        worst_k = (q[i], nu, x[i])
    x2 = np.concatenate([np.linspace(nu * (1 + 1e-6), 2 * nu, 4000), x])
    J2, Y2 = special.jv(nu, x2), special.yv(nu, x2)
    wv = (np.pi / 2) * np.sqrt(x2 ** 2 - nu ** 2) * (J2 ** 2 + Y2 ** 2)
    i = wv.argmax()
    if wv[i] > worst_w[0]:
        worst_w = (wv[i], nu, x2[i])
    x3 = np.concatenate([np.linspace(1e-3, nu + 12 * nu ** (1 / 3) + 5, 40001), x])
    lv = x3 ** (1 / 3) * np.abs(special.jv(nu, x3))
    i = lv.argmax()
    if lv[i] > worst_l[0]:
        worst_l = (lv[i], nu, x3[i])
say(f"  max sqrt(x)|J_nu(x)|/K_W over 1<=nu<=300, 2nu<=x<2nu+3000: {worst_k[0]:.6f} (nu={worst_k[1]}, x={worst_k[2]:.2f})")
say(f"  max (pi/2)(x^2-nu^2)^(1/2)(J^2+Y^2) over nu<x<2nu+3000 (Watson: <= 1): {worst_w[0]:.8f} (nu={worst_w[1]}, x={worst_w[2]:.2f})")
say(f"  max x^(1/3)|J_nu(x)| over 0<x<2nu+3000 (Landau: <= 0.7857468704): {worst_l[0]:.8f} (nu={worst_l[1]}, x={worst_l[2]:.3f})")
x0 = np.linspace(1e-4, 5, 500001)
for nu0 in [0.0, 1e-3, 0.1]:
    v0 = x0 ** (1 / 3) * np.abs(special.jv(nu0, x0))
    say(f"  for comparison, nu={nu0}: max_x x^(1/3)|J_nu(x)| = {v0.max():.8f} at x = {x0[v0.argmax()]:.4f}"
        "  (Landau's constant is approached as nu -> 0)")
say()

# ---------------------------------------------------------------------------
say("E. Cross-term formula (5.3), direct quadrature in t with U_k from the three-term recurrence")
xt, wt = np.polynomial.legendre.leggauss(4000)
ph = (xt + 1) * np.pi / 2
wph = wt * np.pi / 2
t = np.cos(ph)
dens = (2 / np.pi) * np.sin(ph) ** 2


def U(k, t):
    u0, u1 = np.ones_like(t), 2 * t
    if k == 0:
        return u0
    for _ in range(k - 1):
        u0, u1 = u1, 2 * t * u1 - u0
    return u1


def cross_formula(k, l, D):
    Lam = 1.5 * D
    tot = 0j
    for j in range(min(k, l) + 1):
        mj = abs(k - l) + 2 * j
        tot += 1j ** mj * (mj + 1) * special.jv(mj + 1, Lam)
    return np.exp(1j * D / 2) * 2 / Lam * tot


emax = 0.0
for (k, l, D) in [(0, 0, 1.0), (0, 3, 2.5), (2, 5, -7.3), (4, 4, 13.0), (7, 2, 40.0), (9, 11, -95.0), (15, 15, 300.0)]:
    xv = (3 * t + 1) / 2
    num = np.sum(np.exp(1j * D * xv) * U(k, t) * U(l, t) * dens * wph)
    emax = max(emax, abs(num - cross_formula(k, l, D)))
say(f"  max |quadrature - right side of (5.3)| over 7 test cases: {emax:.2e}")
say()

# ---------------------------------------------------------------------------
say("F. Column sums and Lowdin bases for equally spaced clusters at gap 4.6 n^2 (Theorem C, Remark 5.5(b))")


def cross_matrix(etas, n):
    r = len(etas)
    X = np.zeros((r * n, r * n), complex)
    for i in range(r):
        for ip in range(r):
            if i == ip:
                continue
            D = etas[ip] - etas[i]
            for k in range(n):
                for l in range(n):
                    X[i * n + k, ip * n + l] = cross_formula(k, l, D)
    return X


for n in [1, 2, 3, 4, 6, 8, 12, 16]:
    g = 4.6 * n * n
    etas = g * np.arange(41)
    X = cross_matrix(etas, n)
    cs = np.abs(X).sum(axis=0).max()
    herm = np.abs(X - X.conj().T).max()
    say(f"  n={n:<3} r=41: max column sum = {cs:.4f}   (Hermitian defect {herm:.1e})")
xI = np.linspace(0, 1, 4001)
tI = (2 * xI - 1) / 3
for (n, r) in [(3, 5), (6, 4), (10, 3)]:
    g = 4.6 * n * n
    etas = g * np.arange(r)
    X = cross_matrix(etas, n)
    G = np.eye(r * n) + X
    ev, V = np.linalg.eigh(G)
    Gm = (V / np.sqrt(ev)) @ V.conj().T
    Ublk = np.array([np.exp(1j * etas[i] * xI) * U(k, tI) for i in range(r) for k in range(n)])
    basis = Gm.T @ Ublk
    say(f"  (n,r)=({n},{r}): eta={np.abs(X).sum(axis=0).max():.4f}, min eig G={ev.min():.4f}, "
        f"sup_I of Lowdin basis = {np.abs(basis).max():.4f}")
say()
say("done")
OUT.close()
