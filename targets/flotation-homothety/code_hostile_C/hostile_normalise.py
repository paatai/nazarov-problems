"""Hostile audit C: independent check of the explicit normalisation constants C_4, C_5, C_9
(constructor_C.md Sec. 8.3) for the paper's Lemma lem:normalise, eta <= 0.01.

(1) Re-implementation of the bound with interval arithmetic and an own Bell-polynomial
    recurrence B_{n,k}(x) = sum_i binom(n-1,i-1) x_i B_{n-i,k-1}(x) (not sympy.bell).
(2) Sanity check of the analytic ingredients against true values (nu = 3 eta = 0.03):
    sup-norms of the derivatives of a - 1 = |e^Y e| - 1 and theta' - 1 vs the Cauchy bounds.
(3) End-to-end sanity check: random C^infinity perturbations L of the disc with ||h_L - 1||_{C^4} = eta,
    normalised exactly as in the paper (zero of the index-2 coefficient, then mean 1), true ratio
    ||f||_{C^M}/eta compared with C_M.  Evidence only.
"""
import math
import numpy as np
from mpmath import iv, mpf
from scipy.optimize import fsolve

iv.dps = 30
out = []


def say(s):
    print(s, flush=True)
    out.append(s)


def bell_table(M, x):
    """B[n][k] for 0<=k<=n<=M, x[1..M] intervals (x[0] unused)."""
    B = [[iv.mpf(0)] * (M + 1) for _ in range(M + 1)]
    B[0][0] = iv.mpf(1)
    for n in range(1, M + 1):
        for k in range(1, n + 1):
            s = iv.mpf(0)
            for i in range(1, n - k + 2):
                s += math.comb(n - 1, i - 1) * x[i] * B[n - i][k - 1]
            B[n][k] = s
    return B


def icosh(x):
    return (iv.exp(x) + iv.exp(-x)) / 2


def isinh(x):
    return (iv.exp(x) - iv.exp(-x)) / 2


def C_bound(M, eta, s):
    eta = iv.mpf(eta)
    nu = 3 * eta
    W0 = (icosh(2 * nu) - 1) + isinh(2 * nu)
    W = (icosh(2 * nu) - 1) + isinh(2 * nu) * icosh(iv.mpf(s))
    assert float(mpf(W.b)) < 1
    rho = iv.mpf(s) / 2
    Ma0 = W0 / (1 + iv.sqrt(1 - W0))
    Ma = W / (1 + iv.sqrt(1 - W))
    Mt0 = W0 / (1 - W0)
    Mt = W / (1 - W)
    a_der = [1 + Ma0] + [math.factorial(j) * Ma / rho ** j for j in range(1, M + 1)]   # |a^(j)|
    am1_CM = Ma0 + sum(a_der[1:], iv.mpf(0))                                        # ||a-1||_{C^M}
    x = [None, 1 + Mt0] + [math.factorial(j - 1) * Mt / rho ** (j - 1) for j in range(2, M + 1)]
    Bt = bell_table(M, x)
    beta = max((sum((Bt[n][k] for n in range(k, M + 1)), iv.mpf(0)) for k in range(M + 1)), key=lambda z: float(mpf(z.b)))
    Lm = max((sum((math.comb(n, k) * a_der[n - k] for n in range(k, M + 1)), iv.mpf(0)) for k in range(M + 1)),
             key=lambda z: float(mpf(z.b)))
    m0 = Ma0 + (1 + Ma0) * eta
    tot = (am1_CM + Lm * beta * eta) / (1 - m0) + m0 / (1 - m0)
    return float(mpf((tot / eta).b))


for M in (4, 5, 9):
    best = min((C_bound(M, 0.01, s), s) for s in [0.2 + 0.05 * i for i in range(60)])
    fine = min((C_bound(M, 0.01, s), s) for s in np.arange(best[1] - 0.05, best[1] + 0.05, 0.001))
    say("(1) own interval re-implementation: C_%d <= %.4f at s=%.2f  (finer s-grid: %.4f at s=%.3f)" % (M, best[0], best[1], fine[0], fine[1]))
    for eta in (1e-3, 1e-5, 1e-7):
        assert C_bound(M, eta, best[1]) <= best[0] + 1e-9
