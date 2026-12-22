"""Hostile audit A: independent one-step values in R^3 (K = unit ball) for two explicit radial functions.

  f = 1_B                       (closed form for the lens volume)
  f = min(1,1/|x|) 1_{|x|<R}    (exact antiderivatives on the three pieces)
Printed: ||M_0 f||_p/||f||_p, to be compared with table A of constructor_A.md, Section 11, and with the upper bound of its Section 9(b).
M_0 f(x) is obtained by golden-section refinement of a fine scan in r, so the values are accurate, not only lower bounds.
"""
import numpy as np

def avg(rho, r, R):
    """average over B(x,r), |x|=rho (scalar), r array, of min(1,1/|y|) 1_{|y|<R}   (R=1 gives the indicator of B)"""
    r = np.asarray(r, float)
    lo, hi = np.abs(rho - r), rho + r
    def seg(a, b, e):     # int t^e * t (r^2-(t-rho)^2)/(4 rho) dt over [a,b] clipped to [lo,hi];   weight t^e
        A, B = np.clip(a, lo, hi), np.clip(b, lo, hi)
        def P(t):
            return ((r*r - rho*rho)*t**(2+e)/(2+e) + 2*rho*t**(3+e)/(3+e) - t**(4+e)/(4+e))/(4*rho)
        return P(B) - P(A)
    s = seg(0.0, 1.0, 0) + (seg(1.0, R, -1) if R > 1 else 0.0)
    q = np.maximum(r - rho, 0.0)
    s = s + np.minimum(q, 1.0)**3/3 + (np.clip(q, 1.0, R)**2 - 1.0)/2*(q > 1)
    return 3*s/r**3

def M0(rho, R):
    f = 0.0 if rho >= R else min(1.0, 1/rho)
    lo = max(rho - R, 0.0)
    rs = np.unique(np.concatenate([np.linspace(max(lo, 0.02*rho), rho + min(R, 50*rho) + 1e-9, 1500),
                                   rho + np.linspace(-1, 1, 400)*min(1.0, 0.98*rho),
                                   np.abs(rho - R) + np.linspace(1e-6, 1, 200)*min(rho, R)]))
    rs = rs[rs > 0.01*rho]
    v = avg(rho, rs, R)
    k = int(v.argmax())
    a, b = rs[max(k-1, 0)], rs[min(k+1, len(rs)-1)]
    for _ in range(2):
        g = np.linspace(a, b, 101); w = avg(rho, g, R); j = int(w.argmax())
        a, b = g[max(j-1, 0)], g[min(j+1, 100)]
    return max(f, float(w.max()), float(v.max()))

def ratio(R, ps, n1=700):
    # log grid with clustering at |x| = 1 and |x| = R; outer part analytic tail
    T = 60*R
    u = np.unique(np.concatenate([np.linspace(np.log(0.05), np.log(T), n1), np.log(R) + np.sign(np.linspace(-1, 1, 161))*np.abs(np.linspace(-1, 1, 161))**3*0.7,
                                  np.sign(np.linspace(-1, 1, 161))*np.abs(np.linspace(-1, 1, 161))**3*0.7]))
    rho = np.exp(u)
    m = np.array([M0(x, R) for x in rho])
    out = []
    mass = 1.0/3 + (R*R - 1)/2
    for p in ps:
        num = np.trapezoid(m**p*rho**3, u) + m[0]**p*rho[0]**3/3 + (3*mass)**p*T**(3-3*p)/(3*p-3)
        den = 1.0/3 + (np.log(R) if abs(p-3) < 1e-12 else (R**(3-p) - 1)/(3-p))
        out.append((num/den)**(1/p))
    return out

if __name__ == "__main__":
    ps = [1.2, 1.5, 2.0, 2.5, 2.9, 3.0, 3.2, 4.0]
    print("p:                      ", ps)
    print("1_B                     ", [round(float(x), 5) for x in ratio(1.0, ps)])
    for R in (1e2, 1e4, 1e8):
        q = ratio(R, ps, 900)
        ub = ((1 + 3*np.log(2*R) + 13.5)/(1 + 3*np.log(R)))**(1/3)
        print("min(1,1/|x|), R=%7.0e  " % R, [round(float(x), 5) for x in q], "   bound of Section 9(b) at p=3: %.4f" % ub)
