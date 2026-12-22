# Curated by Paata Ivanisvili
# Theorem 4 (c), d <= 11, l = 0.  arg k_0 <= omega(a) + sum_{j=1}^{D-1} omega(a+j), D = ceil(Delta), a = a_2 in (-1/2,0),
# omega(a) = pi - arctan(y/|a|) - arctan(y/(a+h)), omega(x) = arctan(y/x) - arctan(y/(x+h)) for x > 0.
# Printed: max over y, a, h of  sum_{j>=1} omega(a+j) - arctan(y/|a|) - arctan(y/(a+h))  (negative <=> arg k_0 < pi),
# for h in (2, h_max], D-1 < Delta, h + Delta < 6.5; also with the crude bound a = -1/2 in the positive terms.
import numpy as np

y = np.concatenate([np.geomspace(1e-4, 1, 3000), np.linspace(1, 80, 8000)])
om = lambda x, h: np.arctan(y / x) - np.arctan(y / (x + h))
for D in (3, 4, 5):
    hmax = 6.5 - (D - 1)
    w1, w2 = -9, -9
    for h in np.linspace(2.0, hmax, 60):
        for a in np.linspace(-0.4999, -1e-3, 60):
            g = sum(om(a + j, h) for j in range(1, D)) - np.arctan(y / -a) - np.arctan(y / (a + h))
            if g.max() > w1:
                w1, p1 = g.max(), (h, a, y[g.argmax()])
        g = sum(om(j - 0.5, h) for j in range(1, D)) - np.arctan(2 * y) - np.arctan(y / h)
        if g.max() > w2:
            w2, p2 = g.max(), (h, y[g.argmax()])
    print("D=%d, h <= %.2f: max = %.4f at (h,a,y)=%s;  crude: %.4f at (h,y)=%s" % (D, hmax, w1, np.round(p1, 3), w2, np.round(p2, 3)))
