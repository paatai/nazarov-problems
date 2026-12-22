# Curated by Paata Ivanisvili
"""Are the minima in radial_small_lambda.txt an effect of the cell size?  lambda = 0.02: minimize with cells 0.05, then evaluate the same function with
cells 0.025 and 0.0125 (phi interpolated linearly in log phi, more accurate), and continue the descent there.  Evidence only."""
import numpy as np
from radial_minimize import J_and_grad
from radial_small_lambda_tools import setup, descend
lam, g, dl = .02, .4, .05; T = 12 + 3.5/g
n, KF, KFc = setup(lam, T, dl); T = n*dl; x = np.arange(n)*dl; top = T - 8
psi = np.maximum(np.where(x <= top, g*(x - top), -4*(x - top)), -14.)
J, p = descend(psi, KF, KFc, 1500, .01); print(f"cells {dl}: J/lambda = {J/lam:.3f}")
for k in (2, 4):
    d2 = dl/k; n2, KF2, KFc2 = setup(lam, T, d2); x2 = np.arange(n2)*d2 - (dl - d2)/2
    q = np.interp(x2 % T, np.r_[x, T], np.r_[p, p[0]]); print(f"cells {d2}: the same function J/lambda = {J_and_grad(q, KF2, KFc2)[0]/lam:.3f}", end="")
    print(f";  after further descent {descend(q, KF2, KFc2, 500, .004)[0]/lam:.3f}")
