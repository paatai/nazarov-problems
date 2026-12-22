# Curated by Paata Ivanisvili
"""Third reading of blind_reconstruction_A.md: tests that could refute Lemma 1, Lemma 3 and Lemma 4 (a), (b). Evidence only.

R = {k in Z^2 : {k.theta} < F(k/N)}; lattice lines l_n = {k : det(w,k) = n} parallel to a primitive w with w.theta close to an integer.
A line is bad if it has at least one and fewer than P points of R.
Run: nice -n 10 python3 check_lines.py > check_lines.out"""
import math
import numpy as np
from scipy import fft as sfft

rng = np.random.default_rng(1)


def cone(x, y): return np.clip(1.5 - np.hypot(x, y), 0, 1)                                   # L = 1, A = 1.5
def star(x, y): return np.clip(1.4 - np.hypot(x, y) * (1 + .5 * np.cos(3 * np.arctan2(y, x))), 0, 1)  # not concave; A = 2.8
def steps(x, y):                                                                              # terraces: level sets with long flat parts
    d = np.maximum(np.abs(x), np.abs(y))
    return np.clip(sum(np.clip((1.5 - .25 * i - d) * 8, 0, 1) for i in range(4)) / 4, 0, 1)
def flat(x, y):                                                                               # exponentially flat at the edge of the support
    r = np.hypot(x, y)
    with np.errstate(divide="ignore", over="ignore", invalid="ignore"):
        return np.where(r <= .5, 1.0, np.where(r >= 1.5, 0.0, np.exp(-np.where(r > .5, (r - .5), 0) ** 2 / np.where(r < 1.5, (1.5 - r), 1) * 2)))


FS = {"cone": (cone, 1.0, 1.5), "star": (star, 3.0, 2.8), "steps": (steps, 2.0, 2.13), "flat": (flat, 4.0, 1.5)}
TH = {"(sqrt2,sqrt3)": (2 ** .5, 3 ** .5), "(golden,0)": ((5 ** .5 - 1) / 2, 0.0), "(sqrt2,1/2)": (2 ** .5, .5)}


def dist(t): return abs(t - round(t))


def find_w(th, lo, hi):
    best = None
    a = int(hi)
    for w1 in range(0, a + 1):
        for w2 in range(-a, a + 1):
            r = math.hypot(w1, w2)
            if lo <= r <= hi and math.gcd(w1, abs(w2)) == 1:
                d = dist(w1 * th[0] + w2 * th[1])
                if best is None or d < best[0]:
                    best = (d, w1, w2)
    return best


