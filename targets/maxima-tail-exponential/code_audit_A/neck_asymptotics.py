"""Lemma 4.3 and Proposition 6.1 for X = 30 ... 10^6 (double precision, scaled formulas; evidence only).

J(z) = Psi/omega = int_0^inf exp(A(z,u)) du,  A = X^2 [theta((z-u)/X) - theta(z/X)]
     = 2 al u X (w-c) - al u^2 + nu X^2 log(1 + u/(X(1.3-w))),  w = z/X, c = 1+e0.
lambda = 1/J, log Psi = log omega + log J.  All large exponents are treated by logarithms.
"""
import numpy as np
al, nu, e0 = .95, .1, 1/5.7; c = 1 + e0
xg, wg = np.polynomial.legendre.leggauss(32)

def clog1p(z):
    z = np.asarray(z, complex)
    return np.where(np.abs(z) < 1e-3, z*(1 - z*(1/2 - z*(1/3 - z*(1/4 - z/5)))), np.log(1 + z))

class Start:
    def __init__(self, X):
        self.X = X
        # omega_0 from int omega = 1, t = x - X
        t = np.linspace(-12, 12, 48001); t = t[t < .299*X]
        self.w0 = 1/np.trapezoid(np.exp(self.lw(t).real), t)      # the part beyond 1.3X is < exp(-0.1 X^2)
    def lw(self, t):                                              # X^2 theta((X+t)/X)
        X = self.X; return -al*(t*t - 2*e0*X*t) + nu*X*X*clog1p(-t/(.3*X))
    def J(self, z):
        X = self.X; z = np.atleast_1d(z).astype(complex); w = z/X
        p = 2*al*X*(w - c) + nu*X/(1.3 - w)                       # = -l'(z)
        s = np.maximum(np.abs(p.real), 1.0); out = np.zeros_like(z)
        # integrate over u in [0, U], U such that the Gaussian factor is negligible
        pr = -p.real; U = np.where(pr > 0, np.minimum(45/np.maximum(pr, 1e-9), 7.0), 7.0 + np.abs(pr)/.95)
        N = 8
        for k in range(N):
            a, b = U*k/N, U*(k + 1)/N
            u = (a + b)[:, None]/2 + ((b - a)/2)[:, None]*xg[None]
            A = 2*al*u*X*(w - c)[:, None] - al*u*u + nu*X*X*clog1p(u/(X*(1.3 - w))[:, None])
            e = np.exp(A)*wg[None]*((b - a)/2)[:, None]
            out += e.sum(1)
        return out
    def lam(self, z): return 1/self.J(z)
    def lp(self, z):                                              # l'(z)
        X = self.X; w = np.asarray(z)/X; return -(2*al*X*(w - c) + nu*X/(1.3 - w))
    def logPsi(self, z):
        z = np.atleast_1d(z).astype(complex); return np.log(self.w0) + self.lw(z - self.X) + np.log(self.J(z))

def R_fun(X):
    from scipy.special import erfc
    j = np.arange(0, 60); kap = (1. + j)**-2
    tail = np.pi**2/6 - kap.sum()
    def R(z):                      # 1 (last step) + 1 (the N^-1 terms) + sum (1+j)^-2 Phi(j - z/X); derivative
        z = np.atleast_1d(z).astype(complex); a = j[None] - z[:, None]/X
        import scipy.special as sp
        Phi = .5*sp.erfc(-a/np.sqrt(2)); phi = np.exp(-a*a/2)/np.sqrt(2*np.pi)
        return 2 + tail + (kap*Phi).sum(1), -(kap*phi).sum(1)/X
    return R

