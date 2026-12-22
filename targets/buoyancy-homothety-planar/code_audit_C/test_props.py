"""Evidence only.  Independent test of Lemmas 1-3, (5), (6), Propositions I and II for random smooth
non-symmetric bodies with random origins.  The body is given by a trigonometric polynomial h; all cap
areas and first moments are exact (Green's formula, antiderivatives of trigonometric polynomials);
the chord ends are found by safeguarded Newton steps.  Usage: python3 test_props.py SEED NBODIES [NPOINTS] [list of bodies]"""
import sys
import numpy as np
from scipy.optimize import brentq

SEED = int(sys.argv[1]); NB = int(sys.argv[2]); rng = None
N = int(sys.argv[3]) if len(sys.argv) > 3 else 180; ph = 2*np.pi*np.arange(N)/N; dp = 2*np.pi/N
J = 9


class Trig:
    """real trigonometric polynomial given by complex coefficients c[k], k = -D..D, and its antiderivative"""
    def __init__(s, vals):
        n = len(vals); c = np.fft.fft(vals)/n; k = np.fft.fftfreq(n, 1/n).round().astype(int)
        keep = np.abs(c) > 1e-15; s.c = c[keep]; s.k = k[keep]
        p = np.zeros(max(s.k.max(), 1)+1, complex); q = p.copy()
        for kk, cc in zip(s.k, s.c):
            if kk == 0: p[0] = cc.real
            if kk > 0: p[kk] = 2*cc; q[kk] = 2*cc/(1j*kk)
        s.p = p; s.q = q
    def __call__(s, t):
        z = np.exp(1j*t); v = 0
        for a in s.p[::-1]: v = v*z+a
        return np.real(v)
    def prim(s, t):
        z = np.exp(1j*t); v = 0
        for a in s.q[::-1]: v = v*z+a
        return np.real(v)+s.p[0].real*t


def body():
    """random h with R = h + h'' > 0; decay and size random, so that R can be close to 0"""
    j = np.arange(2, J); p = rng.uniform(1.5, 3.5)
    a = rng.normal(size=len(j))/j**p; b = rng.normal(size=len(j))/j**p
    M = 128; t = 2*np.pi*np.arange(M)/M
    H = (a[:, None]*np.cos(j[:, None]*t)+b[:, None]*np.sin(j[:, None]*t)).sum(0)
    Rr = ((1-j**2)[:, None]*(a[:, None]*np.cos(j[:, None]*t)+b[:, None]*np.sin(j[:, None]*t))).sum(0)
    s = rng.uniform(.3, .97)/(-Rr.min())
    return 1+s*H, 1+s*Rr, t


