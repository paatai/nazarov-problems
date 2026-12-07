"""Hostile-audit numerics for constructor_A.md (evidence only, single-threaded).

1. eps_L = theta(L^2/2)^2 - 1 (Gershgorin constant), threshold, pi/3.17, the bound eps_L <= 4.05 e^{-L^2/2} for L >= 3.
2. Smallest eigenvalue of Gram matrices K(z_j, z_k) = exp(z_j conj(z_k) - |z_j|^2/2 - |z_k|^2/2) on n x n sections of
   y + L Z^2 (random shift y): comparison with Gershgorin, and behaviour at the critical spacing L^2 = pi (Seip-Wallsten:
   interpolating iff L^2 > pi, so the lower Riesz bound should stay positive for L^2 > pi and tend to 0 for L^2 <= pi).
3. Re-computation of every explicit numerical constant used in Cor. 2.6, Prop. 3.4, Cor. 3.5/3.6, Prop. 3.8, Cor. 3.9.
4. n_*(G) of Prop. 3.4 for a few G.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import math

import numpy as np
from mpmath import mp, mpf, exp as mexp, euler, loggamma, zeta as mzeta

mp.dps = 30
GAMMA = float(euler)


def theta(a):
    return sum(mexp(-a * j * j) for j in range(-60, 61))


def eps(L2):
    return theta(mpf(L2) / 2) ** 2 - 1


print("== 1. Gershgorin constant eps_L ==")
for L2 in [math.pi, 3.1663, 3.17, 3.2, 4.0, 9.0]:
    print(f"  L^2={L2:.5f}  eps_L={float(eps(L2)):.6f}")
lo, hi = mpf(3), mpf(4)
for _ in range(100):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if eps(mid) > 1 else (lo, mid)
print(f"  threshold eps_L=1 at L^2={float(hi):.7f};  pi/3.17={math.pi / 3.17:.5f};  pi/threshold={math.pi / float(hi):.5f}")
worst = max(float(eps(2 * a) * mexp(a)) for a in np.linspace(4.5, 60, 400))
print(f"  max_(a>=4.5) eps_(L^2=2a) * e^a = {worst:.5f}  (claimed <= 4.05 <= 4.1)")

print("\n== 2. Lattice Gram matrices: lambda_min on n x n sections of y + L Z^2 ==")
rng = np.random.default_rng(1)


def gram_min_eig(L2, n, y):
    L = math.sqrt(L2)
    j1, j2 = np.meshgrid(np.arange(n) - (n - 1) / 2, np.arange(n) - (n - 1) / 2)
    z = (L * (j1 + 1j * j2)).ravel() + y
    K = np.exp(np.outer(z, z.conj()) - 0.5 * np.abs(z)[:, None] ** 2 - 0.5 * np.abs(z)[None, :] ** 2)
    return np.linalg.eigvalsh(K)[0]


SIZES = (6, 12, 18, 24, 30, 40)
print("  L^2      1-eps_L   " + "  ".join(f"n={n:>3d}  " for n in SIZES))
for L2 in [2.9, 3.0, math.pi, 3.17, 3.3, 3.6, 4.0, 9.0]:
    y = complex(*rng.random(2))
    vals = [gram_min_eig(L2, n, y) for n in SIZES]
    g = 1 - float(eps(L2))
    print(f"  {L2:6.4f}  {g:+.5f}   " + "  ".join(f"{v:.2e}" for v in vals))
# translation invariance of the spectrum (Lemma 2.3, 'uniformity in y')
v1 = gram_min_eig(3.3, 12, 0.0)
v2 = gram_min_eig(3.3, 12, complex(0.37, 1.21))
print(f"  shift invariance check (L^2=3.3, n=12): {v1:.12f} vs {v2:.12f}")

print("\n== 3. Explicit constants ==")
zeta2 = math.pi ** 2 / 6
xs = np.linspace(-0.5, 0.5, 4001)
r = max(float((loggamma(1 + mpf(x)) + euler * x) / (x * x)) for x in xs if abs(x) > 1e-9)
print(f"  max phi(x)/x^2 on |x|<=1/2 = {r:.4f} (<= zeta(2)={zeta2:.4f})")
e3 = float(eps(9.0))
print(f"  Cor 2.6: eps_3={e3:.5f}; 2/(1-0.045)={2 / 0.955:.4f}<=2.1; pi^2/24={math.pi ** 2 / 24:.4f}<=0.42")
print(f"           (1) 2.6*eps_3={2.6 * e3:.4f}<=0.117; 4pi/9*(0.117+0.42)={4 * math.pi / 9 * 0.537:.4f}<=0.75;"
      f" 6.75/pi={6.75 / math.pi:.4f}<=2.2")
print(f"           (2) 10.4*3.36={10.4 * 3.36:.3f} < 144/4.1={144 / 4.1:.3f}")
c1 = 1.5 * math.log(2) + GAMMA / 2
print(f"  Prop 3.4: (3/2)log2+gamma/2={c1:.5f} (<1.33<=1.34); log2+gamma/2={math.log(2) + GAMMA / 2:.4f}<=0.99;"
      f" 0.99*4*pi={0.99 * 4 * math.pi:.3f}<=12.5; 4sqrt2={4 * math.sqrt(2):.3f}<=6")
print(f"            27/8 >= 2; e^(-9/8)={math.exp(-9 / 8):.4f}<1/2; sqrt(2.125)*2={2 * math.sqrt(2.125):.4f}<3;"
      f" 8.5<=9; (log2)^2+(4/e)(log2+1/2)/4={math.log(2) ** 2 + 4 / math.e * (math.log(2) + 0.5) / 4:.4f}<=0.92;"
      f" max y e^(-y/4)={4 / math.e:.4f}=4/e")
print(f"  Cor 3.5: 2.68+log2={2.68 + math.log(2):.4f}<=3.4")
a = 0.1
print(f"  Prop 3.8: 64pi/9={64 * math.pi / 9:.3f}<=23; pi^4 e^0.2/24={math.pi ** 4 * math.exp(0.2) / 24:.4f}<=5;"
      f" 1-e^-0.2={1 - math.exp(-0.2):.4f}<=1/2")
f = lambda a: a * (1 - a * a * math.exp(2 * a))
fp = lambda a: 1 - 3 * a * a * math.exp(2 * a) - 2 * a ** 3 * math.exp(2 * a)
print(f"  Cor 3.9: f(0.1)={f(0.1):.5f}>=0.096=2*0.04*1.2; min f' on [0,0.1]={min(fp(t) for t in np.linspace(0, 0.1, 101)):.4f}>0;"
      f" 8/(1-0.01e^0.2)^2={8 / (1 - 0.01 * math.exp(0.2)) ** 2:.4f}<=8.21")
# Lemma 3.3(b) bound check is done in code_A; here: Var log|b+zeta| by Monte Carlo at a few |b|
z = (rng.standard_normal(2_000_000) + 1j * rng.standard_normal(2_000_000)) / math.sqrt(2)
print("  MC Var log|b+zeta|: " + ", ".join(f"|b|={b}: {np.var(np.log(np.abs(b + z))):.4f}" for b in (0, 0.5, 1, 2, 5))
      + f"  (pi^2/24={math.pi ** 2 / 24:.4f})")

print("\n== 4. n_*(G) of Prop. 3.4 ==")
for G in [0.1, 1, 10, 100, 1e4]:
    n = 1
    ok = lambda n: G * (1 + n) * 32 * math.pi / 9 * math.exp(-9 * n / 8) <= 1 and 4 * G * G * (64 * math.pi / 9) ** 2 * math.exp(-9 * n / 8) <= 1
    while not all(ok(m) for m in range(n, n + 200)):
        n += 1
    print(f"  G={G:g}: n_*={n}")

print("\n== 5. Slopes and consistency ==")
print(f"  4pi/3.17 / 4 = {math.pi / 3.17:.5f};  Cor 4.4 threshold 8 sigma ||Lap h||_2 / A_+ with sigma^2=zeta(3)/(16 pi):"
      f" sigma={math.sqrt(float(mzeta(3)) / (16 * math.pi)):.5f}")
# Gaussian rate 8 pi lam^2/(zeta(3)||Lap h||_2^2) must not exceed the tilt bound 8.21 lam^2/(A_eta^2 eta^2);
# since ||Lap h||_2^2 >= pi eta^2 A_eta^2 it suffices that 8 pi/zeta(3) <= 8.21 pi.
print(f"  Gaussian vs tilt (Cor 3.9): 8pi/zeta(3)={8 * math.pi / float(mzeta(3)):.3f} <= 8.21pi={8.21 * math.pi:.3f}")
# Gaussian rate must dominate the Cor 2.6(2) lower bound: ||Lap h||_2^2 <= pi R0^2 G^2, so need pi/(3.36*9) <= 8/zeta(3)
print(f"  Gaussian vs Cor 2.6(2): pi/(3.36*9)={math.pi / (3.36 * 9):.4f} <= 8/zeta(3)={8 / float(mzeta(3)):.3f}")
