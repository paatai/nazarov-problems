# Curated by Paata Ivanisvili
# N213, P2, blind reconstruction: numerical tests of S1 (n = 1) and S2.
import numpy as np
from math import factorial, log, pi as PI
from scipy.optimize import minimize
from scipy.special import jv
rng = np.random.default_rng(3)

# ---------------- S1, n = 1.  R = sum c_k psi_k, psi_k = He_k(x) e^{-x^2/4}/(k! sqrt(2 pi))^{1/2}.
# |e^{i tau Lap} R|^2 (x) = (1/l)|sum c_k e^{-i k theta} psi_k(x/l)|^2, theta = arctan(tau), l = (1+tau^2)^{1/2}.
x = np.linspace(-16, 16, 3201); dx = x[1] - x[0]


def psis(K):
    H = [np.ones_like(x), x.copy()]
    for k in range(1, K): H.append(x * H[k] - k * H[k - 1])
    return np.array([H[k] * np.exp(-x * x / 4) / np.sqrt(factorial(k) * np.sqrt(2 * PI)) for k in range(K + 1)])


def ent(phi):
    r = np.abs(phi) ** 2; return -np.sum(r * np.log(np.maximum(r, 1e-300))) * dx


def check_free_evolution():
    PS = psis(3); c = np.array([.5, .3j, -.6, .2]); c = c / np.linalg.norm(c); L = 400; m = 2 ** 16
    X = (np.arange(m) - m // 2) * (2 * L / m); H = [np.ones_like(X), X.copy()]
    for k in range(1, 3): H.append(X * H[k] - k * H[k - 1])
    R = sum(c[k] * H[k] * np.exp(-X * X / 4) / np.sqrt(factorial(k) * np.sqrt(2 * PI)) for k in range(4))
    xi = 2 * PI * np.fft.fftfreq(m, 2 * L / m)
    for tau in (0.7, 3.0):
        U = np.fft.ifft(np.fft.fft(R) * np.exp(-1j * tau * xi ** 2)); r = np.abs(U) ** 2
        s1 = -np.sum(r * np.log(np.maximum(r, 1e-300))) * 2 * L / m
        th = np.arctan(tau); s2 = .5 * log(1 + tau ** 2) + ent((c * np.exp(-1j * np.arange(4) * th)) @ PS)
        print("   check of the formula for S_tau at tau=%.1f: FFT %.10f, formula %.10f" % (tau, s1, s2))


def gap(c, sig, PS, q=241):
    K = len(c) - 1; c = c / np.linalg.norm(c); k = np.arange(K + 1)
    ph = (np.arange(q) + .5) / q * PI - PI / 2; tau = sig * np.tan(ph); th = np.arctan(tau)
    lhs = log(1 + sig) + np.mean([ent((c * np.exp(-1j * k * t)) @ PS) for t in th])
    d = np.zeros(K + 2, complex)
    for j in range(K + 1):
        if j: d[j - 1] += .5 * np.sqrt(j) * c[j]
        d[j + 1] -= .5 * np.sqrt(j + 1) * c[j]
    g = np.sum(np.abs(d) ** 2); return ent(c @ PS) + log(1 + 4 * sig * g) - lhs


print("S1 (n=1):"); check_free_evolution()
PS = psis(5)
print("   Gaussian, sigma=.3,1,4: right side - left side:", ["%.1e" % gap(np.eye(6)[0] + 0j, s, PS) for s in (.3, 1, 4)])
for sig in (0.02, 0.2, 1.0, 5.0):
    v = [gap(rng.normal(size=6) + 1j * rng.normal(size=6) * (t % 2), sig, PS) for t in range(60)]
    fun = lambda z: gap(z[:6] + 1j * z[6:], sig, PS, 61)
    best = min(minimize(fun, rng.normal(size=12), method="BFGS", options=dict(maxiter=60)).fun for _ in range(4))
    print("   sigma=%5.2f: smallest (right - left) in 60 random cases %.4f, after minimisation %.2e" % (sig, min(v), best), flush=True)

# ---------------- S2: f(x) = |x|^{2m} j(|x|), j(s) = s^{-l}J_l(s), l = n/2-1+m, spectrum on |xi| = 1.
print("S2: quotient Q = int|f|^{p-2}f(-Lap f)/int|f|^p,  1/(1+2p mu), 1/(p-1); Q by the identity and directly by int |grad f|^2 |f|^{p-2}")


def Q(n, m, p):
    l = n / 2 - 1 + m; t = np.linspace(log(l * 0.2), log(l) + 14, 400001); s = np.exp(t)
    J = jv(l, s); Jp = .5 * (jv(l - 1, s) - jv(l + 1, s)); e = m + 1 - n / 2
    lg = p * (np.log(np.abs(J) + 1e-300) + e * t) + n * t; lg -= lg.max(); w = np.exp(lg)
    A = np.sum(w * np.exp(-2 * t)) / np.sum(w)
    fpf = e / s + Jp / np.where(J == 0, 1e-300, J)  # f'/f
    dirc = (p - 1) * np.sum(w * fpf ** 2) / np.sum(w)
    return 1 - 2 * m * (n - 2) * (1 - 1 / p) * A, dirc


for p in (3.0, 4.0, 6.0):
    for frac in (0.5, 0.8, 0.9):
        mu = frac * (.5 - 1 / p); r = []
        for n in (60, 200, 600):
            m = int(mu * n); q1, q2 = Q(n, m, p); r.append("n=%d m=%d: %.4f (%.4f) [%.4f]" % (n, m, q1, q2, 1 / (1 + 2 * p * m / n)))
        print("   p=%.0f mu=%.3f: %s; 1/(p-1)=%.4f" % (p, mu, "; ".join(r), 1 / (p - 1)), flush=True)
