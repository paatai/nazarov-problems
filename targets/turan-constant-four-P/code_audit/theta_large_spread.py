# Curated by Paata Ivanisvili
# For the question "which lists remain open": lists with large normalised spread. Removing extreme frequencies costs at most r(d)+o(1) per frequency in the mean over E,
# r(d) = min{ (log 2)/d (C2, Lemma 2.2), c(d) (constructor B, Prop. E1) } < log(4/d); the rest of m' frequencies costs at most log(21/d) each (Theorem U).
# So (T4) holds if m' <= theta(d) m, theta = g/(g+log(21/4)), g = log(4/d)-r(d).
import numpy as np
from scipy.integrate import quad
c = lambda d: quad(lambda v: -np.log(np.sin(np.pi * v / (4 + 2 * v))), 0, d)[0] / d
print("   d     r(d)   log(4/d)  gain g(d)  theta(d)")
for d in (.01, .05, .1, .2, .25, .26, .27, .3, .4, .5, .7, .9, 1.):
    r = min(np.log(2) / d, c(d)); g = np.log(4 / d) - r; print("%.2f  %.4f  %.4f   %.4f    %.3f" % (d, r, np.log(4 / d), g, g / (g + np.log(21 / 4))))
ds = np.linspace(.002, 1, 2000); G = [np.log(4 / d) - min(np.log(2) / d, c(d)) for d in ds]; i = int(np.argmin(G)); print("smallest gain %.4f at d = %.3f, theta = %.3f" % (G[i], ds[i], G[i] / (G[i] + np.log(21 / 4))))