if __name__ == '__main__':
    print("Lemma 4.3")
    for X in (30., 100., 1e3, 1e4, 1e5, 1e6):
        S = Start(X); t1 = np.sqrt(2*np.log(X)); t2 = t1 + 1
        x = np.concatenate([np.linspace(X/2, X - 5, 400), np.linspace(X - 5, X + t2, 800)])
        lam = S.lam(x).real; q = 2*x + lam
        y = 2/X; lz = S.lam(x + 1j*y); dl = lam*(S.lp(x) - lam)
        far = x >= X + t1 - 1
        print(f"X={X:.0e} w0={S.w0:.4f} Psi(X)={np.exp(S.logPsi(np.array([X])))[0].real:.3f} | lam/X<={lam.max()/X:.4f} decreasing={bool(np.all(np.diff(lam) < 1e-9*X))}"
              f" | (2x+lam)/X in [{q.min()/X:.4f},{q.max()/X:.4f}] | max lam e^(.95(x-X)^2), x>=X: {np.max((lam[x >= X]*np.exp(.95*(x[x >= X] - X)**2))):.3f}"
              f" | |lam(z)-lam(x)|/|y|<={np.max(np.abs(lz - lam))/y:.3f} | Im lam/(y lam') in [{np.min(lz.imag/(y*dl)):.4f},{np.max(lz.imag/(y*dl)):.4f}] | -lam'<={-dl.min():.3f}"
              f" | x>=X+t1-1: lam*X^1.5<={np.max(np.abs(lz[far]))*X**1.5:.3g}")
    print("Proposition 6.1 (M = C + P); values multiplied by X; rho/R = ratio of the parent's R at the junction to R_i")
    for X in (30., 100., 1e3, 1e4, 1e5, 1e6):
        S = Start(X); t1 = np.sqrt(2*np.log(X)); t2 = t1 + 1; dl = (X + t1)**2; R = R_fun(X)
        yp = lambda x: .1/X*(2 - x/X); ym = lambda x: -1.1/X*(1 + (X + t2 - x)/(10*X))
        def field(z, rho):
            Rz, Rp = R(z); Jz = S.J(z); b = 1/Jz + Rp/Rz; a = -2*z; lP = np.log(S.w0) + S.lw(z - X) + np.log(Jz)
            # log Delta = delta - z^2 - i pi/2 + log rho - log Psi - log R ; delta - x^2 written as (X+t1-x)(X+t1+x)
            xr, yr = z.real, z.imag
            ld = (X + t1 - xr)*(X + t1 + xr) + yr**2 - 2j*xr*yr - .5j*np.pi + np.log(rho) - lP - np.log(Rz)
            w = 1/(1 + np.exp(-np.clip(ld.real, -600, 600) - 1j*ld.imag))
            m = b + w*(a - b); return m.real, -2*yr - m.imag, ld
        x = np.concatenate([np.linspace(X/2, X - 2, 60), np.linspace(X - 2, X + t1 - 1, 60), np.linspace(X + t1 - 1, X + t2, 500), X + t1 + np.linspace(-20/X, 20/X, 400)])
        res = []
        for rho in (.8, 1.5, 4.):
            zu = x + 1j*yp(x); Ux, Uy, _ = field(zu, rho); up = -(Uy + .1/X**2*Ux)            # inward on the upper side
            zl = x + 1j*ym(x); Ux2, Uy2, _ = field(zl, rho); lo = Uy2 - .11/X**2*Ux2           # inward on the lower side
            g = np.linspace(0, 1, 41); gm = 1e9; mm = 1e9
            for s in g:
                z = x + 1j*(ym(x)*(1 - s) + yp(x)*s); a_, b_, ld = field(z, rho); gm = min(gm, np.hypot(a_, b_).min()); mm = min(mm, np.abs(1 + np.exp(-np.clip(np.abs(ld.real), 0, 600))*np.exp(1j*ld.imag*np.sign(ld.real))).min())
            res.append(f"rho={rho}: up {up.min()*X:.4f} low {lo.min()*X:.4f} |grad| {gm*X:.4f} |1+Delta|/max {mm:.3f}")
        print(f"X={X:.0e} " + ' | '.join(res), flush=True)
