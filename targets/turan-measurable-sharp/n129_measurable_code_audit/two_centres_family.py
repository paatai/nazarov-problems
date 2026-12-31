# Curated by Paata Ivanisvili
"""Hostile audit A of N129 (measurable sets).  Exact families of sums with two centres; test of Lemma 7(a) (count) and Lemma 7(b) (folding bound).

Family: Q_1 a monic polynomial of degree K with zeros z_j, Q_2(s) = c conj(Q_1(conj s)), |c| = 1, so |Q_1| = |Q_2| on R.
Lambda = N+1 consecutive real solutions of  e^{ixd} Q_1(x) = Q_2(x),   f(t) = sum_lambda Q_1(lambda) e^{i lambda t}/omega'(lambda).
Then B_0 = Q_1, B_d = Q_2 exactly, f has zeros of multiplicity N-K at t = 0 and t = d.

Printed: (1) max over intervals J with end points in Lambda of  #(Lambda cap J) - |J| d/2pi   compared with K_1 + K_2 + 1 = 2K + 1
             (the exact zero count for quasi-polynomials; the corrected Lemma 7(a) has 35 eps_B N in place of 2K+1, K <= eps_B N);
         (2) the number of real critical points of arg Xi (at most 2K here);
         (3) sup_{|x| <= 3d} |f(x)|^{1/N} / (d/(pi b_0)),  b_0 = (N!/S_0)^{1/N}, S_0 = max_{|s| <= R1} |Q_1|, R1 = 2 max |lambda|.
"""
import sys
import mpmath as mp
import numpy as np

mp.mp.dps = 90


def run(N, K, d, rng, hscale, low):
    # zeros of Q_1: real parts in the middle of the spectrum, imaginary parts of size hscale (all in the lower half-plane if low)
    step = 2 * np.pi / float(d)
    xs = rng.uniform(-0.15 * N * step, 0.15 * N * step, K)
    hs = hscale * step * rng.uniform(0.05, 1.0, K)
    sg = -np.ones(K) if low else rng.choice([-1.0, 1.0], K)
    z = [mp.mpc(float(x), float(s * h)) for x, h, s in zip(xs, hs, sg)]
    gam = mp.mpf(float(rng.uniform(0, 2 * np.pi)))

    def phase(x):
        return x * d + 2 * sum(mp.arg(x - zj) if zj.imag < 0 else -mp.arg(zj - x) + (0 if zj.imag > 0 else 0) for zj in z) + gam
    # continuous branch: for Im z < 0, x - z has positive imaginary part, arg in (0,pi) decreasing in x;
    # for Im z > 0, x - z has negative imaginary part: arg(x - z) = arg(z - x) - pi in (-pi,0), increasing in x.

    def ph(x):
        s = x * d + gam
        for zj in z:
            s += 2 * (mp.arg(x - zj))
        return s
    L0 = 0.5 * (N + 8 * K + 6) * step
    grid = np.concatenate([np.linspace(-L0, L0, 6001)] + [xs[j] + np.concatenate([-np.geomspace(1e-7, 1, 300), [0], np.geomspace(1e-7, 1, 300)]) * 5 * step for j in range(K)])
    grid = np.unique(np.clip(grid, -L0, L0))

    def phf(x):
        s = x * float(d) + float(gam)
        for zj in z:
            s = s + 2 * np.angle(x - complex(zj))
        return s
    vals = phf(grid) / (2 * np.pi)
    der = np.diff(vals)
    crit = int(np.sum(np.sign(der[1:]) != np.sign(der[:-1])))
    sol = []
    for a, b, u, v in zip(grid[:-1], grid[1:], vals[:-1], vals[1:]):
        lo, hi = min(u, v), max(u, v)
        for n in range(int(np.floor(lo)) + 1, int(np.floor(hi)) + 1):
            A, B = mp.mpf(float(a)), mp.mpf(float(b))
            g = lambda x: ph(x) / (2 * mp.pi) - n
            ga = g(A)
            for _ in range(60):
                m = (A + B) / 2
                gm = g(m)
                if (gm > 0) == (ga > 0):
                    A, ga = m, gm
                else:
                    B = m
            # Newton polish for full precision
            x = (A + B) / 2
            for _ in range(6):
                dg = (d + 2 * sum((zj.imag) / abs(x - zj) ** 2 for zj in z)) / (2 * mp.pi)
                if dg == 0:
                    break
                x -= g(x) / dg
            sol.append(x)
    sol.sort()
    mid = len(sol) // 2
    lam = sol[mid - (N + 1) // 2: mid - (N + 1) // 2 + N + 1]
    if len(lam) != N + 1:
        return None
    dd = float(d) / (2 * np.pi)
    lf = [float(l) for l in lam]
    exc = max((j - i + 1) - (lf[j] - lf[i]) * dd for i in range(N + 1) for j in range(i, N + 1))
    # coefficients
    c = []
    for j, l in enumerate(lam):
        w = mp.mpf(1)
        for k, m in enumerate(lam):
            if k != j:
                w *= l - m
        c.append(mp.fprod(l - zj for zj in z) / w)
    chk0 = abs(sum(c)) / max(abs(x) for x in c)
    chkd = abs(sum(cj * mp.exp(1j * l * d) for cj, l in zip(c, lam))) / max(abs(x) for x in c)
    best = mp.mpf(0)
    for k in range(-240, 241):
        x = 3 * d * mp.mpf(k) / 240 + d / 97
        v = abs(sum(cj * mp.exp(1j * l * x) for cj, l in zip(c, lam)))
        best = max(best, v)
    R1 = 2 * max(abs(l) for l in lf)
    S0 = max(abs(mp.fprod(R1 * mp.expjpi(2 * mp.mpf(k) / 64) - zj for zj in z)) for k in range(64))
    b0 = (mp.factorial(N) / S0) ** (mp.mpf(1) / N)
    ratio = best ** (mp.mpf(1) / N) / (d / (mp.pi * b0))
    return exc, crit, float(ratio), float(chk0), float(chkd)


def main():
    rng = np.random.default_rng(5)
    print('  N  K   d    hscale low |  max #(J)-|J|d/2pi   2K+1   crit.pts (<=2K) |  sup|f|^{1/N}/(d/(pi b))   | |f(0)|, |f(d)| rel.')
    worst = 0
    for N, K in [(20, 0), (20, 1), (20, 2), (30, 3), (30, 4), (40, 2)]:
        for hs in (0.02, 0.3, 2.0):
            for low in (True, False):
                r = None
                for _ in range(3):
                    r = run(N, K, mp.mpf(2), rng, hs, low)
                    if r:
                        break
                if r is None:
                    continue
                print('%4d %2d %4.1f %6.2f %5s | %12.4f %12d %10d       | %14.4f              | %.1e %.1e' % (N, K, 2.0, hs, low, r[0], 2 * K + 1, r[1], r[2], r[3], r[4]))
                worst = max(worst, r[0] - (2 * K + 1))
                sys.stdout.flush()
    print('max of  #(J) - |J|d/2pi - (2K+1):', worst, '(must be <= 0)')


if __name__ == '__main__':
    main()
