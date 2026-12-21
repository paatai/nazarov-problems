#!/usr/bin/env python3
"""Evidence-only checks of the complex white-noise decomposition of section 3 (K3).

(N1) Monte Carlo check of  int k(x,w) k(y,w) dgamma(w) = (x.y)^n,  k = (2/n!)^{1/2} Re <w,x>^n.
(N2) Var G_r(x) at a chart centre, via the tilted representation
        Var G_r(x) = E~[(1 - chi(n B/(r^2 (A+B))))^2],  A ~ Gamma(n+1), B = |eta|^2 ~ Gamma(m),
     and Var d_v(G_r o psi)(0) (= "Var n^{-1/2} d_v G_r(x)") by the same importance sampling:
        D = d_v[k (1-chi_r)] = (2/n!)^{1/2} { n^{1/2} Re[zeta^{n-1} eta.v] (1-chi)
                                              + Re(zeta^n) chi' (n/r^2) 2 n^{-1/2} Re(conj(zeta) eta.v)/|w|^2 },
        E D^2 = E~[ D^2 n!/A^n ]  with A = |zeta|^2 ~ Gamma(n+1) under the tilted law.
     Expected: decay like exp(-c r^2), uniformly in n (K3(b)). Rows with r = 4 are below Monte Carlo resolution
     (the event n s_0/r^2 >= 1 has probability ~ 1e-6 and 1-chi is extremely flat just above t = 1).
(N3) The covariance bound of section 3.7: 2 * 2^{-n} sum_j (1+t)^j (1-t)^{n-j}  vs  exp(-n delta^2/10).

Run with:  nice -n 10 python3 k3_checks.py   (single core)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import math
import numpy as np

rng = np.random.default_rng(20261221)


def smooth_step(z):
    """C^infty step: 0 for z <= 0, 1 for z >= 1."""
    z = np.clip(z, 0.0, 1.0)
    with np.errstate(divide="ignore", over="ignore", invalid="ignore"):
        a = np.where(z > 0, np.exp(-1.0 / np.where(z > 0, z, 1.0)), 0.0)
        b = np.where(z < 1, np.exp(-1.0 / np.where(z < 1, 1.0 - z, 1.0)), 0.0)
    return a / (a + b)


def chi(t):
    """chi = 1 on (-inf,1], 0 on [4,inf), smooth."""
    return smooth_step((4.0 - t) / 3.0)


def dchi(t, h=1e-6):
    return (chi(t + h) - chi(t - h)) / (2 * h)


def n1_identity(m=2, n=6, samples=2_000_000):
    print("(N1) identity int k(x,.)k(y,.) dgamma = (x.y)^n ; m=%d n=%d samples=%d" % (m, n, samples))
    for _trial in range(4):
        x = rng.standard_normal(m + 1); x /= np.linalg.norm(x)
        y = rng.standard_normal(m + 1); y /= np.linalg.norm(y)
        acc = []
        for _ in range(samples // 200_000):
            w = (rng.standard_normal((200_000, m + 1)) + 1j * rng.standard_normal((200_000, m + 1))) / math.sqrt(2)
            kx = math.sqrt(2 / math.factorial(n)) * np.real((w @ x) ** n)
            ky = math.sqrt(2 / math.factorial(n)) * np.real((w @ y) ** n)
            acc.append(np.mean(kx * ky))
        est = np.mean(acc); se = np.std(acc) / math.sqrt(len(acc))
        print("   x.y=%+.4f  (x.y)^n=%+.5f  MC=%+.5f  (se %.5f)" % (x @ y, (x @ y) ** n, est, se))


def n2_variance(m=2, samples=2_000_000):
    print("(N2) Var G_r(x) and Var d_v(G_r o psi)(0) at a chart centre, m=%d, samples=%d" % (m, samples))
    print("     (r=infinity row: chi=1 never cut, so G=0; r=0 limit: G=f, Var=1, Var of chart derivative=1)")
    print("   n      r    VarG          VarDG         log(VarG)/r^2  log(VarDG)/r^2")
    for n in [16, 64, 256, 1024, 4096]:
        A = rng.gamma(n + 1, 1.0, samples)          # |zeta|^2 under the tilted law
        theta = rng.uniform(0, 2 * np.pi, samples)  # arg zeta
        eta1 = (rng.standard_normal(samples) + 1j * rng.standard_normal(samples)) / math.sqrt(2)  # eta.v
        B = np.abs(eta1) ** 2 + (rng.gamma(m - 1, 1.0, samples) if m > 1 else 0.0)            # |eta|^2
        W2 = A + B
        # sanity: no cutoff (chi = 0 everywhere) gives Var of the chart derivative of f, should be 1
        D0 = 2 * (math.sqrt(n) * np.real(np.exp(1j * (n - 1) * theta) * eta1) / np.sqrt(A)) ** 2
        print("   n=%d sanity: E[f^2]=1 (exact), E[(d_v f o psi)^2] MC = %.4f (should be 1)" % (n, np.mean(D0)))
        for r in [1.0, 1.5, 2.0, 2.5, 3.0, 4.0]:
            if 2 * r > math.sqrt(n):
                continue
            t = n * B / (r * r * W2)
            one_minus = 1.0 - chi(t)
            varG = np.mean(one_minus ** 2)
            term1 = math.sqrt(n) * np.real(np.exp(1j * (n - 1) * theta) * eta1) * one_minus / np.sqrt(A)
            term2 = np.cos(n * theta) * dchi(t) * (n / (r * r)) * 2 / math.sqrt(n) \
                * np.real(np.exp(-1j * theta) * eta1) * np.sqrt(A) / W2
            varDG = np.mean(2 * (term1 + term2) ** 2)
            print("   %-6d %-4.1f %.3e     %.3e     %+.3f         %+.3f" % (
                n, r, varG, varDG, math.log(max(varG, 1e-300)) / r ** 2, math.log(max(varDG, 1e-300)) / r ** 2))


def n3_covbound():
    print("(N3) covariance bound 2*2^{-n} sum_j (1+t)^j (1-t)^{n-j} versus exp(-n delta^2/10)")
    worst = 0.0
    for n in [12, 50, 200, 1000, 5000]:
        j = np.arange(n + 1)
        for delta in np.linspace(1e-4, np.pi / 2, 400):
            t = math.cos(delta)
            logs = j * math.log1p(t) + (n - j) * math.log1p(-t) - n * math.log(2)
            val = 2 * np.exp(logs - logs.max()).sum() * math.exp(logs.max())
            worst = max(worst, val / math.exp(-n * delta ** 2 / 10))
    print("   sup over n in {12,...,5000}, delta in [1e-4,pi/2] of bound/exp(-n delta^2/10) = %.3f" % worst)


if __name__ == "__main__":
    n1_identity()
    n2_variance()
    n3_covbound()
