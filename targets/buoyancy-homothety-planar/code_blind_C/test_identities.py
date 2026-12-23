"""Numerical test of the identities and of the monotone quantity G (tests only, not part of the proof).

Body K: support function h (trigonometric polynomial) with h + h'' > 0.
For a direction theta and a depth H the chord ends are x(theta+u2), x(theta-u1).
Phi(s,theta) = integral of <y,e> over the cap of area s.
"""
import numpy as np

def run(coef, n=720, fr=(0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.45, 0.49, 0.5, 0.6)):
    th = 2*np.pi*np.arange(n)/n
    def hd(t, d):
        out = np.zeros_like(t) + (1.0 if d == 0 else 0.0)
        for k, (a, b) in coef.items():
            c, s = np.cos(k*t), np.sin(k*t)
            out += [a*c + b*s, k*(-a*s + b*c), -k*k*(a*c + b*s)][d]
        return out
    h, h1, h2 = hd(th, 0), hd(th, 1), hd(th, 2)
    R = h + h2
    assert R.min() > 0, R.min()
    area = 0.5*np.sum(h*R)*2*np.pi/n
    def X(t):
        a, b = hd(t, 0), hd(t, 1)
        return np.array([a*np.cos(t) - b*np.sin(t), a*np.sin(t) + b*np.cos(t)])
    # primitives on a fine grid for sector integrals
    N = 1 << 15
    g = 2*np.pi*np.arange(N+1)/N
    P = X(g)
    Rg = hd(g, 0) + hd(g, 2)
    hg = hd(g, 0)
    dens = hg*Rg                     # det(x,x')
    def prim(f):
        F = np.zeros(N+1)
        F[1:] = np.cumsum((f[1:] + f[:-1])/2)*(2*np.pi/N)
        return F
    A0, A1, A2 = prim(dens)/2, prim(dens*P[0])/3, prim(dens*P[1])/3
    def ev(F, t):
        k = np.floor(t/(2*np.pi))
        return np.interp(t - 2*np.pi*k, g, F) + k*F[-1]
    e, e1 = np.array([np.cos(th), np.sin(th)]), np.array([-np.sin(th), np.cos(th)])
    def ends(tau):
        lo, hi = th.copy(), th + np.pi
        for _ in range(55):
            mid = (lo + hi)/2
            up = np.sum(X(mid)*e, 0) > tau
            lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
        a = (lo + hi)/2
        lo, hi = th - np.pi, th.copy()
        for _ in range(55):
            mid = (lo + hi)/2
            up = np.sum(X(mid)*e, 0) > tau
            lo, hi = np.where(up, lo, mid), np.where(up, mid, hi)
        return (lo + hi)/2, a
    def cap(tau):
        b, a = ends(tau)
        p, q = X(a), X(b)
        tri = 0.5*(q[0]*p[1] - q[1]*p[0])
        S = ev(A0, a) - ev(A0, b) - tri
        G = np.array([ev(A1, a) - ev(A1, b), ev(A2, a) - ev(A2, b)]) - tri*(p + q)/3
        return S, G, p, q
    hm = hd(th + np.pi, 0)
    def level(s):
        lo, hi = -hm.copy(), h.copy()
        for _ in range(50):
            mid = (lo + hi)/2
            S = cap(mid)[0]
            big = S > s
            lo, hi = np.where(big, mid, lo), np.where(big, hi, mid)
        t = (lo + hi)/2
        S, G, p, q = cap(t)
        l = np.sum((p - q)*e1, 0)
        rb = np.sum((p + q)*e1, 0)/2
        Phi = np.sum(G*e, 0)
        return t, l, rb, Phi
    w = 2*np.pi/n
    def quant(s):
        t, l, rb, Phi = level(s)
        a = 0.5*np.sum(Phi*l**3/12)*w
        a1 = np.sum(t*l**3/12)*w
        AF = 0.5*np.sum(t**2 - rb**2)*w
        J = np.sum(l**2)*w
        D = (a1/2)**2 - a*AF
        Gq = (a1**2/2 - 2*area*a)/a**(4/3)
        F = np.fft.fft(Phi); k = np.fft.fftfreq(n, 1/n)
        res = np.abs(np.real(np.fft.ifft((1 - k**2)*F*(np.abs(k) < 60))) - l**3/12).max()
        rho = J/(1152*np.pi**2*a)**(1/3)
        return a, a1, AF, J, D, Gq, res, rho
    Om = np.sum(R**(2/3))*w
    G0 = -0.25*12**(2/3)*Om/area**(1/3)
    print("area", area, "G(0+) predicted", G0, "rho(K)", Om/(8*np.pi**2*area)**(1/3))
    print("  s/|K|      a        a'        A(F)+J/8-|K|  PDE resid   D          G         G'(num)     G'(formula)  a''(num)-(2|K|-J/3)  rho")
    for f in fr:
        s = f*area
        d = 1e-3*area*min(1, 5*f)
        q0, qp, qm = quant(s), quant(s + d), quant(s - d)
        a, a1, AF, J, D, Gq, res, rho = q0
        Gn = (qp[5] - qm[5])/(2*d)
        Gf = -(8/3)*a1*D/a**(7/3)
        a2 = (qp[1] - qm[1])/(2*d)
        print("  %.3f  %.6f  %+.6f  %+.2e     %.1e   %+.3e  %+.6f  %+.5e  %+.5e  %+.2e   %.6f"
              % (f, a, a1, AF + J/8 - area, res, D, Gq, Gn, Gf, a2 - (2*area - J/3), rho))

if __name__ == "__main__":
    print("disc-like, mode 3"); run({3: (0.06, 0.0)})
    print("modes 1,2,3,4,5"); run({1: (0.3, -0.2), 2: (0.1, 0.04), 3: (0.03, 0.01), 4: (0.0, 0.01), 5: (0.002, 0.0)})
    print("nearly triangular"); run({3: (0.12, 0.0), 6: (0.0, 0.0)})
