# Curated by Paata Ivanisvili
# Numerical check of the construction in Theorem M (constructor_A2.md), dimension 1.
# theta_{i+1}(x) = Phi(M_{i+1} x, theta_i(x)), Phi(u,t) = int_0^t rho(u-s) ds.
# Checks: (1) the Wiener norm of theta_2 is at most B_2 = ||theta_1|| + sum_m ||c_m(theta_1)||, which does
# not depend on M_2, and tends to B_2 as M_2 grows (the translated copies separate); (2) the low-frequency
# part (|xi| <= M_2/2) of theta_2 - theta_1 is small and decreases in M_2; (3) |S_2|/|S_1| is at most about 4r;
# (4) for the set {theta_2 >= 1/2} the integral over |xi| <= N stays near ||theta_1|| up to N about M_2/2,
# while for an interval it grows like (4/pi^2) ln N.
import numpy as np

r = 1 / 20
n = 2**24
L = 8.0
h = L / n
x = -L / 2 + h * np.arange(n)

v = np.linspace(-r, r, 20001)
with np.errstate(divide="ignore", over="ignore"):
    b = np.where(np.abs(v) < r, np.exp(-1 / (1 - (v / r) ** 2)), 0.0)
cum = np.concatenate([[0.0], np.cumsum((b[1:] + b[:-1]) / 2)])
cum /= cum[-1]

def P(y):
    fl = np.floor(y + 0.5)
    return fl + np.interp(y - fl, v, cum, left=0.0, right=1.0)

def Phi(u, t):
    return P(u) - P(u - t)

def smoothstep(y):
    f = lambda s: np.where(s > 0, np.exp(-1 / np.maximum(s, 1e-300)), 0.0)
    return f(y) / (f(y) + f(1 - y))

theta0 = smoothstep(2 - np.abs(x))

def spec(f):
    # |hat f| at the frequencies m/L, and the frequencies
    F = np.abs(np.fft.fftshift(np.fft.fft(f))) * h
    xi = np.fft.fftshift(np.fft.fftfreq(n, d=h))
    return xi, F

def norm(f, N=None):
    xi, F = spec(f)
    if N is not None:
        F = F[np.abs(xi) <= N]
    return F.sum() / L

M1 = 16
theta1 = Phi(M1 * x, theta0)
s1 = np.mean((theta1 > 1e-9) & (theta1 < 1 - 1e-9)) * L
print("||theta0||_A = %.3f, ||theta1||_A = %.3f, |S1| = %.4f" % (norm(theta0), norm(theta1), s1))
rho_hat = lambda m: np.sum(np.where(np.abs(v) < r, b, 0) * np.exp(-2j * np.pi * m * v)) / np.sum(b)
B2 = norm(theta1)
for m in range(1, 400):
    c = rho_hat(m) * (1 - np.exp(-2j * np.pi * m * theta1)) / (2j * np.pi * m)
    B2 += 2 * norm(c)
    if m > 20 and abs(rho_hat(m)) < 1e-12:
        break
print("B_2 = %.3f (m up to %d)" % (B2, m))
for M2 in (128, 512, 2048, 8192):
    theta2 = Phi(M2 * x, theta1)
    s2 = np.mean((theta2 > 1e-9) & (theta2 < 1 - 1e-9)) * L
    low = norm(theta2 - theta1, M2 / 2)
    print("M2 = %5d: ||theta2||_A = %.3f, low part of theta2-theta1 = %.5f, |S2|/|S1| = %.3f"
          % (M2, norm(theta2), low, s2 / s1))
interval = (np.abs(x) <= 1.5).astype(float)
W2 = (Phi(8192 * x, theta1) >= 0.5).astype(float)
for N in (8, 32, 128, 512, 2048, 4000, 16000):
    print("N = %4d: interval %.3f, (4/pi^2) ln N = %.3f, set from 2 steps (M1=16, M2=8192) %.3f"
          % (N, norm(interval, N), 4 / np.pi**2 * np.log(N), norm(W2, N)))
