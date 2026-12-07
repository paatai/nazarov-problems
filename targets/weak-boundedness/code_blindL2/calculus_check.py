"""Reduced-scale evidence for Lemma R1 / R2 bookkeeping (blind_reconstruction_L2_R.md, Sections 3-4).

Real parameters (M >= 24, n >= 2^10) are far out of reach; here M = 9, n = 2 (scales 2^-9, 2^-18), grid h = 2^-22 on I.
Arbitrary test martingale theta(s1,s2) in [0,1] and lambda_1 = 1, lambda_2 = s1 (F_1-measurable).
Checks:  B(1_I, theta 1_I) ~ (4/pi) E[sum lambda_i d_i];  B(theta 1_I, theta 1_I) ~ (8/pi) E[sum lambda_i theta_{i-1} d_i];
         the same on a level-1 node; and |B^eps(1_J, theta 1_J)|/|J|, |B^eps(1_J,1_J)|/|J| on random intervals J.
The predicted errors at M = 9 are O(n 2^{-M}) times moderate constants (not small), so agreement to a few percent is expected.
"""
import numpy as np

M, n = 9, 2
LOGH = 22
N = 2 ** LOGH
h = 1.0 / N
k = np.arange(N, dtype=np.int64)
t = -0.5 + (k + 0.5) * h
xint = ((k + N // 2) % N)  # floor(frac(t) * 2^22)


def digit(pos):
    return (xint >> (LOGH - pos)) & 1


def sgn(i):
    b1, b2 = digit(M * i + 1), digit(M * i + 2)
    return np.where(b1 == b2, 1, -1)


s1, s2 = sgn(1), sgn(2)


def theta_fun(a, b):
    return 0.5 + 0.3 * a + (0.15 + 0.05 * a) * b


theta = theta_fun(s1, s2)
theta0 = 0.5
theta1 = 0.5 + 0.3 * s1
d1 = 0.3 * np.ones(N)
d2 = 0.15 + 0.05 * s1
lam1 = np.ones(N)
lam2 = s1.astype(float)

# profile g = omega * 1_[3/4,7/4], omega a normalised bump on (-1/8,1/8)
zz = np.linspace(-0.125, 0.125, 20001)[1:-1]
om = np.exp(-1.0 / (1 - (zz / 0.125) ** 2))
om /= np.trapezoid(om, zz)
cdf = np.concatenate([[0.0], np.cumsum((om[1:] + om[:-1]) / 2 * np.diff(zz))])


def g(x):
    # g(x) = int_{3/4}^{7/4} omega(x-u) du = W(x-3/4) - W(x-7/4), W = cdf of omega
    def W(y):
        return np.interp(y, zz, cdf, left=0.0, right=1.0)
    return W(x - 0.75) - W(x - 1.75)


_kcache = {}


def kernel_fft(i, eps):
    key = (i, eps)
    if key not in _kcache:
        if len(_kcache) > 6:
            _kcache.clear()
        L = 2 * N
        j = np.arange(L)
        s = np.abs(np.where(j < N, j, j - L) * h)
        ker = np.zeros(L)
        sup = s < 2.0 ** (1 - M * i)
        ker[sup] = 2.0 ** (M * i) * g(2.0 ** (M * i) * s[sup]) * (s[sup] > eps)
        _kcache[key] = np.fft.rfft(ker)
    return _kcache[key]


def kappa_conv(f, i, eps=0.0):
    """(kappa_i^eps * f)(t_k) by FFT, kappa_i(s) = 2^{Mi} g(2^{Mi}|s|) 1_{|s|>eps}."""
    L = 2 * N
    F = np.fft.rfft(np.concatenate([f, np.zeros(N)]))
    return np.fft.irfft(F * kernel_fft(i, eps), L)[:N] * h


def smooth_lambda(lam, i):
    if i == 1:
        return lam
    w = 2.0 ** (3 - M * i)
    L = 2 * N
    j = np.arange(L)
    s = np.where(j < N, j, j - L) * h
    rho = np.where(np.abs(s) < w, np.exp(-1.0 / np.maximum(1 - (s / w) ** 2, 1e-300)), 0.0)
    rho /= rho.sum() * h
    # periodic convolution (lambda is 1-periodic): circular FFT of length N
    rhoN = np.where(np.abs(np.where(k < N // 2, k, k - N) * h) < w,
                    np.exp(-1.0 / np.maximum(1 - ((np.where(k < N // 2, k, k - N) * h) / w) ** 2, 1e-300)), 0.0)
    rhoN /= rhoN.sum() * h
    return np.fft.irfft(np.fft.rfft(lam) * np.fft.rfft(rhoN), N) * h


Lam = [smooth_lambda(lam1, 1), smooth_lambda(lam2, 2)]
c = [np.cos(2 * np.pi * 2.0 ** (M * i) * t) for i in (1, 2)]


def Bform(f, fp, eps=0.0):
    tot = 0.0
    for idx, i in enumerate((1, 2)):
        a = Lam[idx] * c[idx]
        tot += np.sum(a * fp * kappa_conv(f, i, eps)) * h + np.sum(a * f * kappa_conv(fp, i, eps)) * h
    return tot


one = np.ones(N)
B1 = Bform(one, theta)
B2 = Bform(theta, theta)
pred1 = 4 / np.pi * (np.mean(lam1 * d1) + np.mean(lam2 * d2))
pred2 = 8 / np.pi * (np.mean(lam1 * theta0 * d1) + np.mean(lam2 * theta1 * d2))
print(f"J = I:  B(1,theta) = {B1:.5f}  predicted (4/pi)E[sum lam d] = {pred1:.5f}")
print(f"J = I:  B(theta,theta) = {B2:.5f}  predicted (8/pi)E[sum lam theta_(i-1) d] = {pred2:.5f}")

# level-1 node: digits 1..M+2 fixed; take frac(t) in [0, 2^-(M+2))  -> t in [0, 2^-(M+2))
node = (t >= 0) & (t < 2.0 ** -(M + 2))
J = node.astype(float)
BJ = Bform(J, theta * J)
predJ = 4 / np.pi * J.sum() * h * np.mean((lam2 * d2)[node])
print(f"level-1 node |J|={J.sum()*h:.3e}: B(1_J,theta 1_J)/|J| = {BJ/(J.sum()*h):.5f}  predicted {predJ/(J.sum()*h):.5f}")

rng = np.random.default_rng(0)
worst2, worst3 = 0.0, 0.0
for trial in range(40):
    ell = 10 ** rng.uniform(-5.2, 0)
    a0 = rng.uniform(-0.5, 0.5 - ell)
    Jm = ((t >= a0) & (t < a0 + ell)).astype(float)
    eps = [0.0, 10 ** rng.uniform(-6.5, -2)][trial % 2]
    v2 = abs(Bform(Jm, theta * Jm, eps)) / ell
    v3 = abs(Bform(Jm, Jm, eps)) / ell
    worst2, worst3 = max(worst2, v2), max(worst3, v3)
print(f"random intervals (40): max |B^eps(1_J,theta 1_J)|/|J| = {worst2:.3f} (proved <= 18.7),"
      f" max |B^eps(1_J,1_J)|/|J| = {worst3:.3f} (proved <= 31.8)")
