#!/usr/bin/env python3
"""Evidence for B3 (lower bound W_j >= c q^j M_j for every q < kappa when A(j)/j -> oo).

P_j(lam) = d^j/dx^j exp(i lam (phi(x) - phi(x0))) at x0 equals Q_j(i lam a), a = phi'(x0),
Q_j(mu) = j! [u^j] exp(mu Delta(u)), Delta(u) = (phi(x0+u) - phi(x0))/a, Q_j monic of degree j.

For each j we report
  * the number of zeros of Q_j of modulus >= rho1 = (1-eta) kappa sqrt(lam0 j), lam0 = A(j)
    (Lemma 4.1 predicts O(log j) + O(j^{3/2}/sqrt(lam0)) = o(j) such zeros),
  * ratio(lam) = (|Q_j(i lam a)| / (kappa lam)^j)^{1/j} on the window [(1-eta) lam0, lam0]:
    min, max, and the value at lam0 (B3 needs max -> 1; Lemma 4.3 gives max >= (1-eta)(1-o(1))).
For comparison, lam0 = j (the analytic scale, where B3's hypothesis fails) is also reported.

Usage: nice -n 10 python3 b3_zeros_window.py [Jmax]
"""
import math
import sys
import time

import mpmath as mp

mp.mp.dps = 160
ETA = mp.mpf("0.1")


def taylor_sine(b, J):
    """phi(x) = x - (b/2pi) sin(2 pi x); kappa = 1+b at x0 = 1/2; Delta odd."""
    b = mp.mpf(b)
    tp = 2 * mp.pi
    d = [mp.mpf(0)] * (J + 2)
    d[1] = mp.mpf(1)
    for k in range(3, J + 2, 2):
        d[k] = b / tp * (-1) ** ((k - 1) // 2) * tp ** k / mp.factorial(k) / (1 + b)
    return d, 1 + b, mp.mpf("0.5")


def taylor_two_sines(b, c, J):
    """phi(x) = x - (b/2pi) sin(2 pi x) - (c/4pi) sin(4 pi x), maximum of phi' at an
    interior point x0 with cos(2 pi x0) = -b/(4c) (valid for b < 4c); Delta has both parities."""
    b, c = mp.mpf(b), mp.mpf(c)
    tp, fp = 2 * mp.pi, 4 * mp.pi
    x0 = mp.acos(-b / (4 * c)) / tp
    a = 1 - b * mp.cos(tp * x0) - c * mp.cos(fp * x0)
    d = [mp.mpf(0)] * (J + 2)
    d[1] = mp.mpf(1)
    for k in range(2, J + 2):
        dk = -(b / tp) * tp ** k * mp.sin(tp * x0 + k * mp.pi / 2) - (c / fp) * fp ** k * mp.sin(
            fp * x0 + k * mp.pi / 2
        )
        d[k] = dk / mp.factorial(k) / a
    # sanity: kappa = max phi' on a grid
    grid = max(1 - b * mp.cos(tp * t / 4000) - c * mp.cos(fp * t / 4000) for t in range(4001))
    assert abs(grid - a) < mp.mpf("1e-5"), (grid, a)
    return d, a, x0


def exp_series_polys(d, J):
    """E[k][n] = coefficient of mu^n in [u^k] exp(mu Delta(u)), via (k+1) e_{k+1} = mu sum (i+1) d_{i+1} e_{k-i}."""
    dd = [(i + 1) * d[i + 1] for i in range(J + 1)]
    E = [[mp.mpf(1)]]
    for k in range(J):
        new = [mp.mpf(0)] * (k + 2)
        for i in range(k + 1):
            ci = dd[i]
            if ci == 0:
                continue
            for n, v in enumerate(E[k - i]):
                new[n + 1] += ci * v
        inv = mp.mpf(1) / (k + 1)
        E.append([v * inv for v in new])
    return E


def horner(coeffs, z):
    acc = mp.mpc(0)
    for cf in reversed(coeffs):
        acc = acc * z + cf
    return acc


def zeros_inside(coeffs, R, base=None):
    """Number of zeros of the polynomial (coeffs[n] = coefficient of z^n) in |z| < R, by an
    adaptively refined winding number on |z| = R."""
    deg = len(coeffs) - 1
    K = base or (16 * deg + 64)

    def val(t):
        return horner(coeffs, R * mp.expj(t))

    total = mp.mpf(0)
    ts = [2 * mp.pi * k / K for k in range(K + 1)]
    vals = [val(t) for t in ts]
    stack = [(ts[k], ts[k + 1], vals[k], vals[k + 1], 0) for k in range(K)]
    while stack:
        t0, t1, v0, v1, depth = stack.pop()
        dphi = mp.arg(v1 / v0)
        if abs(dphi) > 0.5 and depth < 30:
            tm = (t0 + t1) / 2
            vm = val(tm)
            stack.append((t0, tm, v0, vm, depth + 1))
            stack.append((tm, t1, vm, v1, depth + 1))
        else:
            total += dphi
    return int(mp.nint(total / (2 * mp.pi)))


def ratios(Q, a, kappa, j, lam0, npts=60):
    out = []
    for t in range(npts + 1):
        lam = lam0 * (1 - ETA * t / npts)
        val = abs(horner(Q, mp.mpc(0, 1) * lam * a))
        out.append(mp.exp((mp.log(val) - j * mp.log(kappa * lam)) / j))
    return min(out), max(out), out[0]


def run(name, d, a, kappa, js):
    J = max(js)
    t0 = time.time()
    E = exp_series_polys(d, J)
    print(f"\n## {name}: kappa = {mp.nstr(kappa, 8)}  (series to order {J} in {time.time() - t0:.1f}s)")
    print(" j | lam0=jlog(j+e) | #zeros>=rho1 | log j | j^1.5/sqrt(lam0) | ratio min/max/at lam0 (window) | ratio at lam=j")
    for j in js:
        Q = [mp.factorial(j) * v for v in E[j]]
        assert abs(Q[-1] - 1) < mp.mpf("1e-40")
        lam0 = j * mp.log(j + mp.e)
        rho1 = (1 - ETA) * kappa * mp.sqrt(lam0 * j)
        n_large = j - zeros_inside(Q, rho1)
        rmin, rmax, r0 = ratios(Q, a, kappa, j, lam0)
        lam_c = mp.mpf(j)
        rc = mp.exp((mp.log(abs(horner(Q, mp.mpc(0, 1) * lam_c * a))) - j * mp.log(kappa * lam_c)) / j)
        print(
            f"{j:3d} | {float(lam0):10.1f} | {n_large:4d} | {math.log(j):5.2f} | {float(j**1.5 / mp.sqrt(lam0)):7.2f} | "
            f"{float(rmin):.4f} / {float(rmax):.4f} / {float(r0):.4f} | {float(rc):.4f}"
        )
        sys.stdout.flush()


def main():
    Jmax = int(sys.argv[1]) if len(sys.argv) > 1 else 160
    js = [j for j in (10, 20, 40, 80, 120, 160, 200, 240) if j <= Jmax]
    d, kappa, x0 = taylor_sine("0.5", Jmax)
    run("phi = x - (0.5/2pi) sin 2pi x, x0 = 1/2", d, kappa, kappa, js)
    d, a, x0 = taylor_two_sines("0.5", "0.2", Jmax)
    run(f"phi = x - (0.5/2pi) sin 2pi x - (0.2/4pi) sin 4pi x, x0 = {mp.nstr(x0, 6)}", d, a, abs(a), js)


if __name__ == "__main__":
    main()
