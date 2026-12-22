# Curated by Paata Ivanisvili
# Sanity checks for Part II of blind_reconstruction_A.md (gradient-curve-tail-2).
# 1. Lemma 6: |U({|grad U| <= delta} in D(z0, rho))| <= 126 rho delta, if F = (f'/f)' varies by at
#    most (1+|F(z0)|)/4 on the disc.  Random functions and a nearly degenerate family.
# 2. Covariances of Taylor coefficients at two centres: |c_{l,l'}| <= exp(-|d|^2/4)
#    for l < k, l' < k', |d| >= 4 C2 (sqrt k + sqrt k'), C2 = 3.
# 3. Longest possible gradient arc in a disc for a nearly degenerate potential of high complexity:
#    int dt / min_{U=t} |grad U|, restricted to |grad U| >= delta0, grows at most like log(1/delta0).
# Nothing in the proofs depends on this file.
import math
import numpy as np

rng = np.random.default_rng(7)
DEG = 45
SQ = np.sqrt(np.cumprod(np.concatenate(([1.0], np.arange(1, DEG + 1)))))


def random_f():
    c = (rng.standard_normal(DEG + 1) + 1j * rng.standard_normal(DEG + 1)) / np.sqrt(2) / SQ
    p = np.polynomial.polynomial.Polynomial(c)
    p1, p2 = p.deriv(), p.deriv(2)

    def data(z):
        a, b, d = p(z), p1(z), p2(z)
        U = np.log(np.abs(a)) - 0.5 * np.abs(z) ** 2
        g = b / a - np.conj(z)
        F = d / a - (b / a) ** 2
        return U, np.abs(g), F
    return data


def degenerate_f(eps, N, al):
    # log f = al z^2/2 + eps * exp(N z) / 1 ; F = al + eps N^2 exp(N z)
    def data(z):
        e = eps * np.exp(N * z)
        U = np.real(al * z ** 2 / 2 + e) - 0.5 * np.abs(z) ** 2
        g = al * z + N * e - np.conj(z)
        F = al + N * N * e
        return U, np.abs(g), F
    return data


def image_measure(vals, h):
    if vals.size == 0:
        return 0.0
    k = np.unique(np.floor(vals / h).astype(np.int64))
    return k.size * h


def check1():
    worst = 0.0
    m = 220
    x = np.linspace(-1, 1, m)
    X, Y = np.meshgrid(x, x)
    W = X + 1j * Y
    W = W[np.abs(W) < 1]
    for trial in range(36):
        data = random_f() if trial % 3 else degenerate_f(10.0 ** (-rng.integers(3, 9)), rng.uniform(2, 14), np.exp(2j * np.pi * rng.uniform()))
        z0 = rng.uniform(-1, 1) + 1j * rng.uniform(-1, 1)
        rho = 1.0
        while rho > 1e-3:
            U, g, F = data(z0 + rho * W)
            F0 = data(np.array([z0]))[2][0]
            if np.all(np.isfinite(U)) and np.max(np.abs(F - F0)) <= 0.25 * (1 + abs(F0)):
                break
            rho /= 1.3
        for delta in (0.3, 0.1, 0.03, 0.01):
            sel = U[g <= delta]
            cell = max(2 * delta * rho * (2 / m), 1e-12)
            meas = image_measure(sel, max(cell, 1e-3 * rho * delta))
            worst = max(worst, meas / (126 * rho * delta))
    print("1. max of |U(W_delta)| / (126 rho delta): %.4f (must be <= 1)" % worst)


def cov(l, lp, d):
    # coefficient of z^l wbar^l' in exp(z wbar - z conj(d) + wbar d) e^{-|d|^2/2} sqrt(l! l'!), modulus via exact sum
    s = 0.0 + 0j
    for j in range(min(l, lp) + 1):
        s += ((-np.conj(d)) ** (l - j)) * (d ** (lp - j)) / (math.factorial(j) * math.factorial(l - j) * math.factorial(lp - j))
    return abs(s) * math.exp(-abs(d) ** 2 / 2) * math.sqrt(math.factorial(l) * math.factorial(lp))


def check2():
    worst = 0.0
    C2 = 3.0
    for k in (1, 2, 4, 6):
        for kp in (1, 2, 4, 6):
            dmin = 4 * C2 * (math.sqrt(k) + math.sqrt(kp))
            for fac in (1.0, 1.1, 1.3):
                d = dmin * fac * np.exp(1j * 0.7)
                for l in range(k):
                    for lp in range(kp):
                        val = cov(l, lp, d)
                        bound = math.exp(-abs(d) ** 2 / 4)
                        if bound > 0:
                            worst = max(worst, val / bound)
    # orthonormality for d = 0
    dev = max(abs(cov(l, lp, 0j) - (1.0 if l == lp else 0.0)) for l in range(6) for lp in range(6))
    print("2. max |c_{l,l'}| exp(|d|^2/4): %.3e (must be <= 1);  deviation from orthonormality at d=0: %.1e" % (worst, dev))


def check3():
    m = 900
    x = np.linspace(-1, 1, m)
    X, Y = np.meshgrid(x, x)
    Z = X + 1j * Y
    inside = np.abs(Z) < 1
    print("3. int dt/min|grad U| over levels, |grad U| >= delta0, unit disc, U = Re(-z^2/2 + eps e^{N z}) - |z|^2/2")
    for eps, N in ((1e-3, 6), (1e-3, 12), (1e-4, 20)):
        # -z^2/2 gives U0 = -x^2; the perturbation oscillates along the ridge x = 0 when written as exp(N z)
        e = eps * np.exp(N * Z)
        U = np.real(-Z ** 2 / 2 + e) - 0.5 * np.abs(Z) ** 2
        g = np.abs(-Z + N * e - np.conj(Z))
        u = U[inside]
        gg = g[inside]
        out = []
        for d0 in (1e-1, 1e-2, 1e-3):
            total = 0.0
            # sum over dyadic gradient scales, as in the proof
            d = d0
            while d < 2 * gg.max():
                sel = u[(gg > d) & (gg <= 2 * d)]
                h = max(2 * d * (2 / m), 1e-9)
                total += image_measure(sel, h) / d
                d *= 2
            out.append(total)
        print("   eps=%g N=%d:" % (eps, N), " ".join("delta0=%g: %.2f" % (a, b) for a, b in zip((1e-1, 1e-2, 1e-3), out)))


check1()
check2()
check3()
