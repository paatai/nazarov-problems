# Curated by Paata Ivanisvili
# Lemma 4.2 (formula (4.6)), Lemma 4.3 (relations at z=1), (4.5), Lemma 6.1 (first order), numerically.
import numpy as np
from kern import *
rng = np.random.default_rng(11)

def Iop(rho, eta, y0, y, n=60):
    th, w = gj(n, rho-1)
    y = np.atleast_1d(y)
    return np.array([(yy-y0)**rho*np.sum(w*eta(y0+(yy-y0)*th))/gamma(rho) for yy in y])

def G_of(H, d, y0, eta, n=60):
    gl, gw = np.polynomial.legendre.leggauss(n); gl = (gl+1)/2; gw = gw/2
    def G(yv):
        yv = np.atleast_1d(yv); out = np.zeros(yv.shape)
        it = np.nditer(yv, flags=['multi_index'])
        for v in it:
            a = abs(float(v)); sg = 1 if v > 0 else -1
            if a <= y0: continue
            t = y0+(a-y0)*gl
            out[it.multi_index] = -sg*a*(a-y0)*np.sum(gw*eta(t)/((d-1)*H.pqX(sg*t)[0]**(d-2)*t**2))
        return out
    return G

print("Lemma 4.2: both sides of (4.6)")
for d in (3, 4, 5, 6):
    m = (d-2)/2; rho = m+1
    c = np.zeros(8); c[0] = 1; c[1:] = rng.normal(size=7)*0.02
    H = Profile(c); y0 = 0.6
    pc = rng.normal(size=5)
    eta = lambda t: np.polyval(pc, t)*(t-y0)**2       # smooth test direction (flatness is not needed for the identity)
    for x in (0.55, 0.83, 1.0):
        tau = tauH(H, d, x) if x < 1 else 0.05
        ym, yp = ends(H, x, tau)
        G = G_of(H, d, y0, eta)
        L = integ(H, x, tau, m-1, lambda y: H.pqX(y)[0]*H.pqX(y)[1]*G(y), n=60, breaks=(y0,))
        R = 0
        for sg, ye in ((1, yp), (-1, ym)):
            co = taylor_at(H, d, x, ye, y0, sg, tau)
            ka = kappa_from(co, rho)
            gl, gw = np.polynomial.legendre.leggauss(40); tt = y0+(ye-y0)*(gl+1)/2; gw = gw*(ye-y0)/2
            I = np.sum(gw*ka(ye-tt)*Iop(rho, eta, y0, tt))
            R += -sg*(co[0]*Iop(rho, eta, y0, ye)[0]+I)
        print(f" d={d} x={x:.2f} y_-={ym:.4f} y_+={yp:.4f}  left={L:+.12f} right={R:+.12f} diff={abs(L-R):.1e}")

print("(4.5) and Lemma 4.3 (x=1): k_+ - k_-, kappa_+ - kappa_-")
for d in (3, 5, 6, 7):
    m = (d-2)/2
    c = np.zeros(8); c[0] = 1; c[1:] = rng.normal(size=7)*0.02
    H = Profile(c)
    x = 0.7; tau = tauH(H, d, x); ym, yp = ends(H, x, tau)
    for sg, ye in ((1, yp), (-1, ym)):
        p, q, X = H.pqX(sg*ye); dN = -2*x*sg*ye*p*q+2*(1-x)*(tau-X)*q
        f = gamma(m)/(d-1)*abs(dN)**(m-1)*q/(ye*p**(d-3))
        print(f" d={d} sign {sg:+d}: k={kpm(H,d,x,ye,sg,tau)[0]:.13f} (4.5)={f:.13f}")
    a = taylor_at(H, d, 1.0, 1.0, 0.5, 1, 0.0); b = taylor_at(H, d, 1.0, 1.0, 0.5, -1, 0.0)
    w = np.linspace(0, 0.5, 6)
    ka, kb = kappa_from(a, m+1)(w), kappa_from(b, m+1)(w)
    print(f" d={d} x=1: k_+={a[0]:.12f} k_-={b[0]:.12f}; max|k_+(1,t)-k_-(1,t)|={np.max(np.abs(np.polyval(a[::-1],w)-np.polyval(b[::-1],w))):.1e} max|kappa_+-kappa_-|={np.max(np.abs(ka-kb)):.1e}  (size of kappa {np.max(np.abs(ka)):.2f})")

print("Lemma 6.1: T(z) and nu(z) to first order in eps (difference quotients with eps and -eps)")
def mean(al, z, m, n=60):
    th, w = roots_jacobi(n, m-1, m-1)
    return np.sum(w*al(z*th))/np.sum(w)
def Tnu(H, d, z):
    f = lambda x: ends(H, x, tauH(H, d, x))[0]-z
    x = brentq(f, max(0.13, (z-0.1)**2), min(0.9999999, (z+0.1)**2), xtol=1e-15)
    tau = tauH(H, d, x); ym, yp = ends(H, x, tau)
    return yp, kpm(H, d, x, z, -1, tau)[0]/kpm(H, d, x, yp, 1, tau)[0]
for d in (3, 4, 5, 6):
    m = (d-2)/2
    ac = np.zeros(10); ac[1::2] = rng.normal(size=5)*0.5
    alp = P.polyder(ac); alpp = P.polyder(alp)
    al = lambda y: P.polyval(y, alp)
    for z in (0.5, 0.8, 0.93):
        e = 2e-4
        def quo(e):
            c = e*ac.copy(); c[0] = 1; T1, n1 = Tnu(Profile(c), d, z)
            c = -e*ac.copy(); c[0] = 1; T2, n2 = Tnu(Profile(c), d, z)
            return np.array([(T1-T2)/(2*e), (n1-n2)/(2*e)])
        q = (4*quo(e)-quo(2*e))/3
        A = al(z)-mean(al, z, m)
        fT = -2*(1-z*z)*A; fn = -2*(1-z*z)*(m*P.polyval(z, alpp)+A/z)
        print(f" d={d} z={z:.2f}  T': {q[0]:+.8f} {fT:+.8f}   nu': {q[1]:+.8f} {fn:+.8f}")
