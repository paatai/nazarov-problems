# Curated by Paata Ivanisvili
# Theorem N (blind report n045_ZD7, Section 4): explicit evaluation of D(0,t) and of I(nu;X_{W,t*}) for the
# measure of Section 4.1, with the formulas of Section 4.4 (same plane: (4.2); different planes: exact 1-d integral).
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import betaln
from scipy.integrate import quad


def gl(a, b, n):
    x, w = leggauss(n)
    return (a + b) / 2 + (b - a) / 2 * x, (b - a) / 2 * w


def setup(Lam, n=60):
    u, wu = gl(-Lam, 0, n)
    v, wv = gl(0, Lam / 4, n)
    q3 = np.concatenate([np.exp(u), np.exp(v)])
    m3 = np.concatenate([wu / Lam, -wv / Lam])
    return [(np.append(q3, 1.0), np.append(m3, -0.25)), (np.array([1.0]), np.array([0.25])), (q3, m3)]


def gs(t, s, m):
    q, w = m[2]
    return np.sum(w * np.exp(-s / 2 * np.log1p(q * t / s)))


def Ls(v, s, m):
    tot = 0.0
    for q, w in m:
        A = np.exp(-(s + 1) / 2 * np.log1p(v * (q[:, None] + q[None, :]) / s)) * (v * q[None, :]) ** 0.5 * (1 + v * q[:, None] / s) ** -0.5
        tot += w @ A @ w
    return tot


def cross(v, s, m):
    # different planes, divided by N_s: s/(s^(1/2) B_s) * sum_{i != j} int tau-integral
    lam, wl = gl(np.log(s) - 22, np.log(s) + 30, 500)
    x = np.exp(lam)
    pref = 0.5 * np.log(s) - betaln(0.5, (s + 1) / 2)
    # x^((s+1)/2) (1+x(1+vq/s))^(-s/2-1) = x^(-1/2) (1+vq/s+1/x)^(-s/2-1)
    P = [np.sum(w[:, None] * np.exp(-(s / 2 + 1) * np.log1p(v * q[:, None] / s + 1 / x[None, :]) - lam[None, :] / 2 + pref), axis=0) for q, w in m]
    R = [np.sum(w[:, None] * np.exp(-s / 2 * np.log1p(v * x[None, :] * q[:, None] / s)), axis=0) for q, w in m]
    return sum(np.sum(wl * P[i] * R[j]) for i in range(3) for j in range(3) if i != j)


def experiment(name, r, W, lr, lW, Lam, ss):
    m = setup(Lam)
    l1, w1 = gl(*lr, 80)
    l2, w2 = gl(*lW, 120)
    for s in ss:
        Ts = np.linspace(-6, 8, 1401)
        M = np.array([np.sum(w1 * r(l1) * np.array([gs(np.exp(T + l), s, m) for l in l1])) for T in Ts[::20]])
        T0 = Ts[::20][np.argmax(M)]
        fine = np.linspace(T0 - 0.3, T0 + 0.3, 61)
        Mf = [np.sum(w1 * r(l1) * np.array([gs(np.exp(T + l), s, m) for l in l1])) for T in fine]
        T = fine[int(np.argmax(Mf))]
        same = sum(w * W(l) * Ls(np.exp(T + l), s, m) for l, w in zip(l2, w2))
        cr = sum(w * W(l) * cross(np.exp(T + l), s, m) for l, w in zip(l2, w2))
        print(f"{name} Lambda={Lam:5.0f} s={s:.0e}  T*={T:6.2f}  same-plane={same:+.5f}  cross={cr:+.2e}  I/N_s={same+cr:+.5f}")


if __name__ == "__main__":
    one = lambda l: np.ones_like(l) * 1.0
    # The different-plane part is small only if s >> e^Lambda (the outer radius (s e^Lambda)^(1/2) must be << s^(1/2)|x|):
    # the s_0 of the proof is astronomically large, but the sign is as predicted.
    experiment("r=W=1_[0,1]          ", one, one, (0, 1), (0, 1), 20, (1e8, 1e12))
    experiment("r=W=1_[0,1]          ", one, one, (0, 1), (0, 1), 40, (1e8, 1e16, 1e20, 1e22, 1e24))
    experiment("r=1_[-1,0],W=1_[0,1] ", one, one, (-1, 0), (0, 1), 100, (1e40, 1e46, 1e50))
    experiment("r=1_[0,1],W=e^{l},l<0", one, lambda l: np.exp(l), (0, 1), (-60, 0), 40, (1e20, 1e30, 1e40))
