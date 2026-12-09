"""Does R_delta = {x2 < gamma(x1)}, gamma(G(x)) = delta h(x), satisfy (I2) along ALL Knothe rays of mu = Unif(0,1) x Exp(1),
C = {x2 >= h(x1)}?  Rays: from (x1, x2), x2 >= h(x1), to (T1(x1), x2 - h(x1)).  For each sampled ray we compute the worst ratio
max over initial pieces [0, lam'] of |R_delta cap piece| / (delta |piece|)."""
import sys
import numpy as np

trap = np.trapezoid
shape = sys.argv[1] if len(sys.argv) > 1 else 'linear'
delta = float(sys.argv[2]) if len(sys.argv) > 2 else 0.25
H = {'linear': lambda x: 0.3 + 1.2 * x, 'vshape': lambda x: 0.3 + 2.0 * np.abs(x - 0.5),
     'cap': lambda x: 1.4 - 4.0 * (x - 0.5) ** 2, 'steep': lambda x: 0.1 + 2.5 * x}[shape]
x = np.linspace(0, 1, 40001)
e = np.exp(-H(x)); s = trap(e, x)
T1 = np.concatenate([[0], np.cumsum(0.5 * (e[1:] + e[:-1]) * np.diff(x))]) / s
G = delta * x + (1 - delta) * T1
gam = lambda y: np.interp(y, G, delta * H(x))
lam = np.linspace(0, 1, 4001)[1:]
worst = 0.0; arg = None
for x1 in np.linspace(0.0005, 0.9995, 400):
    h1 = float(H(np.array([x1]))[0]); t1 = float(np.interp(x1, x, T1))
    for c in np.concatenate([[0.0], np.geomspace(1e-3, 3.0, 60)]):
        y1 = (1 - lam) * x1 + lam * t1
        y2 = (1 - lam) * (h1 + c) + lam * c
        inB = (y2 < gam(y1)).astype(float)
        cum = np.cumsum(inB) * (lam[1] - lam[0])
        r = float(np.max(cum / (delta * lam)))
        if r > worst:
            worst, arg = r, (x1, c)
print(f"{shape} delta={delta}: worst (I2) ratio of R_delta over sampled rays = {worst:.4f} at (x1, height above h) = {arg}")
