"""Independent exact check of the obstruction P7 (constructor_A.md §9) and one N7 cone value.

mu = e^x dx on (-inf,0), x0 = log m, C = [x0,0), T: mu_C -> mu increasing, X = T^{-1}.
(H_T) <=> G(t) := |B cap (x0-t, x0)| <= delta*Lambda(t), Lambda(t) = log(e^t + 1 - m), all t > 0.
G is piecewise linear (slope 1 inside B, 0 outside); delta*Lambda - G is decreasing on slope-1 pieces and
increasing on slope-0 pieces (0 < delta*Lambda' < 1), so its minimum over each piece is at the end of a
B-block: t = l and t = l + D + j h + delta h (j >= 0). We check those breakpoints (exact, mpmath) plus a grid.
"""
import mpmath as mp
import numpy as np

mp.mp.dps = 40


def check(delta, m, l, h, jmax=200000):
    delta, m, l, h = map(mp.mpf, (delta, m, l, h))
    x0 = mp.log(m)
    Lam = lambda t: mp.log(mp.e ** t + 1 - m)
    D = (1 - delta) * (l / delta + h)
    y0 = x0 - l - D
    # l <= l*(m) ?
    lstar = mp.findroot(lambda s: delta * Lam(s) - s, l)
    def G(t):
        g = min(t, l)
        s = t - l - D
        if s > 0:
            q = mp.floor(s / h); r = s - q * h
            g += q * delta * h + min(r, delta * h)
        return g
    margins = [delta * Lam(l) - G(l)]
    t = l + D + delta * h
    j = 0
    while j < jmax and t < 60:
        margins.append(delta * Lam(t) - G(t))
        j += 1
        t = l + D + j * h + delta * h
    grid = [mp.mpf(s) for s in np.linspace(1e-6, 30, 20001)]
    margins_grid = [delta * Lam(s) - G(s) for s in grid]
    muB = m * (1 - mp.e ** (-l)) + mp.e ** y0 * (1 - mp.e ** (-delta * h)) / (1 - mp.e ** (-h))
    muA = 1 - muB
    phiC = (1 - m) ** delta
    return dict(lstar=lstar, min_break=min(margins), min_grid=min(margins_grid), muB_over_chi=muB / (1 - phiC),
                muA=muA, phiC=phiC, nbreak=len(margins))


if __name__ == "__main__":
    r = check(0.5, 0.01, 0.47, 1e-3)
    print("concrete instance delta=1/2, m=1/100, l=0.47, h=1e-3:")
    for k, v in r.items():
        print("  ", k, mp.nstr(v, 10) if not isinstance(v, int) else v)
    print("scan (delta, m): l = l*(m)/2 ... l*(m), h = 1e-3")
    for delta in [0.1, 0.2, 0.5, 0.8, 0.95]:
        for m in [0.001, 0.01, 0.05, 0.2, 0.5]:
            dm, mm = mp.mpf(delta), mp.mpf(m)
            Lam = lambda t: mp.log(mp.e ** t + 1 - mm)
            lstar = mp.findroot(lambda s: dm * Lam(s) - s, 0.3)
            best = None
            for frac in [0.25, 0.5, 0.75, 0.9, 1.0]:
                rr = check(delta, m, float(lstar * frac), 1e-3, jmax=20000)
                if best is None or rr["muB_over_chi"] > best[1]["muB_over_chi"]:
                    best = (frac, rr)
            frac, rr = best
            print(f"delta={delta} m={m}: l*={mp.nstr(lstar,6)} best l=l*·{frac}: mu(B)/chi(m)={mp.nstr(rr['muB_over_chi'],6)}"
                  f"  min (H_T) margin: breaks {mp.nstr(rr['min_break'],3)}, grid {mp.nstr(rr['min_grid'],3)}"
                  f"  mu(A)={mp.nstr(rr['muA'],8)} < phi(mu(C))={mp.nstr(rr['phiC'],8)}: {rr['muA'] < rr['phiC']}")
