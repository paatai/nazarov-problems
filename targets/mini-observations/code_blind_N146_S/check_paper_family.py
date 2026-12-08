"""Contrast: the two-atom family u_m = m log|z| + (1-m) log|z-2| + H(m) - log 2 of Theorem thm:bns.
Normalised ratio |F| / (|E|^c L^{-2(1-c)}) should grow like L^{1-c} (loss only (log)^{-(1-c)})."""
import mpmath as mp

mp.mp.dps = 40


def x_t(t, m):
    m = mp.mpf(m)
    H = -m * mp.log(m) - (1 - m) * mp.log(1 - m)
    f = lambda X: m * X + (1 - m) * mp.log(2 - mp.e**X) + H - mp.log(2) + t
    X0 = -(t + H - m * mp.log(2)) / m  # from the bounds (eq:xt) of the paper
    return mp.findroot(f, (X0 - 2, X0 + 2), solver="anderson")


for c, delta in [("0.5", "1"), ("0.3", "5")]:
    c_, d_ = mp.mpf(c), mp.mpf(delta)
    if c_ * d_ <= mp.log(2):
        d_ = 2 * mp.log(2) / c_
    print(f"c={c}, delta={mp.nstr(d_, 5)}")
    for m in ["0.1", "0.01", "0.001", "0.0001"]:
        lE, lF = x_t(d_, m), x_t(c_ * d_, m)
        L = -lE
        r = mp.e ** (lF - c_ * lE) * L ** (2 * (1 - c_))
        print(f"   m={m:>7} L={mp.nstr(L, 6):>9} ratio={mp.nstr(r, 6):>9} ratio/L^(1-c)={mp.nstr(r / L ** (1 - c_), 6)}")