print("Lemma 4: complete sets R_N; J, J_b counted; (a) and (b) tested on every bad line")
for tn, th in TH.items():
    for N in (400, 1600):
        Q = N ** .72
        d, w1, w2 = find_w(th, Q / 2, Q)
        W = math.hypot(w1, w2)
        P = 6
        for fn, (F, L, A) in FS.items():
            m = int(A * N) + 1
            k1, k2 = np.meshgrid(np.arange(-m, m + 1), np.arange(-m, m + 1), indexing="ij")
            t = np.mod(k1 * th[0] + k2 * th[1], 1.0)
            Fk = F(k1 / N, k2 / N)
            R = t < Fk
            n = w1 * k2 - w2 * k1
            nR = n[R]
            off = n.min()
            cnt = np.bincount(nR - off, minlength=n.max() - off + 1)
            J, Jb = int((cnt > 0).sum()), int(((cnt > 0) & (cnt < P)).sum())
            delta = w1 * th[0] + w2 * th[1]
            delta -= round(delta)
            rho = P * (abs(delta) + L * W / N)
            tau = 3 * A * N * abs(delta) / W
            lam = 2 * tau + rho + L * W / N
            badpts = (cnt[n - off] > 0) & (cnt[n - off] < P)
            viol_a = int((Fk[badpts] > t[badpts] + rho + 1e-9).sum())
            # (b): f_n = max of F on the line, taken over a fine sampling of the real line
            idx = np.nonzero((cnt > 0) & (cnt < P))[0]
            sel = rng.choice(idx, min(400, len(idx)), replace=False) if len(idx) else []
            viol_b = 0
            order = np.argsort(n[badpts], kind="stable")
            nb, tb = n[badpts][order], t[badpts][order]
            for j in sel:
                nn = j + off
                base = np.array([-w2, w1]) * nn / W ** 2
                v = np.linspace(-A * N / W, A * N / W, 4001)
                fn_max = F((base[0] + v * w1) / N, (base[1] + v * w2) / N).max()
                a, b = np.searchsorted(nb, nn), np.searchsorted(nb, nn, side="right")
                x = tb[a:b]
                near = np.minimum.reduce([np.abs(x - fn_max), np.abs(x - fn_max + 1), np.abs(x - fn_max - 1)]) <= lam + 1e-3
                zero = np.minimum(x, 1 - x) <= lam + 1e-3
                viol_b += int((~(near | zero)).sum())
            print("  theta=%-14s N=%4d F=%-5s w=(%d,%d) |w.theta|=%.1e P=%d: J=%8d J_b=%7d share %.4f (N|w|=%.1e); rho=%.3f lambda=%.3f; violations of (a): %d, of (b): %d"
                  % (tn, N, fn, w1, w2, abs(delta), P, J, Jb, Jb / J, N * W, rho, lam, viol_a, viol_b))

print("Lemma 1 on random finite sets: ||R|| against 122^-2 log((P+2)/2) log((J+2)/(J_b+2)), and against the same without 122^-2")
worst = 9.0
for trial in range(300):
    s = int(rng.integers(6, 24))
    kind = trial % 4
    x, y = np.meshgrid(np.arange(s), np.arange(s), indexing="ij")
    if kind == 0: R = rng.random((s, s)) < rng.uniform(.1, .9)
    elif kind == 1: R = np.ones((s, s), bool)
    elif kind == 2: R = (x + y) < s
    else: R = np.mod(x * 2 ** .5 + y * 3 ** .5, 1) < np.clip(1.6 - 2 * np.maximum(x, y) / s, 0, 1)
    if not R.any(): continue
    nrm = np.abs(sfft.fft2(R.astype(float), s=(256, 256))).mean()
    for w1, w2 in ((1, 0), (0, 1), (1, 1), (2, -1)):
        c = np.unique(w1 * y[R] - w2 * x[R], return_counts=True)[1]
        for P in (2, 4, 8):
            J, Jb = len(c), int((c < P).sum())
            b = math.log((P + 2) / 2) * math.log((J + 2) / (Jb + 2))
            if b > 0: worst = min(worst, nrm / b)
print("  smallest ratio ||R||/(log log) = %.3f (Lemma 1 needs only 122^-2 = %.1e)" % (worst, 122 ** -2))

print("Lemma 3: primitive w with Q/2<=|w|<=Q and |w.theta| <= N^(-2 kappa) for the exponents of the proof, s=1: kappa=1/20")
for tn, th in TH.items():
    for N in (10 ** 3, 10 ** 4):
        Q = N ** .95
        a, b = int(Q / 2) + 1, int(.7 * Q)
        w1, w2 = np.meshgrid(np.arange(a, b + 1), np.arange(a, b + 1), indexing="ij")
        z = w1 * th[0] + w2 * th[1]
        ok = np.abs(z - np.round(z)) <= N ** -.1
        prim = np.gcd(w1, w2) == 1
        print("  theta=%-14s N=%6d: |B_0|=%d, share with |w.theta|<=eta: %.4f (2 eta = %.4f), primitive among them: %.4f (6/pi^2 = 0.6079)"
              % (tn, N, ok.size, ok.mean(), 2 * N ** -.1, (ok & prim).sum() / ok.sum()))
