"""Numerical checks of the explicit constants in the paper (evidence only).

Run:  python3 check_constants.py      (single-threaded, about 10 seconds)

Sections:
  1. Proposition 3.2 (the datum of Theorem A): max of |grad phi|^2, and the
     values of grad phi, Lambda grad phi, grad u at the four maximum points,
     computed spectrally on a 96 x 96 grid that contains them.
  2. The rate of Theorem A: the exact first-order rate (3.1) at the four
     maximum points, and a finite-difference estimate from an independent
     integrating-factor RK4 time stepper of the critical SQG equation.
  3. Constants of Section 4 (Theorem B) by quadrature, and m_*.
  4. Constants of Section 5 (Theorem C): int chi_0 = 1, ||d_1 chi_0||^2 = 6/pi,
     C_0 = (27/4) sqrt(6/pi).
  5. Remark 3.3(c): the first-order threshold M_1 for f = sin x + c cos 2x.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import numpy as np
from scipy import integrate, optimize

PI = np.pi


def header(s):
    print("\n" + "=" * 72 + "\n" + s + "\n" + "=" * 72)


# ---------------------------------------------------------------------------
# Spectral tools on [0, 2pi)^2.  Convention: u = grad^perp Lambda^{-1} theta
# = (-R_2 theta, R_1 theta), R_j with symbol i k_j/|k|.
# ---------------------------------------------------------------------------
def wavenumbers(N):
    k = np.fft.fftfreq(N, d=1.0 / N)
    k1, k2 = np.meshgrid(k, k, indexing="ij")
    kk = np.sqrt(k1 ** 2 + k2 ** 2)
    return k1, k2, kk


def spectral_fields(th_hat, N):
    """Return grad theta, Lambda grad theta, grad u (as arrays)."""
    k1, k2, kk = wavenumbers(N)
    inv = np.where(kk > 0, 1.0 / np.where(kk > 0, kk, 1.0), 0.0)
    ifft = lambda a: np.real(np.fft.ifft2(a))
    g1, g2 = ifft(1j * k1 * th_hat), ifft(1j * k2 * th_hat)
    Lg1, Lg2 = ifft(kk * 1j * k1 * th_hat), ifft(kk * 1j * k2 * th_hat)
    psi_hat = inv * th_hat                       # Lambda^{-1} theta
    u1_hat, u2_hat = -1j * k2 * psi_hat, 1j * k1 * psi_hat
    du = np.empty((2, 2) + th_hat.shape)
    for i, ui in enumerate((u1_hat, u2_hat)):
        for j, kj in enumerate((k1, k2)):
            du[i, j] = ifft(1j * kj * ui)       # du[i, j] = d_j u_i
    return (g1, g2), (Lg1, Lg2), du


def f_datum(x):
    return np.sin(x) + 0.25 * np.cos(2 * x)


# ---------------------------------------------------------------------------
header("1. Proposition 3.2: the datum phi = f(x1) - f(x2), f = sin x + cos(2x)/4")
N = 96                                           # 12 | N: grid contains -pi/6, -5pi/6
x = 2 * PI * np.arange(N) / N
X1, X2 = np.meshgrid(x, x, indexing="ij")
phi = f_datum(X1) - f_datum(X2)
print("max phi = %.15f, min phi = %.15f   (claimed 2, -2)" % (phi.max(), phi.min()))
(g1, g2), (Lg1, Lg2), du = spectral_fields(np.fft.fft2(phi), N)
G2 = g1 ** 2 + g2 ** 2
print("max |grad phi|^2 on grid = %.15f   (claimed 27/8 = %.15f)" % (G2.max(), 27 / 8))
xf = np.linspace(0, 2 * PI, 200001)
fp2 = (np.cos(xf) * (1 - np.sin(xf))) ** 2
print("fine 1D grid: max f'^2 = %.12f at x = %.6f  (claimed 27/16 = %.12f at -pi/6 = %.6f mod 2pi)"
      % (fp2.max(), xf[fp2.argmax()], 27 / 16, 2 * PI - PI / 6))
pts = {"(-pi/6,-pi/6)": (N - N // 12, N - N // 12),
       "(-5pi/6,-5pi/6)": (N - 5 * N // 12, N - 5 * N // 12),
       "(-pi/6,-5pi/6)": (N - N // 12, N - 5 * N // 12),
       "(-5pi/6,-pi/6)": (N - 5 * N // 12, N - N // 12)}
for name, (a, b) in pts.items():
    g = np.array([g1[a, b], g2[a, b]])
    Lg = np.array([Lg1[a, b], Lg2[a, b]])
    A = du[:, :, a, b]
    print("%-16s |g|^2=%.12f  Lambda g - (4/3) g = (%.1e, %.1e)  grad u = [[%.12f, %.12f], [%.12f, %.12f]]"
          % (name, g @ g, *(Lg - 4 / 3 * g), A[0, 0], A[0, 1], A[1, 0], A[1, 1]))


# ---------------------------------------------------------------------------
header("2. Theorem A: rate d+/dt log||grad theta||_inf at t = 0 equals M/8 - 4/3")


def rates_at_Q(M):
    th_hat = np.fft.fft2(0.5 * M * phi)
    (h1, h2), (L1, L2), D = spectral_fields(th_hat, N)
    out = []
    for name, (a, b) in pts.items():
        g = np.array([h1[a, b], h2[a, b]])
        gam = np.sqrt(g @ g)
        e = g / gam
        r = -e @ D[:, :, a, b] @ e - e @ np.array([L1[a, b], L2[a, b]]) / gam
        out.append(r)
    return out


for M in (8.0, 32 / 3, 16.0, 32.0):
    r = rates_at_Q(M)
    print("M = %8.5f  rates at the four points: %s   max = %.12f   M/8-4/3 = %.12f"
          % (M, ", ".join("%.10f" % v for v in r), max(r), M / 8 - 4 / 3))


def sqg_step_factory(Ns):
    k1, k2, kk = wavenumbers(Ns)
    inv = np.where(kk > 0, 1.0 / np.where(kk > 0, kk, 1.0), 0.0)
    kmax = Ns // 3
    mask = ((np.abs(k1) < kmax) & (np.abs(k2) < kmax)).astype(float)
    ifft = lambda a: np.real(np.fft.ifft2(a))

    def nonlin(th_hat):
        psi = inv * th_hat
        u1, u2 = ifft(-1j * k2 * psi), ifft(1j * k1 * psi)
        t1, t2 = ifft(1j * k1 * th_hat), ifft(1j * k2 * th_hat)
        return -mask * np.fft.fft2(u1 * t1 + u2 * t2)

    def step(th_hat, dt):                         # integrating factor for Lambda
        E, E2 = np.exp(-kk * dt), np.exp(-kk * dt / 2)
        a = nonlin(th_hat)
        b = nonlin(E2 * (th_hat + dt / 2 * a))
        c = nonlin(E2 * th_hat + dt / 2 * b)
        d = nonlin(E * th_hat + dt * E2 * c)
        return E * th_hat + dt / 6 * (E * a + 2 * E2 * (b + c) + d)

    def gradnorm_at(th_hat, a, b):
        return np.hypot(ifft(1j * k1 * th_hat)[a, b], ifft(1j * k2 * th_hat)[a, b])

    return step, gradnorm_at


Ns = 48                                           # datum has degree 2; 12 | 48
step, gradnorm_at = sqg_step_factory(Ns)
xs = 2 * PI * np.arange(Ns) / Ns
Y1, Y2 = np.meshgrid(xs, xs, indexing="ij")
a0 = Ns - Ns // 12                                # grid index of -pi/6
for M in (8.0, 32 / 3, 16.0, 32.0):
    th0 = np.fft.fft2(0.5 * M * (f_datum(Y1) - f_datum(Y2)))
    est = []
    for h in (2e-4, 1e-4):
        nsteps = 20
        th = th0.copy()
        for _ in range(nsteps):
            th = step(th, h / nsteps)
        est.append((np.log(gradnorm_at(th, a0, a0)) - np.log(gradnorm_at(th0, a0, a0))) / h)
    rich = 2 * est[1] - est[0]
    print("M = %8.5f  time-stepped rate at (-pi/6,-pi/6): h=2e-4: %.8f  h=1e-4: %.8f  Richardson: %.8f  (M/8-4/3 = %.8f)"
          % (M, est[0], est[1], rich, M / 8 - 4 / 3))


# ---------------------------------------------------------------------------
header("3. Section 4 (Theorem B): quadratures and m_*")
ell = 0.7
val = integrate.quad(lambda r: (1 - ell ** 2 / r ** 2) * r ** -2, ell, np.inf)[0] * 2 * PI
print("int (2s-s^2)|z|^-3 dz = %.12f   (claimed 2pi*2/(3 ell) = %.12f)" % (val, 2 * PI * 2 / (3 * ell)))
v1 = integrate.quad(lambda t: abs(4 - 3 * t) * t ** -4, 1, 4 / 3)[0]
v2 = integrate.quad(lambda t: abs(4 - 3 * t) * t ** -4, 4 / 3, np.inf)[0]
print("int_1^inf |4-3t| t^-4 dt = %.12f + %.12f = %.12f   (claimed 11/96 + 27/96 = 19/48 = %.12f)"
      % (v1, v2, v1 + v2, 19 / 48))
print("int_0^2pi |cos| = %.12f (4),  int_0^2pi |sin cos| = %.12f (2),  int_0^2pi sin^2 = %.12f (pi)"
      % (integrate.quad(lambda p: abs(np.cos(p)), 0, 2 * PI, limit=200)[0],
         integrate.quad(lambda p: abs(np.sin(p) * np.cos(p)), 0, 2 * PI, limit=200)[0],
         integrate.quad(lambda p: np.sin(p) ** 2, 0, 2 * PI)[0]))
A, m = 1.3, 0.4
res = optimize.minimize_scalar(lambda l: -(2 * A ** 2 / (3 * l) - 19 * A * m / (12 * PI * l ** 2)),
                               bounds=(1e-3, 50), method="bounded")
print("max_ell [2A^2/(3ell) - 19Am/(12 pi ell^2)] = %.12f   (claimed (4pi/57) A^3/m = %.12f)"
      % (-res.fun, 4 * PI / 57 * A ** 3 / m))
a_, b_ = 0.9, 0.35
res = optimize.minimize_scalar(lambda r: a_ * np.sqrt(r) + b_ / r, bounds=(1e-4, 100), method="bounded")
print("min_rho [a sqrt(rho) + b/rho] = %.12f   (claimed 3 2^(-2/3) a^(2/3) b^(1/3) = %.12f)"
      % (res.fun, 3 * 2 ** (-2 / 3) * a_ ** (2 / 3) * b_ ** (1 / 3)))
mstar = (2 * PI ** 1.5 / (171 * np.sqrt(3))) ** (2 / 3)
D_needed = 6 * np.sqrt(3) / np.sqrt(PI) * np.sqrt(mstar)
print("m_* = %.10f ; at m = m_*: (4pi/57)/m = %.12f and 6 sqrt(3/pi) sqrt(m) = %.12f (must agree)"
      % (mstar, 4 * PI / 57 / mstar, D_needed))
zz = np.linspace(0.05, 3, 7)
print("int_R (z1^2+z2^2)^(-3/2) dz2 * z1^2 / 2 =",
      ", ".join("%.10f" % (integrate.quad(lambda s: (z ** 2 + s ** 2) ** -1.5, -np.inf, np.inf)[0] * z ** 2 / 2) for z in zz))
Lc = 2000.0                                       # tail: int_L^inf (1-cos s)/s^2 = 1/L + O(L^-2)
print("int_R (1-cos s)/s^2 ds / pi = %.8f"
      % (2 * (integrate.quad(lambda s: (1 - np.cos(s)) / s ** 2, 0, Lc, limit=4000)[0] + 1 / Lc) / PI))
ph = np.linspace(0, 2 * PI, 100001)
dK = np.array([3 * np.cos(ph) * np.sin(ph), 3 * np.sin(ph) ** 2 - 1, 1 - 3 * np.cos(ph) ** 2])
print("max |d_j K_i| |z|^3 over angles = %.12f   (claimed bound 2)" % np.abs(dK).max())


# ---------------------------------------------------------------------------
header("4. Section 5 (Theorem C): chi_0 = (3/pi)(1-|x|^2)_+^2")
I0 = integrate.quad(lambda r: 3 / PI * (1 - r * r) ** 2 * r, 0, 1)[0] * 2 * PI
I1 = 0.5 * integrate.quad(lambda r: (12 / PI * r * (1 - r * r)) ** 2 * r, 0, 1)[0] * 2 * PI
print("int chi_0 = %.12f (1),   ||d_1 chi_0||^2 = %.12f   (6/pi = %.12f)" % (I0, I1, 6 / PI))
k0 = np.sqrt(6 / PI)
d, H = 1e-3, 5.0
res = optimize.minimize_scalar(lambda r: r * H + k0 * d / r ** 2, bounds=(1e-6, 10), method="bounded")
print("min_r [rH + kappa_0 delta/r^2] = %.12f  (claimed ((27/4) kappa_0 delta H^2)^(1/3) = %.12f)"
      % (res.fun, (27 / 4 * k0 * d * H ** 2) ** (1 / 3)))
print("C_0 = (27/4) sqrt(6/pi) = %.10f ;  64/sqrt(pi) = %.10f" % (27 / 4 * k0, 64 / np.sqrt(PI)))


# ---------------------------------------------------------------------------
header("5. Remark 3.3(c): M_1 for f = sin x + c cos 2x")
xg = np.linspace(0, 2 * PI, 2 ** 16, endpoint=False)


def M1(c):
    f = np.sin(xg) + c * np.cos(2 * xg)
    fp = np.cos(xg) - 2 * c * np.sin(2 * xg)
    i = np.argmax(np.abs(fp))
    xi = optimize.newton(lambda t: -np.sin(t) - 4 * c * np.cos(2 * t), xg[i])   # f''(xi) = 0
    fp_xi = np.cos(xi) - 2 * c * np.sin(2 * xi)
    Lf = np.sin(xi) + 2 * c * np.cos(2 * xi)
    dLf = np.cos(xi) - 4 * c * np.sin(2 * xi)
    if Lf >= 0:
        return np.inf
    return (f.max() - f.min()) * dLf / (fp_xi * (-Lf))


print("M_1(1/4) = %.12f   (32/3 = %.12f)" % (M1(0.25), 32 / 3))
res = optimize.minimize_scalar(M1, bounds=(0.05, 0.6), method="bounded")
print("min_c M_1(c) = %.6f at c = %.6f" % (res.fun, res.x))
