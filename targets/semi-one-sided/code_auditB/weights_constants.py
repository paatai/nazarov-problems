"""Hostile audit B: independent checks (evidence only) of the explicit weights and of every numerical constant in
constructor_B.md (Lemma 2.1, Proposition 3.1, Theorem 1, Corollary 4.3, Theorem 2).

Run: OMP_NUM_THREADS=1 python3 weights_constants.py
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import math

import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 30
ok = True


def rep(name, cond, detail=""):
    global ok
    ok &= bool(cond)
    print(f"{'PASS' if cond else 'FAIL'}  {name}: {detail}")


# ---------------------------------------------------------------- identities
ph = sp.symbols("phi", real=True)
expr = sp.re(sp.expand((1 + sp.exp(sp.I * ph)) ** 2))
diff = sp.simplify(sp.expand_trig(expr - 2 * sp.cos(ph) * (1 + sp.cos(ph))))
rep("Re(1+e^{i phi})^2 = 2 cos phi (1+cos phi) (sympy)", diff == 0, str(diff))

# min over |w|<=beta of Re(1+w)^2 = (1-beta)^2 for beta<=1/2 (harmonic: on |w|=beta, 1+2 beta c+beta^2(2c^2-1))
c = sp.symbols("c", real=True)
b = sp.Rational(1, 2)
f = 1 + 2 * b * c + b**2 * (2 * c**2 - 1)
rep("Re(1+w)^2 on |w|=1/2 equals 3/4+c+c^2/2", sp.simplify(f - (sp.Rational(3, 4) + c + c**2 / 2)) == 0)
rep("its minimum over c in [-1,1] is 1/4 (at c=-1)", sp.simplify(f.subs(c, -1)) == sp.Rational(1, 4)
    and sp.solve(sp.diff(f, c), c) == [-1])

# Fejer: sum_{k=1}^{m-1} k(1-k/m) = (m^2-1)/6
m_ = sp.symbols("m", positive=True, integer=True)
k_ = sp.symbols("k", positive=True, integer=True)
S = sp.simplify(sp.summation(k_ * (1 - k_ / m_), (k_, 1, m_ - 1)))
rep("sum_{k<m} k(1-k/m) = (m^2-1)/6", sp.simplify(S - (m_**2 - 1) / 6) == 0, str(S))

# ---------------------------------------------------------------- Theorem 1 weight, general alpha
rng = np.random.default_rng(1)
for M in (1, 2, 3, 5, 8):
    for alpha in (0.0, 0.137, rng.random()):
        mu = 1.0
        s = np.linspace(0, 1, 400001)
        z = np.exp(2j * np.pi * s)
        w = np.exp(-2j * np.pi * alpha) * z**M
        Phi = -(mu / 8) * (1 + w) ** 2
        comb = np.cos(2 * np.pi * (M * s - alpha)) > 0
        rep(f"Thm1 boundary M={M} alpha={alpha:.3f}",
            Phi.real[comb].min() >= -mu / 2 - 1e-13 and Phi.real[~comb].min() >= -1e-13,
            f"min on comb {Phi.real[comb].min():.6f} (claim >= -0.5), min off comb {Phi.real[~comb].min():.1e} (claim >= 0)")
        dPhi = -(mu / 4) * (1 + w) * np.exp(-2j * np.pi * alpha) * M * z ** (M - 1)
        rep(f"Thm1 sup|Phi'| M={M} alpha={alpha:.3f}", np.abs(dPhi).max() <= mu * M / 2 + 1e-12,
            f"max on |z|=1 (= sup on closed disc) {np.abs(dPhi).max():.6f} vs mu M/2 = {mu*M/2}")
        # sup Re Phi on |z| <= 2^{-1/M}: harmonic, so on the circle |z| = r0
        r0 = 2 ** (-1 / M)
        t = np.linspace(0, 1, 200001)
        wr = np.exp(-2j * np.pi * alpha) * (r0 * np.exp(2j * np.pi * t)) ** M
        sup_in = (-(mu / 8) * (1 + wr) ** 2).real.max()
        rep(f"Thm1 centre M={M} alpha={alpha:.3f}", sup_in <= -mu / 32 + 1e-13,
            f"sup Re Phi on |z|<=r0: {sup_in:.8f} vs -mu/32 = {-mu/32:.8f}")

# ---------------------------------------------------------------- Corollary 4.3 (Fejer weight)
ells = [1.0, 0.9, 0.77, 0.5, 1 / 3, 0.3, 0.25, 0.2, 0.15, 0.125, 0.1]
for ell in ells:
    m = math.ceil(6 / ell**2)
    gam = math.sin(math.pi * ell / 2) ** 2
    rep(f"Cor4.3 l={ell:.4f}: gamma>=l^2 and m*gamma>=6", gam >= ell**2 - 1e-15 and m * gam >= 6 - 1e-12,
        f"gamma={gam:.5f}, l^2={ell**2:.5f}, m={m}, m*gamma={m*gam:.4f}")
    ss = np.linspace(-0.5, 0.5, 2000001)
    with np.errstate(divide="ignore", invalid="ignore"):
        Fm = np.where(np.abs(ss) < 1e-14, float(m), np.sin(np.pi * m * ss) ** 2 / (m * np.sin(np.pi * ss) ** 2))
    psi = (Fm - 1 / (m * gam)) / (2 * m)
    off = np.abs(ss) >= ell / 2
    rep(f"Cor4.3 l={ell:.4f}: psi<=0 off I, psi<=1/2", psi[off].max() <= 1e-14 and psi.max() <= 0.5 + 1e-14,
        f"max off I {psi[off].max():.2e}, max {psi.max():.6f}")
    # Re Psi = P[psi] >= 1/(12m) on |z|<=1/2 (harmonic => min on |z|=1/2); Psi is a polynomial
    kk = np.arange(1, m)
    ck = (1 - kk / m) / m
    c0 = (1 - 1 / (m * gam)) / (2 * m)
    th = np.linspace(0, 2 * np.pi, 8 * m + 4001, endpoint=False)
    zz = 0.5 * np.exp(1j * th)
    # Horner evaluation of sum ck z^k
    val = np.zeros_like(zz)
    for cc in ck[::-1]:
        val = (val + cc) * zz
    rePsi = c0 + val.real
    rep(f"Cor4.3 l={ell:.4f}: Re Psi >= 1/(12m) on |z|=1/2", rePsi.min() >= 1 / (12 * m) - 1e-15,
        f"min {rePsi.min():.4e} vs {1/(12*m):.4e}")
    dsum = float(np.sum(kk * ck))
    rep(f"Cor4.3 l={ell:.4f}: sup|Psi'| <= m/6", dsum <= m / 6 + 1e-12, f"{dsum:.4f} vs {m/6:.4f}")

# ---------------------------------------------------------------- scalar constants
mpf = mp.mpf
rep("Lemma2.1: (e^d-1)/d <= 1.07 for d<=1/8", (mp.e ** mpf("0.125") - 1) / mpf("0.125") <= mpf("1.07"),
    f"{(mp.e**mpf('0.125')-1)/mpf('0.125')}")
tau = mpf("1.07") * mpf("0.25") / (1 - mpf("1.07") * mpf("0.25"))
rep("Lemma2.1: tau <= 0.366", tau <= mpf("0.366"), f"tau={tau}")
harn = (1 + mpf("0.366")) / (1 - mpf("0.366"))
rep("Lemma2.1: (1+tau)/(1-tau) <= 2.16", harn <= mpf("2.16"), f"{harn}")
rep("Lemma2.1: sqrt(2.16) < 1.47", mp.sqrt(mpf("2.16")) < mpf("1.47"), f"{mp.sqrt(mpf('2.16'))}")
rep("Prop3.1: 1.47*68 < 100", mpf("1.47") * 68 < 100, f"{mpf('1.47')*68}")
rep("Prop3.1: 1.07*kappa = 0.2675 <= 0.27", mpf("1.07") / 4 <= mpf("0.27"))
# 1-s >= 4^{-s} on [0,1/2]
sgrid = np.linspace(0, 0.5, 100001)
rep("Prop3.1: 1-s >= 4^{-s} on [0,1/2]", np.all(1 - sgrid >= 4.0 ** (-sgrid) - 1e-15))
rep("Thm1: 2^9*100 = 51200", 2**9 * 100 == 51200)
rep("Thm1: 1/16 - 0.27/9 >= 1/32", mpf(1) / 16 - mpf("0.27") / 9 >= mpf(1) / 32, f"{mpf(1)/16-mpf('0.27')/9}")
from fractions import Fraction as Fr

rep("Cor4.3: 0.27*(1/3)/3 = 0.03 and 1/6-0.03 >= 1/8 (exact rationals)",
    Fr(27, 100) / 9 == Fr(3, 100) and Fr(1, 6) - Fr(3, 100) >= Fr(1, 8), f"1/6-0.03 = {float(Fr(1,6)-Fr(3,100)):.5f}")
rep("Thm1: sqrt2*51200 < 7.25e4", mp.sqrt(2) * 51200 < mpf("7.25e4"), f"{mp.sqrt(2)*51200}")

# Theorem 2 constants
C1 = 1024 * mp.log(51200)
rep("Thm2 q=1: 1024 log 51200 ~ 1.11e4 and < 1.12e4", C1 < mpf("1.12e4") and abs(C1 - mpf("1.11e4")) < 100, f"{C1}")
worst = mpf(0)
for q in range(1, 201):
    lq = Fr(1, 2 * q)
    m = math.ceil(Fr(6) / lq**2)
    assert m == 24 * q * q
    Cq = 6144 * q**2 * (mp.log(100) + 576 * q**4 * mp.log(8))
    worst = max(worst, Cq / q**6)
rep("Thm2: m = ceil(6/l^2) = 24 q^2 for l = 1/(2q), and 6144 q^2 log(100*8^{576 q^4}) < 7.4e6 q^6 (q<=200)",
    worst < mpf("7.4e6"), f"max ratio {worst}")
rep("Thm2: 32 log C0 / theta with theta = 1/(192 q^2) gives 6144 q^2 log C0", 32 * 192 == 6144)
# limit of the ratio as q -> infinity: 6144*576*log 8
rep("Thm2: large-q limit 6144*576*log 8 < 7.4e6", 6144 * 576 * mp.log(8) < mpf("7.4e6"), f"{6144*576*mp.log(8)}")

print("ALL PASS" if ok else "SOME CHECK FAILED")
