# Curated by Paata Ivanisvili
"""Audit check (evidence only) of (1.4), (1.6) and of the equivariance of the integer flow g of constructor_A.md.
sigma is computed from the theta series (not from the truncated product used by the constructor):
  sigma(z) = (a/pi) exp(z^2/2) theta_1(pi z/a | q=e^{-pi}) / theta_1'(0),  a = sqrt(pi)   (eta(a) = a).
The white noise is replaced by independent Gaussians on a Lambda-periodic grid; (1.6) is then an exact identity of finite sums."""
import mpmath as mp, random, cmath, math
mp.mp.dps = 60
a = mp.sqrt(mp.pi); q = mp.e**(-mp.pi)
def th1(u): return 2*mp.nsum(lambda n: (-1)**int(n)*q**((n+mp.mpf(1)/2)**2)*mp.sin((2*n+1)*u), [0, 60], method='direct')
th1p0 = 2*sum((-1)**n*(2*n+1)*q**((n+mp.mpf(1)/2)**2) for n in range(60))
def sigma(z): return a/mp.pi*mp.exp(z*z/2)*th1(mp.pi*z/a)/th1p0
random.seed(5)
rz = lambda R: mp.mpc(random.uniform(-R, R), random.uniform(-R, R))
# (1.4)
worst = 0
for _ in range(12):
    p, r = random.randint(-3, 3), random.randint(-3, 3)
    w = a*mp.mpc(p, r); z = rz(2); eps = 1 if p % 2 == 0 and r % 2 == 0 else -1
    lhs = sigma(z+w); rhs = eps*sigma(z)*mp.exp(mp.conj(w)*z+abs(w)**2/2)
    worst = max(worst, abs(lhs/rhs-1))
print("(1.4): worst relative error", mp.nstr(worst, 3), "; sigma'(0) =", mp.nstr(mp.diff(sigma, 0), 15))
# (1.6)
def s(w):
    v = sigma(w); return v/abs(v)
def K(z, w, twist=True): return (s(w) if twist else 1)*mp.exp(z*mp.conj(w)-abs(w)**2/2)/mp.sqrt(mp.pi)
m = 3
grid = [a*mp.mpc((i+mp.mpf('0.37'))/m, (j+mp.mpf('0.61'))/m) for i in range(-6, 6) for j in range(-6, 6)]   # subset Y of a Lambda-periodic grid
om = a*mp.mpc(2, -1)
noise = [mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in grid]
for twist in (True, False):
    worst = 0; phases = []
    for _ in range(4):
        z = rz(2)
        left = sum(K(z, w, twist)*n for w, n in zip(grid, noise))/sigma(z)                   # M_Y[V^om](z): noise at w+om moved to w
        right = sum(K(z+om, w+om, twist)*n for w, n in zip(grid, noise))/sigma(z+om)         # M_{Y+om}[V](z+om)
        worst = max(worst, abs(right/left-1))
    print("(1.6) with the phase s(w)" if twist else "(1.6) WITHOUT the phase s(w)", ": worst relative error", mp.nstr(worst, 3))
