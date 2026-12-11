"""Sanity check (evidence only) of Lemma G4, Lemma G4', Theorems G5/G6 of constructor_G.md at finite n.

Flat-face model at finite n: T_n psi(y) = int psi(y+u) e^{u/n} du / int e^{u/n} du over [-alpha_n, beta_n],
Gamma_n = int (max(psi, T_n psi)^p - psi^p) e^y dy, M = int psi^p e^y dy.
"""
import numpy as np

rng = np.random.default_rng(7)


def params(lam, n):
    sig = 1.0 / (2 + lam)
    al, be = (1 + lam) * sig, (1 - lam) * sig
    aln = -n * np.log(1 - al / n)
    ben = n * np.log(1 + be / n)
    return sig, al, be, aln, ben


def EU(lam, n):
    sig, al, be, aln, ben = params(lam, n)
    u = np.linspace(-aln, ben, 200001)
    w = np.exp(u / n)
    return np.trapezoid(u * w, u) / np.trapezoid(w, u)


def gain_ratio(psi_fun, y0, lam, n, p, dy=2e-3, ymin=-60.0):
    sig, al, be, aln, ben = params(lam, n)
    y = np.arange(ymin - aln - 0.1, y0 + al + 0.5, dy)
    psi = psi_fun(y)
    k = np.arange(-int(round(aln / dy)), int(round(ben / dy)) + 1)
    w = np.exp(k * dy / n)
    w /= w.sum()
    # T psi(y_i) = sum_k w_k psi(y_{i+k})
    T = np.convolve(psi, w[::-1], mode="same") if False else None
    N = len(y)
    T = np.zeros(N)
    for kk, ww in zip(k, w):
        sl_src = slice(max(0, kk), N + min(0, kk))
        sl_dst = slice(max(0, -kk), N - max(0, kk))
        T[sl_dst] += ww * psi[sl_src]
    valid = (y >= ymin) & (y <= y0 + al + 0.4)
    G = np.maximum(psi, T)
    gam = np.sum(((G ** p - psi ** p) * np.exp(y))[valid]) * dy
    M = np.sum((psi ** p * np.exp(y))[valid]) * dy
    return gam / M


def c6(lam, p):
    sig, al, be, _, _ = params(lam, 10 ** 9)
    tau = lam * sig / 2
    c5 = min(np.exp(-be) * (1 - np.exp(-tau)) * tau / (2 * be), 0.5 * ((1 + lam) / 2) ** p * al / (p + 1))
    return tau * c5 / (tau + c5)


if __name__ == "__main__":
    for lam in [1 / 3, 0.5, 0.8]:
        for n in [10, 50, 1000]:
            sig = 1 / (2 + lam)
            if n >= int(np.ceil(2 * (2 + lam) / lam)):
                print(f"Lemma G4: lam={lam:.3f} n={n}: E U_n={EU(lam, n):.5f}  bound -lam*sig+1/n={-lam*sig+1/n:.5f}  "
                      f"-lam*sig/2={-lam*sig/2:.5f}")
    print()
    worst = {}
    for trial in range(60):
        lam = rng.choice([1 / 3, 0.5, 0.8])
        n = int(rng.choice([12, 40, 200]))
        if n < int(np.ceil(2 * (2 + lam) / lam)):
            n = int(np.ceil(2 * (2 + lam) / lam))
        p = float(rng.choice([1.5, 2.0, 4.0, 8.0]))
        q = p * (1.05 + 3 * rng.random())
        a, b, c = rng.random(3) * np.array([1.0, 0.5, 1.0])
        kind = rng.integers(0, 3)
        y0 = 0.0
        if kind == 0:  # convex with edge at 0
            f = lambda y, a=a, b=b, c=c, q=q: np.where(y < y0, a * np.exp(-y / q) + b * np.maximum(-y, 0) + c + 1e-9, 0.0)
            label = "convex+edge"
        elif kind == 1:  # indicator-like
            f = lambda y, c=c: np.where(y < y0, 1.0, 0.0)
            label = "indicator"
        else:  # steep convex then edge with tiny value at edge
            f = lambda y, a=a, q=q: np.where(y < y0, np.maximum(np.exp(-y / q * 6) - 1.0, 0) + 1e-6, 0.0)
            label = "steep+small-edge"
        r = gain_ratio(f, y0, lam, n, p)
        bound = c6(lam, p)
        key = (label, round(lam, 3), p)
        worst[key] = min(worst.get(key, np.inf), r / bound)
        if r < bound:
            print("VIOLATION", label, lam, n, p, r, bound)
    for key in sorted(worst):
        print(f"{key}: min over trials of ratio/c6 = {worst[key]:.3g}")
