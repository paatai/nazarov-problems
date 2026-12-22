"""Curated by Paata Ivanisvili

Sanity checks for Theorem L (lead_level_sets.md) and for the criterion (T) of
audit_hostile_B.md.  No proof depends on this script.

(A) n = 2: rows of R = Z^2 cap (N W_u + b), W_u = {F > u}, F a lacunary series
    with exact Hoelder exponent a, cut off to compact support.  We count the
    non-empty rows with fewer than sqrt(N) points and compare with N^{1-a/2}.
(B) n = 3: the same for rows and for planes (planes that are non-empty but have
    many short rows).
(C) an exceptional level: F with a plateau-like staircase, for which thin rows
    are NOT rare at one level; shows that "almost every" cannot be dropped from
    the statement about thin sections (it says nothing about the norm).
"""
import sys
import numpy as np

sys.stdout.reconfigure(line_buffering=True)

rng = np.random.default_rng(20261222)


def make_F2(a, K=10):
    ph = rng.uniform(0, 2 * np.pi, (K, 2))
    ang = rng.uniform(0, 2 * np.pi, (K, 2))

    def F(x, y):
        s = np.zeros(np.broadcast(x, y).shape)
        for k in range(K):
            lam = 2.0 ** k
            for j in range(2):
                s = s + lam ** (-a) * np.cos(
                    2 * np.pi * lam * (np.cos(ang[k, j]) * x + np.sin(ang[k, j]) * y) / 3
                    + ph[k, j]
                )
        cut = np.clip(2.0 - np.maximum(np.abs(x), np.abs(y)), 0, 1)
        return np.maximum((3.0 + s) * cut, 0.0)

    return F


def rows2(F, u, N, b):
    k = np.arange(-2 * N - 2, 2 * N + 3)
    x = (k - b[0]) / N
    cnt = np.zeros(len(k), dtype=int)
    for i in range(0, len(k), 256):
        yy = (k[i : i + 256] - b[1]) / N
        cnt[i : i + 256] = (F(x[None, :], yy[:, None]) > u).sum(axis=1)
    return cnt


def part_A():
    print("(A) n=2: a, u, N, non-empty rows, rows with 0<#<sqrt N, same/N^(1-a/2), fibre sum/ln^2 N")
    for a in (1.0, 0.5):
        F = make_F2(a)
        g = np.linspace(-2, 2, 801)
        mx = F(g[None, :], g[:, None]).max()
        for frac in (0.45, 0.7, 0.85):
            u = frac * mx
            for N in (64, 256, 1024):
                b = rng.uniform(0, 1, 2)
                c = rows2(F, u, N, b)
                ne = c[c > 0]
                bad = int((ne < np.sqrt(N)).sum())
                srt = np.sort(ne)  # worst order: short rows first
                H = (np.log1p(srt) / np.arange(1, len(srt) + 1)).sum()
                print(
                    f"  {a:3.1f} {u:6.3f} {N:5d} {len(ne):6d} {bad:5d} "
                    f"{bad / N ** (1 - a / 2):7.3f} {H / np.log(N) ** 2:7.3f}"
                )


def part_B():
    print("(B) n=3: N, planes, bad planes, non-empty rows, short rows, iterated fibre sum/ln^3 N")
    K = 7
    a = 1.0
    om = rng.normal(size=(K, 3))
    om /= np.linalg.norm(om, axis=1)[:, None]
    ph = rng.uniform(0, 2 * np.pi, K)

    def F(x, y, z):
        s = 0.0
        for k in range(K):
            lam = 2.0 ** k
            s = s + lam ** (-a) * np.cos(2 * np.pi * lam * (om[k, 0] * x + om[k, 1] * y + om[k, 2] * z) / 3 + ph[k])
        cut = np.clip(2.0 - np.maximum(np.maximum(np.abs(x), np.abs(y)), np.abs(z)), 0, 1)
        return np.maximum((2.2 + s) * cut, 0.0)

    for N in (16, 32, 64):
        b = rng.uniform(0, 1, 3)
        k = np.arange(-2 * N - 2, 2 * N + 3)
        x = (k - b[0]) / N
        y = (k - b[1]) / N
        nrow = srow = planes = badp = 0
        vals = []
        for kz in k:
            c = (F(x[None, :], y[:, None], (kz - b[2]) / N) > 2.4).sum(axis=1)
            ne = c[c > 0]
            if len(ne) == 0:
                continue
            planes += 1
            nrow += len(ne)
            sh = int((ne < np.sqrt(N)).sum())
            srow += sh
            if len(ne) < np.sqrt(N) or sh > np.sqrt(N):
                badp += 1
            srt = np.sort(ne)
            vals.append((np.log1p(srt) / np.arange(1, len(srt) + 1)).sum())
        vals = np.sort(np.array(vals))
        H = (vals / np.arange(1, len(vals) + 1)).sum()
        print(f"  {N:4d} {planes:5d} {badp:4d} {nrow:7d} {srow:5d} {H / np.log(N) ** 3:7.3f}")


def part_C():
    print("(C) a level at which thin rows are not rare: cusp |x| < exp(-1/y); N, rows with 0<#<sqrt N, times ln N / N")
    for N in (2 ** 8, 2 ** 12, 2 ** 16, 2 ** 20):
        j = np.arange(1, N + 1)
        half = N * np.exp(-N / j.astype(float))
        pts = 2 * np.ceil(half) - 1  # integers with |k| < half
        bad = int(((pts > 0) & (pts < np.sqrt(N))).sum())
        print(f"  {N:8d} {bad:8d} {bad * np.log(N) / N:7.3f}")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "ABC"
    if "A" in which:
        part_A()
    if "B" in which:
        part_B()
    if "C" in which:
        part_C()