def run():
    H, Rr, t = body(); M = len(t)
    # centroid and a random interior origin
    k = np.fft.fftfreq(M, 1/M)
    H1 = np.real(np.fft.ifft(1j*k*np.fft.fft(H)))
    X = H*np.cos(t)-H1*np.sin(t); Y = H*np.sin(t)+H1*np.cos(t)
    ar = .5*np.sum(H*Rr)*2*np.pi/M
    cx = np.sum(X*H*Rr)*2*np.pi/M/3/ar; cy = np.sum(Y*H*Rr)*2*np.pi/M/3/ar
    i = rng.integers(M); la = rng.choice([0, rng.uniform(0, .97)])
    zx = cx+la*(X[i]-cx); zy = cy+la*(Y[i]-cy)
    H = H-zx*np.cos(t)-zy*np.sin(t); X = X-zx; Y = Y-zy
    fx, fy, fh, fR = Trig(X), Trig(Y), Trig(H), Trig(Rr)
    fa, fmx, fmy = Trig(H*Rr), Trig(X*H*Rr), Trig(Y*H*Rr)
    h, R = fh(ph), fR(ph); dv = h*R*dp; Pi = dv.sum(); k0 = 1/(h**3*R); Pio = (dp/h**2).sum(); kap = Pio/Pi
    A = lambda f: (f*dv).sum()/Pi
    Ao = lambda f: (f*dp/h**2).sum()/Pio
    x0, y0 = fx(ph), fy(ph); nx, ny = -np.sin(ph)/h, np.cos(ph)/h; K = Pi/2; EA = np.pi/np.sqrt(kap)
    lev = lambda u: fx(u)*ny-fy(u)*nx           # m-coordinate
    sco = lambda u: x0*fy(u)-y0*fx(u)           # s-coordinate

    def ends(m):
        a, b = ph.copy(), ph+np.pi; c, d = ph-np.pi, ph.copy()
        u = (a+b)/2; w = (c+d)/2
        for _ in range(24):
            f = lev(u)-m; a = np.where(f > 0, u, a); b = np.where(f > 0, b, u); v = u+f*h/(fR(u)*np.sin(u-ph)); u = np.where((v > a-1e-9) & (v < b+1e-9), v, (a+b)/2)
            f = lev(w)-m; d = np.where(f > 0, w, d); c = np.where(f > 0, c, w); v = w+f*h/(fR(w)*np.sin(w-ph)); w = np.where((v > c-1e-9) & (v < d+1e-9), v, (c+d)/2)
        return u, w

    def cap(m):
        u, w = ends(m); xu, yu, xw, yw = fx(u), fy(u), fx(w), fy(w); tr = xu*yw-yu*xw
        S = .5*(fa.prim(u)-fa.prim(w))+.5*tr
        gx = (fmx.prim(u)-fmx.prim(w))/3+tr*(xu+xw)/6; gy = (fmy.prim(u)-fmy.prim(w))/3+tr*(yu+yw)/6
        return u, w, S, gx*ny-gy*nx
    lo0 = -fh(ph+np.pi)/h
    th = lambda q: brentq(lambda z: z-np.sin(z)*np.cos(z)-q*np.sqrt(kap), 1e-12, np.pi/2+1e-12) if q < EA/2*(1-1e-13) else np.pi/2
    Ms = lambda q: 2*np.sin(th(q))**3/(3*np.sqrt(kap))
    out = []
    for m in (0., rng.uniform(0, 1)):
        u, w = ends(np.full(N, m)); e1 = abs(Ao(sco(u)**2)*kap/(1-m*m)-1)+abs(Ao(sco(w)**2)*kap/(1-m*m)-1); out.append(e1)
    L1 = max(out); res = []
    for D in np.r_[rng.uniform(0, 1, 4), 10**rng.uniform(-4, -1), 1-10**rng.uniform(-4, -1), .5]:
        dl = D*K; lo, hi = lo0.copy(), np.ones(N)
        r = (lo+hi)/2
        for _ in range(22):
            u, w, S, Mom = cap(r); g = S > dl; lo = np.where(g, r, lo); hi = np.where(g, hi, r)
            v = r+(S-dl)/(sco(u)-sco(w)); r = np.where((v > lo-1e-9) & (v < hi+1e-9), v, (lo+hi)/2)
        u, w, S, Mom = cap(r); eS = abs(S/dl-1).max(); sq, sp = sco(u), sco(w); W = sq-sp; rp = k0*(sq+sp)/2
        Mb = A(Mom); cc = .25*12**(2/3)*kap**(1/3)
        l2 = A(r*r)+A(k0*W*W)/4-A(rp**2/k0)-1
        f5 = A(k0*W**3)/12/Mb-1
        l3 = A(rp**2/k0)-(A(r*r)-A(r)**2)
        s6 = A(r)**2-1+cc*max(Mb, 0)**(2/3)
        I = Mb/Ms(min(dl, K-dl, EA/2))-1; II = 1-Ao(Mom)/Ms(min(dl, EA/2))
        res.append((D, l2, f5, l3, s6, I, II, eS))
    return la, K/EA, R.min()/R.max(), h.min()/h.max(), L1, np.array(res)


wI = wII = w3 = w6 = 1e9; e1 = e2 = e5 = 0; bad = 0
for b in (range(NB) if len(sys.argv) < 5 else map(int, sys.argv[4].split(','))):
    rng = np.random.default_rng([SEED, b]); la, q, rr, hh, L1, z = run()
    e1 = max(e1, L1); e2 = max(e2, abs(z[:, 1]).max()); e5 = max(e5, abs(z[:, 2]).max())
    w3 = min(w3, z[:, 3].min()); w6 = min(w6, z[:, 4].min()); wI = min(wI, z[:, 5].min()); wII = min(wII, z[:, 6].min())
    if min(z[:, 5].min(), z[:, 6].min()) < -1e-6:
        bad += 1; print("CHECK", b, la, q, rr, hh, z)
    if b < 4 or b % 25 == 0 or max(L1, abs(z[:, 1:3]).max()) > 1e-5:
        print("body %d shift %.2f |K|/|E| %.3f minR/maxR %.1e minh/maxh %.2f errL1 %.1e errL2 %.1e err5 %.1e  min(L3 gap) %.1e min(6 gap) %.1e min I gap %.2e min II gap %.2e" %
              (b, la, q, rr, hh, L1, abs(z[:, 1]).max(), abs(z[:, 2]).max(), z[:, 3].min(), z[:, 4].min(), z[:, 5].min(), z[:, 6].min()), flush=True)
print("TOTAL bodies %d: max err L1 %.1e, L2 %.1e, (5) %.1e; min gaps L3 %.1e, (6) %.1e, I (rel) %.2e, II (rel) %.2e; violations %d" % (NB, e1, e2, e5, w3, w6, wI, wII, bad))
