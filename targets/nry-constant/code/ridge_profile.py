"""Profile K(c) = max_{m,t} J(m,t,c) of the reduced 3-parameter problem (evidence; shows the ridge joining the
pentagon optimum (c=0) to the trapezoid optimum (m=0, c = 2-2/sqrt3))."""
from scipy.optimize import minimize

KAPPA = 0.0902865829580702808890


def Jm(m, t, c):
    num = (1 - t) * (4 * m * (1 + t + t ** 2) - m ** 2 * (t ** 2 + 2 * t + 3) + 4 * c - 3 * c ** 2) - c * m * (6 - 4 * t)
    den = 12 * (1 - t + m * t) * (2 - m * (1 - t) - c)
    return num / den


for c in [0, 0.001, 0.01, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.8, 0.845, 0.9]:
    best = None
    for x0 in ([0.816, 0.2228], [0.5, 0.1], [0.3, 0.05], [max(0.01, 1 - c - 0.05), 0.2], [0.1, 0.5]):
        r = minimize(lambda p: -Jm(p[0], p[1], c), x0, method='L-BFGS-B', bounds=[(0, 1 - c), (0, 0.999)],
                     options={'ftol': 1e-16, 'gtol': 1e-14})
        if best is None or -r.fun > best[0]:
            best = (-r.fun, r.x)
    print("c=%6.3f  K(c)=%.12f  kappa-K(c)=%.3e  argmax (m,t)=(%.6f, %.6f)" % (c, best[0], KAPPA - best[0], *best[1]))
