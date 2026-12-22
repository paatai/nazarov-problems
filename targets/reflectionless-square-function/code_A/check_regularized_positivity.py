# Curated by Paata Ivanisvili
"""Numerical evidence for the lead of Section 10.5 (not a proof).  In R^3 the regularized form
J_eps(nu) = int R^s nu . R^{s'}_eps nu dnu,  K_{s'} replaced by x(|x|^2+eps^2)^{-(s'+1)/2}, s'=s+kappa,
is minimized (relative to (int nu)^3) over smooth nu>=0 on an n^3 grid (FFT with zero padding), starting from discs, wavy discs,
discs with varying density, random fields and crossing discs.  All values found are positive."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np, sys, time
from scipy import fft as sfft

class Form:
    def __init__(self, n, s, sp, eps, h=1.0):
        N = 2*n
        ax = np.fft.fftfreq(N, d=1.0/N)*h
        X, Y, Z = np.meshgrid(ax, ax, ax, indexing='ij')
        r2 = X**2+Y**2+Z**2
        with np.errstate(divide='ignore', invalid='ignore'):
            ks = np.where(r2 > 0, r2**(-(s+1)/2), 0.0)
        kp = (r2+eps**2)**(-(sp+1)/2)
        self.n, self.N = n, N
        self.Ks = [sfft.rfftn(ks*V, workers=1) for V in (X, Y, Z)]
        self.Kp = [sfft.rfftn(kp*V, workers=1) for V in (X, Y, Z)]
        self.h3 = h**3

    def conv(self, Ks, f):
        F = sfft.rfftn(f, s=(self.N,)*3, workers=1)
        n = self.n
        return [sfft.irfftn(F*K, s=(self.N,)*3, workers=1)[:n, :n, :n] for K in Ks]

    def J(self, nu, grad=True):
        R = self.conv(self.Ks, nu)
        G = self.conv(self.Kp, nu)
        RG = sum(a*b for a, b in zip(R, G))
        J = np.sum(nu*RG)*self.h3**3
        if not grad:
            return J, None
        g = RG.copy()
        for a, b, Ka, Kb in zip(R, G, self.Ks, self.Kp):
            g -= self.conv([Ka], nu*b)[0]
            g -= self.conv([Kb], nu*a)[0]
        return J, g*self.h3**2

def norm3(nu, form):
    return (np.sum(nu)*form.h3)**3

def descend(form, nu0, iters=200, sm=1.5):
    # parametrize nu = smoothing(p^2)
    n = form.n
    k = np.fft.fftfreq(n)*2*np.pi
    KX, KY, KZ = np.meshgrid(k, k, np.fft.rfftfreq(n)*2*np.pi, indexing='ij')
    S = np.exp(-0.5*sm**2*(KX**2+KY**2+KZ**2))
    smooth = lambda f: sfft.irfftn(sfft.rfftn(f, workers=1)*S, s=(n,)*3, workers=1)
    p = np.sqrt(np.maximum(nu0, 0))
    lr = 0.05
    def ev(p, grad=True):
        nu = np.maximum(smooth(p**2), 0)
        J, g = form.J(nu, grad)
        m = np.sum(nu)*form.h3
        f = J/m**3
        if not grad:
            return f, None, nu
        gf = g/m**3-3*J/m**4*form.h3
        return f, 2*p*smooth(gf), nu
    f, gp, nu = ev(p)
    f0 = f
    for it in range(iters):
        st = lr*gp/(np.linalg.norm(gp)+1e-300)*np.linalg.norm(p)
        p2 = np.abs(p-st)
        f2, gp2, nu2 = ev(p2)
        if f2 < f:
            p, f, gp, nu = p2, f2, gp2, nu2
            lr = min(lr*1.3, .5)
        else:
            lr *= .5
            if lr < 1e-6:
                break
    return f0, f, nu

if __name__ == "__main__":
    n = 32
    rng = np.random.default_rng(0)
    x = np.arange(n)-n/2+0.5
    X, Y, Z = np.meshgrid(x, x, x, indexing='ij')
    for s, kap in [(1.4, 1.5), (1.6, 1.7)]:
        sp = s+kap
        for eps in [2.0, 4.0, 8.0]:
            form = Form(n, s, sp, eps)
            starts = []
            plane = np.exp(-(Z/1.5)**2)*np.exp(-((X**2+Y**2)/(2*12.**2))**2)
            starts.append(("disc", plane))
            wav = np.exp(-((Z-2*np.sin(X/3))/1.5)**2)*np.exp(-((X**2+Y**2)/(2*12.**2))**2)
            starts.append(("wavy disc", wav))
            dens = plane*(1+0.9*np.sin(X/3)*np.cos(Y/4))
            starts.append(("disc, varying density", dens))
            rnd = np.abs(rng.normal(size=(n, n, n)))*np.exp(-(X**2+Y**2+Z**2)/(2*10.**2))
            starts.append(("random", rnd))
            tree = np.exp(-(Z/1.5)**2)*(np.exp(-((X-8)**2+Y**2)/30)+np.exp(-((X+8)**2+Y**2)/30))+np.exp(-(X/1.5)**2)*np.exp(-(Y**2+(Z-8)**2)/30)
            starts.append(("two discs + vertical disc", tree))
            for name, nu0 in starts:
                t0 = time.time()
                f0, f, nu = descend(form, nu0, iters=40)
                c = np.unravel_index(np.argmax(nu), nu.shape)
                print("s=%.1f kap=%.1f eps=%.0f %-26s start J/m^3=%.4g  after descent %.4g  (%.0fs)" % (s, kap, eps, name, f0, f, time.time()-t0), flush=True)
