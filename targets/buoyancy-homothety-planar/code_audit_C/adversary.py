"""Evidence only.  Adversarial test of Propositions I and II: minimize (relative gap)/(non-ellipticity)^2 over the
Fourier coefficients of h (orders 2 to 6), the origin and delta by the Nelder-Mead method from random starts.
A negative value would be a counterexample.  Usage: python3 adversary.py SEED NSTART"""
import sys
import numpy as np
from scipy.optimize import minimize, brentq

rng = np.random.default_rng(int(sys.argv[1])); NS = int(sys.argv[2])
N = 72; ph = 2*np.pi*np.arange(N)/N; j = np.arange(2, 7); M = 256; t = 2*np.pi*np.arange(M)/M


def poly(vals):
    c = np.fft.fft(vals)/len(vals); D = 16; p = 2*c[:D].copy(); p[0] = c[0].real; q = np.zeros(D, complex); q[1:] = p[1:]/(1j*np.arange(1, D)); return p, q


def val(p, u):
    z = np.exp(1j*u); v = 0
    for a in p[::-1]: v = v*z+a
    return v.real


def gaps(par):
    a, b = par[:5]/j**2, par[5:10]/j**2; C = np.cos(np.outer(j, t)); S = np.sin(np.outer(j, t))
    H = 1+a@C+b@S; R = 1+((1-j*j)*a)@C+((1-j*j)*b)@S; H1 = -(j*a)@S+(j*b)@C
    if R.min() < .02: return None
    X = H*np.cos(t)-H1*np.sin(t); Y = H*np.sin(t)+H1*np.cos(t); w = H*R*2*np.pi/M; ar = w.sum()/2
    rho = .95*np.tanh(np.hypot(par[10], par[11])); al = np.arctan2(par[11], par[10])
    cx, cy = (X*w).sum()/3/ar, (Y*w).sum()/3/ar; i = np.argmin(np.abs(np.angle(np.exp(1j*(t-al)))))
    zx, zy = cx+rho*(X[i]-cx), cy+rho*(Y[i]-cy); H = H-zx*np.cos(t)-zy*np.sin(t); X = X-zx; Y = Y-zy
    D = 1/(1+np.exp(-par[12])); fx, fy, fh, fR = (poly(v)[0] for v in (X, Y, H, R))
    fa, qa = poly(H*R); mx, qx = poly(X*H*R); my, qy = poly(Y*H*R)
    h, Rp = val(fh, ph), val(fR, ph); dv = h*Rp*2*np.pi/N; Pi = dv.sum(); wo = 2*np.pi/N/h**2; kap = wo.sum()/Pi; K = Pi/2; EA = np.pi/np.sqrt(kap); dl = D*K
    ny, nx = np.cos(ph)/h, -np.sin(ph)/h; lev = lambda u: val(fx, u)*ny-val(fy, u)*nx
    def cap(m):
        A, B, E, F = ph.copy(), ph+np.pi, ph-np.pi, ph.copy(); u = (A+B)/2; v = (E+F)/2
        for _ in range(15):
            f = lev(u)-m; A = np.where(f > 0, u, A); B = np.where(f > 0, B, u); s = u+f*h/(val(fR, u)*np.sin(u-ph)); u = np.where((s > A-1e-9) & (s < B+1e-9), s, (A+B)/2)
            f = lev(v)-m; F = np.where(f > 0, v, F); E = np.where(f > 0, E, v); s = v+f*h/(val(fR, v)*np.sin(v-ph)); v = np.where((s > E-1e-9) & (s < F+1e-9), s, (E+F)/2)
        xu, yu, xv, yv = val(fx, u), val(fy, u), val(fx, v), val(fy, v); tr = xu*yv-yu*xv; I = lambda p, q: val(q, u)-val(q, v)+p[0].real*(u-v)
        return .5*I(fa, qa)+.5*tr, (I(mx, qx)/3+tr*(xu+xv)/6)*ny-(I(my, qy)/3+tr*(yu+yv)/6)*nx, np.hypot(xu-xv, yu-yv)*h
    lo, hi = -val(fh, ph+np.pi)/h, np.ones(N); r = (lo+hi)/2
    for _ in range(14):
        S, Mo, W = cap(r); g = S > dl; lo = np.where(g, r, lo); hi = np.where(g, hi, r); s = r+(S-dl)/W; r = np.where((s > lo-1e-9) & (s < hi+1e-9), s, (lo+hi)/2)
    Mo = cap(r)[1]
    th = lambda q: np.pi/2 if q >= EA/2*(1-1e-13) else brentq(lambda z: z-np.sin(z)*np.cos(z)-q*np.sqrt(kap), 1e-12, np.pi/2+1e-12)
    Ms = lambda q: 2*np.sin(th(q))**3/(3*np.sqrt(kap))
    Q = np.c_[np.ones(M), np.cos(2*t), np.sin(2*t)]; ne = np.sqrt(np.mean((H*H-Q@np.linalg.lstsq(Q, H*H, rcond=None)[0])**2))/np.mean(H*H)
    return (Mo*dv).sum()/Pi/Ms(min(dl, K-dl, EA/2))-1, 1-(Mo*wo).sum()/wo.sum()/Ms(min(dl, EA/2)), ne, D, rho


best = [1e9, 1e9]
for n in range(NS):
    x0 = np.r_[rng.normal(size=10)*.25, rng.normal(size=2)*.5, rng.normal()*1.5]
    for which in (0, 1):
        def f(x):
            z = gaps(x)
            return 1e3 if z is None or z[2] < .02 or abs(x[12]) > 6 else z[which]/z[2]**2
        r = minimize(f, x0, method='Nelder-Mead', options=dict(maxfev=260, initial_simplex=np.vstack([x0]+[x0+.3*e for e in np.eye(13)])))
        z = gaps(r.x) if r.fun < 1e3 else None
        if z: best[which] = min(best[which], r.fun); print("start %d Prop %s: min gap/ne^2 = %.4f  (gap %.2e, non-ellipticity %.3f, delta/|K| %.4f, origin %.2f)" % (n, ('I', 'II')[which], r.fun, z[which], z[2], z[3], z[4]), flush=True)
print("BEST", best)
