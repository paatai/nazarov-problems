"""Check of Step 3 of Theorem G: worst-case kernel sum
S(y) = sum_{x != y} (y/x) K(x,y),  with |lambda-mu| = |x-y| (minimal separation), |sin pi(lambda-mu)|/pi = kappa|log(y/x)|,
K = kappa|log(y/x)|/|x-y|                      if x >= 2^J (J = floor(log2 y)),
K = kappa|log(y/x)| * min(1/(y-x), x/(eps^2 (y-x)^2))   if x < 2^J  (delta_{j(mu)} >= eps^2/x),
summed over 1 <= x <= X_max.  Compared with the proved bound kappa*(7 + 2log2 + 12L + 4L^2), L = log(1/eps)."""
import numpy as np

for eps in [0.0119, 0.05, 0.0845, 0.2]:
    L = np.log(1 / eps)
    bound = 7 + 2 * np.log(2) + 12 * L + 4 * L * L
    worst = 0.0
    wy = None
    for y in list(range(1, 200)) + list(np.unique(np.logspace(np.log10(200), 5, 120).astype(int))):
        Xmax = 200 * y + 1000
        x = np.arange(1, Xmax + 1, dtype=float)
        x = x[x != y]
        J = int(np.floor(np.log2(y)))
        lg = np.abs(np.log(y / x))
        d = np.abs(x - y)
        K = np.where(x >= 2 ** J, lg / d, lg * np.minimum(1 / d, x / (eps ** 2 * d ** 2)))
        S = np.sum((y / x) * K)
        # tail x > Xmax: (y/x) log(x/y)/(x-y) <= 2 y log(x/y)/x^2, integral bound
        tail = 2 * y * (np.log(Xmax / y) + 1) / Xmax
        S += tail
        if S > worst:
            worst, wy = S, y
    print("eps=%.4f  max_y S(y)/kappa = %.3f (at y=%d)   proved bound = %.3f   ratio = %.3f" % (eps, worst, wy, bound, worst / bound))
