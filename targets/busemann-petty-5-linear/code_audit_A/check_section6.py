# Curated by Paata Ivanisvili
# Test of (2.1), (6.1) and of the conclusion theta <= C eps of Lemma 6.1 (evidence only).
# These statements use b = 1/h only, so they can be tested on every smooth symmetric body with Eb = 1
# (with ||b-1||_2 <= eps/lambda_2 in place of (5.1)).  Bodies of revolution: everything depends on t = <v,e>, v = (sin a, cos a).
import math
import numpy as np

def body(kind, n, s, N=6001):
    a = np.linspace(0, math.pi, N)[1:-1]              # angle to the axis
    w = np.sin(a)**(n-2); w /= w.sum()
    if kind == "ellipsoid":                           # axis length s, other axes 1
        h = lambda x: np.sqrt(s*s*np.cos(x)**2+np.sin(x)**2)
        rho = 1/np.sqrt(np.cos(a)**2/s**2+np.sin(a)**2)
    else:                                             # h^p = |s cos|^p + sin^p in the plane of (axis, radius): l_q-sum of a segment and a ball
        p = kind; q = p/(p-1)
        h = lambda x: (np.abs(s*np.cos(x))**p+np.sin(x)**p)**(1/p)
        rho = (np.abs(np.cos(a)/s)**q+np.sin(a)**q)**(-1/q)
    H = h(a); c = np.sum(w/H); d = 1e-4               # dilation with E(1/h) = 1
    b = 1/(c*H); B = lambda x: 1/(c*h(x))
    b1 = (B(a+d)-B(a-d))/(2*d); b2 = (B(a+d)-2*B(a)+B(a-d))/d**2
    Lb = b2+(n-2)*np.cos(a)/np.sin(a)*b1
    return a, w, c*H, c*rho, b, Lb

print("kind, n, s: slack in (2.1) for 4 functions g (rhs-lhs, must be >= 0), E(Delta b), theta, eps, theta/eps, max h/min h")
rows = []; worst = 1e9
for n in (6, 12, 40, 200, 1000):
    for kind, s in [("ellipsoid", 1.5), ("ellipsoid", 0.5), (3.0, 1.0), (4.0, 1.4), (2.5, .7)]:
        a, w, h, rho, b, Lb = body(kind, n, s)
        E = lambda f: float(np.sum(w*f))
        L = (n-1)*np.log(rho); D = 1-rho/h; q = np.exp(L-L.max()); p = q/E(q)
        eps = math.sqrt(E(Lb**2)); th = E(abs(p-1)); sl = []
        for g, dg in [(lambda x: x, lambda x: 1+0*x), (np.tanh, lambda x: 1/np.cosh(np.clip(x, -300, 300))**2),
                      (lambda x: np.minimum(0, np.maximum(-1, x+1)), lambda x: ((x > -2) & (x < -1))*1.0),
                      (lambda x: np.minimum(0, np.exp(np.minimum(x, 0))-1), lambda x: np.exp(np.minimum(x, 0))*(x < 0))]:
            l, r = (n-1)*E(dg(L)*b*D), E(g(L)*Lb); sl.append((r-l)/max(1e-12, abs(r)+abs(l)))
        worst = min(worst, min(sl))
        rows.append(th/eps)
        print("  %-9s n=%4d s=%.1f: %s  %.0e  %.3f %.3f  %.3f  %.2f" % (kind, n, s, " ".join("%.3f" % x for x in sl), E(Lb), th, eps, th/eps, h.max()/h.min()))
print("smallest relative slack %.4f; theta/eps between %.3f and %.3f" % (worst, min(rows), max(rows)))
