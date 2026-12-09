"""Hostile audit B, item 6: independent check of Proposition K2's criteria for mu = Unif(0,1) x Exp(1)
(constructor_B.md 6, Remark (3)) and of the values mu(R_delta)/chi(1-s).

T1(x) = int_0^x e^{-h}/s, D = T1 - x, T1' = e^{-h}/s.
(a) <= D h' >= 0 on I.  (b) <=> T1' h (1+h) >= h + D h' on I (given (a)).
Also re-derives (b) by brute force: rho(lam) = e^{-(1-lam)h} * |det DPhi| monotone in lam, on a grid.
mu(R_delta) = int (1 - e^{-delta h}) (delta + (1-delta) T1') dx ;  chi(1-s) = 1 - s^delta;
identity check: 1 - mu(R_delta) = s^delta int a^delta (delta + (1-delta) a) dx, a = T1'."""
import mpmath as mp
import numpy as np

mp.mp.dps = 30
shapes = {
    'linear 0.3+1.2x': (lambda x: 0.3 + 1.2 * x, lambda x: 1.2),
    'V-shape 0.3+2|x-1/2|': (lambda x: 0.3 + 2 * abs(x - 0.5), lambda x: 2 * mp.sign(x - 0.5)),
    'cap 1.4-4(x-1/2)^2': (lambda x: 1.4 - 4 * (x - 0.5) ** 2, lambda x: -8 * (x - 0.5)),
    'steep 0.1+2.5x': (lambda x: 0.1 + 2.5 * x, lambda x: 2.5),
}
for name, (h, hp) in shapes.items():
    pts = [0, 0.5, 1] if 'V' in name else [0, 1]
    s = mp.quad(lambda x: mp.e ** (-h(x)), pts)
    def T1(x):
        if x <= 0.5 or 'V' not in name:
            return mp.quad(lambda y: mp.e ** (-h(y)), [0, x]) / s
        return mp.quad(lambda y: mp.e ** (-h(y)), [0, 0.5, x]) / s
    xs = [mp.mpf(i) / 2000 for i in range(2001)]
    margins = []; dh = []
    for x in xs:
        a = mp.e ** (-h(x)) / s
        D = T1(x) - x
        margins.append(a * h(x) * (1 + h(x)) - h(x) - D * hp(x))
        dh.append(D * hp(x))
    i = int(np.argmin([float(m) for m in margins]))
    print(f"{name:24s}: min D h' = {mp.nstr(min(dh), 6)}  (a) {'OK' if min(dh) >= -1e-20 else 'FAILS'};"
          f"  min margin (b) = {mp.nstr(margins[i], 6)} at x1 = {mp.nstr(xs[i], 4)}")
    # brute force rho monotonicity on a coarse grid
    lam = np.linspace(0, 1, 201)
    worst = np.inf
    for x in xs[::20]:
        a = float(mp.e ** (-h(x)) / s); D = float(T1(x) - x); hh = float(h(x)); hpp = float(hp(x))
        det = hh * ((1 - lam) + lam * a) + D * (1 - lam) * hpp
        rho = np.exp(-(1 - lam) * hh) * det
        worst = min(worst, float(np.min(np.diff(np.log(rho)))))
    print(f"{'':24s}  brute force min d log rho on grid = {worst:+.3e}")
    for dl in (0.25, 0.5, 0.8):
        muR = mp.quad(lambda x: (1 - mp.e ** (-dl * h(x))) * (dl + (1 - dl) * mp.e ** (-h(x)) / s), pts)
        chi = 1 - s ** dl
        alt = s ** dl * mp.quad(lambda x: (mp.e ** (-h(x)) / s) ** dl * (dl + (1 - dl) * mp.e ** (-h(x)) / s), pts)
        print(f"{'':24s}  delta={dl}: mu(R_delta)/chi(1-s) = {mp.nstr(muR / chi, 6)}   identity residual {mp.nstr(1 - muR - alt, 3)}")