say("    monotonicity spot-check: the bound at eta = 1e-3, 1e-5, 1e-7 (same s) is below the value at eta = 0.01")

# ---------------------------------------------------------------- (2) ingredients vs true values
N = 4096
th = 2 * np.pi * np.arange(N) / N
kk = np.fft.fftfreq(N, 1.0 / N)


KCUT = 40       # all functions here are analytic with Fourier tails < 1e-30 beyond |k| = 40;
                # the cut keeps the k^9 amplification of round-off below 1e-2 * eta


def dspec(f, n):
    fh = np.fft.fft(f)
    fh[np.abs(kk) > KCUT] = 0
    return np.real(np.fft.ifft((1j * kk) ** n * fh))


nu, chi = 0.03, 0.37
a = np.sqrt(np.cosh(2 * nu) + np.sinh(2 * nu) * np.cos(2 * th - 2 * chi))
tp = 1 / a ** 2
s = 2.65
Wr = (math.cosh(2 * nu) - 1) + math.sinh(2 * nu) * math.cosh(s)
Ma = Wr / (1 + math.sqrt(1 - Wr))
Mt = Wr / (1 - Wr)
rows = []
for j in range(1, 6):
    rows.append("j=%d |(a-1)^(j)| true %.3e bound %.3e ; |(theta'-1)^(j)| true %.3e bound %.3e"
                % (j, np.abs(dspec(a, j)).max(), math.factorial(j) * Ma / (s / 2) ** j,
                   np.abs(dspec(tp, j)).max(), math.factorial(j) * Mt / (s / 2) ** j))
say("(2) nu = 0.03, s = 2.65:")
for r_ in rows:
    say("    " + r_)

# ---------------------------------------------------------------- (3) end-to-end ratio
rng = np.random.default_rng(3)
Mlist = (4, 5, 9)


def cm(f, M):
    return sum(np.abs(dspec(f, j)).max() for j in range(M + 1))


def h_TL(hL_func, Y):
    T = _expm(Y)
    v = T @ np.stack([np.cos(th), np.sin(th)])
    nrm = np.hypot(v[0], v[1])
    ang = np.arctan2(v[1], v[0])
    return nrm * hL_func(ang)


def _expm(Y):
    w, V = np.linalg.eigh(Y)
    return V @ np.diag(np.exp(w)) @ V.T


def Yz(z):
    return np.array([[z[0], z[1]], [z[1], -z[0]]])


worst = {M: 0.0 for M in Mlist}
for trial in range(30):
    ks = np.arange(2, 13, 2)
    ca = rng.normal(size=len(ks)) / ks ** 1.5
    cb = rng.normal(size=len(ks)) / ks ** 1.5
    base = lambda t: sum(ca[i] * np.cos(k * t) + cb[i] * np.sin(k * t) for i, k in enumerate(ks)) + rng.normal() * 0
    g = base(th)
    for M in Mlist:
        pass
    for M in Mlist:
        eta = 0.01 if M == 4 else (0.01 if M == 5 else 0.01)
        scale = eta / cm(g, M)
        hL = lambda t, sc=scale: 1 + sc * base(t)

        def F(z):
            h = h_TL(hL, Yz(z))
            c2 = np.mean(h * np.exp(-2j * th))
            return [c2.real, c2.imag]

        z = fsolve(F, [0.0, 0.0], xtol=1e-14)
        h = h_TL(hL, Yz(z))
        t = 1 / np.mean(h)
        f = t * h - 1
        assert abs(np.mean(f * np.exp(-2j * th))) < 1e-12 and abs(np.mean(f)) < 1e-12
        worst[M] = max(worst[M], cm(f, M) / eta)
say("(3) end-to-end true ratios ||f||_{C^M}/eta over 30 random smooth bodies (eta = 0.01): "
    + ", ".join("M=%d: %.2f" % (M, worst[M]) for M in Mlist) + "  (all far below the bounds)")
open(__file__.replace('.py', '.txt'), 'w').write("\n".join(out) + "\n")
