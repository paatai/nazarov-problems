"""Numerical sanity checks for blind_reconstruction_B.md (evidence only, not proof).

1. Lemma 4: return sums of pairs of drifted walks vs the bound (alpha_d + eta^2)/(1 - eta^2), d = 3.
2. Lemma 7: m * max_z  int P(Y^a = z) da/2  vs the constant C1.
3. Lemma 8 / Section 4: Monte Carlo of sum_t ||p_t||_2^2 (expected collision count of two independent copies)
   for (A) uniform start on X_r + free walk, (B) uniform start on X_r + decelerating random drift; d = 3.
   Expected scaling: (A) ~ r^{2-d} = r^{-1}, (B) ~ r^{1-d} = r^{-2}.

Single-threaded; run:  OMP_NUM_THREADS=1 python3 checks.py
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import math
import sys
import time

import numpy as np

D = 3
PI3 = 0.3405373296  # return probability of SRW on Z^3 (Watson)
ALPHA3 = PI3 / (1 - PI3)


def torus_grid(n):
    th = -np.pi + (np.arange(n) + 0.5) * 2 * np.pi / n  # midpoint grid avoids 0 and pi exactly
    return np.meshgrid(th, th, th, indexing="ij", sparse=True)


def char_fn(eps, grid):
    t1, t2, t3 = grid
    return (np.cos(t1) + 1j * eps[0] * np.sin(t1) + np.cos(t2) + 1j * eps[1] * np.sin(t2)
            + np.cos(t3) + 1j * eps[2] * np.sin(t3)) / D


def return_sum(eps, eps2, n):
    g = torus_grid(n)
    prod = char_fn(eps, g) * np.conj(char_fn(eps2, g))
    return float(np.mean((prod / (1 - prod)).real))


def check_lemma4(out):
    out.append("== Lemma 4: return sums sum_k P(Delta_k = 0), d = 3 (midpoint rule, extrapolated in h) ==")
    out.append(f"alpha_3 (exact, from pi_3) = {ALPHA3:.5f}")
    ns = (96, 160)
    cases = [(0.0, (0, 0, 0), (0, 0, 0))]
    for eta in (0.1, 0.3, 0.5):
        cases += [(eta, (eta,) * 3, (eta,) * 3), (eta, (eta, 0, 0), (eta, 0, 0)), (eta, (eta,) * 3, (-eta,) * 3),
                  (eta, (eta, -eta, eta), (0, 0, 0))]
    for eta, e1, e2 in cases:
        vals = [return_sum(np.array(e1), np.array(e2), n) for n in ns]
        h = [2 * np.pi / n for n in ns]
        extrap = vals[1] + (vals[1] - vals[0]) * h[1] / (h[0] - h[1])
        bound = (ALPHA3 + eta ** 2) / (1 - eta ** 2)
        out.append(f"eta={eta:.1f} eps={e1} eps'={e2}: n=96 {vals[0]:.5f}, n=160 {vals[1]:.5f}, "
                   f"extrap {extrap:.5f}  <= bound {bound:.5f}: {extrap <= bound + 1e-3}")


def mixture_max(e, n_a=400):
    """max_z int_{-1}^1 P(sum sigma_k = z) da/2 for independent signs with E sigma_k = a e_k."""
    x, w = np.polynomial.legendre.leggauss(n_a)
    n = len(e)
    dist = np.zeros((n_a, 2 * n + 1))
    dist[:, n] = 1.0
    for ek in e:
        p = (1 + x * ek) / 2
        new = np.zeros_like(dist)
        new[:, 1:] += dist[:, :-1] * p[:, None]
        new[:, :-1] += dist[:, 1:] * (1 - p)[:, None]
        dist = new
    mix = (w[:, None] * dist).sum(axis=0) / 2
    return mix.max()


def check_lemma7(out):
    c = 1 / (1 + 3 * math.e ** 2)
    k0 = 4 * c * (1 - c)
    c1 = 0.5 * math.sqrt(math.pi / (2 * k0)) * (math.sqrt(2 * math.pi) + 4)
    out.append(f"== Lemma 7: m * max_z mixture probability (should be <= C1 = {c1:.2f}) ==")
    for n in (20, 100, 400):
        for label, e in (("const 0.5", np.full(n, 0.5)), ("const 0.1", np.full(n, 0.1)),
                         ("0.4(1+k/20)^-7/12", 0.4 * (1 + np.arange(1, n + 1) / 20) ** (-7 / 12))):
            m = e.sum()
            mm = mixture_max(e)
            out.append(f"n={n:4d} e_k={label:18s} m={m:8.2f}  m*max={m * mm:6.3f}  sqrt(n)*max={math.sqrt(n) * mm:6.3f}")


def sample_X(r, k, rng):
    """uniform on X_r = {x in Z^3: |x|_1 <= r, |x|_1 = r mod 2} by rejection from the cube."""
    pts = np.empty((0, 3), dtype=np.int64)
    while len(pts) < k:
        c = rng.integers(-r, r + 1, size=(2 * k, 3))
        l1 = np.abs(c).sum(axis=1)
        c = c[(l1 <= r) & ((l1 - r) % 2 == 0)]
        pts = np.vstack([pts, c])
    return pts[:k]


def collision_sum(r, k, tmax, eta, theta, rng):
    """estimate sum_{t=0}^{tmax} ||p_t||_2^2 from coinciding pairs among k i.i.d. walkers."""
    pos = sample_X(r, k, rng)
    a = rng.uniform(-1, 1, size=(k, 3)) if eta > 0 else None
    big = 2 * (r + tmax) + 1
    npairs = k * (k - 1) / 2
    idx = np.arange(k)
    total = 0.0
    for t in range(tmax + 1):
        if t > 0:
            coord = rng.integers(0, 3, size=k)
            if eta > 0:
                pplus = (1 + eta * (1 + t / r) ** (-theta) * a[idx, coord]) / 2
            else:
                pplus = 0.5
            step = np.where(rng.random(k) < pplus, 1, -1)
            pos[idx, coord] += step
        code = (pos[:, 0] + r + tmax) + big * ((pos[:, 1] + r + tmax) + big * (pos[:, 2] + r + tmax))
        _, cnt = np.unique(code, return_counts=True)
        total += (cnt * (cnt - 1) / 2).sum() / npairs
    return total


def check_collisions(out, k=100000, seed=12345):
    rng = np.random.default_rng(seed)
    theta = 3 / 4 - 1 / (2 * D)
    eta = 0.4
    out.append(f"== Collision proxy E N_c (Monte Carlo, k={k} walkers, d=3, theta={theta:.4f}, eta={eta}) ==")
    rows = []
    for r in (4, 8, 16, 32):
        t0 = time.time()
        sa = collision_sum(r, k, 4 * r * r, 0.0, theta, rng)
        sb = collision_sum(r, k, 64 * r, eta, theta, rng)
        rows.append((r, sa, sb))
        out.append(f"r={r:3d}: (A) free, tmax=4r^2: {sa:.5f}  r*S={r * sa:.4f} | "
                   f"(B) drift, tmax=64r: {sb:.6f}  r^2*S={r * r * sb:.4f}   [{time.time() - t0:.0f}s]")
        print(out[-1], flush=True)
    rs = np.log([x[0] for x in rows])
    for j, lab in ((1, "(A)"), (2, "(B)")):
        slope = np.polyfit(rs, np.log([x[j] for x in rows]), 1)[0]
        out.append(f"fitted log-log slope {lab}: {slope:.3f}")


def check_collisions_strong_drift(out, k=100000, seed=777, rs=(8, 16, 32, 64, 128)):
    """eta = 1: drift dominates diffusion already for r >> (d/eta)^2 = 9 (pre-asymptotics test)."""
    rng = np.random.default_rng(seed)
    theta = 3 / 4 - 1 / (2 * D)
    out.append(f"== Collision proxy, strong drift eta=1 (k={k}, d=3, theta={theta:.4f}, tmax=64r) ==")
    rows = []
    for r in rs:
        t0 = time.time()
        sb = collision_sum(r, k, 64 * r, 1.0, theta, rng)
        rows.append((r, sb))
        out.append(f"r={r:4d}: S={sb:.6f}  r^2*S={r * r * sb:.4f}  r*S={r * sb:.4f}   [{time.time() - t0:.0f}s]")
        print(out[-1], flush=True)
    for j in range(1, len(rows)):
        sl = math.log(rows[j][1] / rows[j - 1][1]) / math.log(rows[j][0] / rows[j - 1][0])
        out.append(f"local slope r={rows[j - 1][0]}->{rows[j][0]}: {sl:.3f}")


def main():
    out = []
    if "--strong" in sys.argv:
        check_collisions_strong_drift(out)
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "checks_out_strong.txt"), "w") as f:
            f.write("\n".join(out) + "\n")
        print("\n".join(out))
        return
    check_lemma4(out)
    print("\n".join(out), flush=True)
    check_lemma7(out)
    print("\n".join(out[-10:]), flush=True)
    if "--no-mc" not in sys.argv:
        check_collisions(out)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "checks_out.txt"), "w") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
