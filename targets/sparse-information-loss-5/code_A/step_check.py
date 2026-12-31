# Curated by Paata Ivanisvili
# One "step" of the density in dimension n, periodic perturbation (used only as a numerical experiment).
# State (P,V) = (1,Y0), Y0 in R^n.  Density f = 1+b on the torus, mean(b)=0.
# U = pi^{-1/2} int_0^infty (u(x,s)^m-1) s^{-1/2} ds, u = heat extension of f, v = -grad U.
# New state F(x) = (f(x)^m, Y0+v(x)).  Functional: mean Phi(F) - Phi(1,Y0), Phi = Re(P+i|V|)^{1/m} (or log|F| for m=infinity).
# The program looks for the smallest value of (mean Phi(F)-Phi(F0))/size, size = entropy of f (or mean a^2/2 for m=inf).
import numpy as np, sys
from scipy.optimize import minimize
A0 = 2.5   # soft bound for |log density| (times m if m=inf)

def setup(n, G, kmax):
    k1 = np.fft.fftfreq(G, 1.0/G)
    K = np.meshgrid(*([k1]*n), indexing='ij')
    k2 = sum(k*k for k in K)
    mask = (k2 <= kmax*kmax) & (k2 > 0)
    # quadrature in tau = log s
    x, w = np.polynomial.legendre.leggauss(44)
    lo, hi = np.log(1e-4), np.log(14.0)
    tau = 0.5*(hi-lo)*x+0.5*(hi+lo); wt = 0.5*(hi-lo)*w
    s = np.exp(tau); om = wt*np.sqrt(s)/np.sqrt(np.pi)
    s0 = np.exp(lo)
    return dict(n=n, G=G, K=K, k2=k2, mask=mask, s=s, om=om, om0=2*np.sqrt(s0)/np.sqrt(np.pi), kmax=kmax)

def F_(x, n): return np.fft.fftn(x, axes=tuple(range(-n, 0)))
def I_(x, n): return np.real(np.fft.ifftn(x, axes=tuple(range(-n, 0))))

def evaluate(par, S, m, lam_mode, Y0fixed=None):
    """par = free coefficients c (real array on the grid, band-limited by mask) and Y0. returns value, gradient"""
    n, G = S['n'], S['G']; N = G**n
    c = par[:N].reshape((G,)*n); Y0 = par[N:N+n]
    ch = F_(c, n)*S['mask']; al = I_(ch, n)
    heat = np.exp(-S['k2'][None]*S['s'].reshape((-1,)+(1,)*n))
    if m == np.inf:
        a = al                      # mean zero
        A = I_(F_(a, n)[None]*heat, n)
        E = np.exp(A); W = E        # derivative of e^A is e^A
        ea = np.exp(a)
        U = np.tensordot(S['om'], E-1, axes=(0, 0))+S['om0']*(ea-1)
        P = ea; size = 0.5*np.mean(a*a)
    else:
        z = np.exp(al); mz = z.mean(); f = z/mz
        A = I_(F_(f, n)[None]*heat, n); A = np.maximum(A, 1e-12)
        E = A**m; W = m*A**(m-1)
        U = np.tensordot(S['om'], E-1, axes=(0, 0))+S['om0']*(f**m-1)
        P = f**m; size = np.mean(f*np.log(f))
    Uh = F_(U, n)
    v = np.array([-I_(1j*k*Uh, n) for k in S['K']])
    V = Y0.reshape((n,)+(1,)*n)+v
    if S.get('dir'): V[1:] = 0.0      # directional version: only V.e_1
    R2 = np.sum(V*V, axis=0)+1e-14; R = np.sqrt(R2)
    if S.get('dir'): Y0 = Y0*np.eye(n)[0]
    y0 = np.sqrt(np.sum(Y0*Y0)+1e-14)
    if m == np.inf:
        D = P*P+R2
        val = 0.5*np.mean(np.log(D)); val0 = 0.5*np.log(1+y0*y0)
        lP = P/D; lR = R/D; dy0 = y0/(1+y0*y0)
    else:
        q = 1.0/m
        Z = (P+1j*R)**q; dZ = q*(P+1j*R)**(q-1)
        val = np.mean(Z.real); lP = dZ.real; lR = -dZ.imag
        Z0 = (1+1j*y0)**q; val0 = Z0.real; dy0 = -(q*(1+1j*y0)**(q-1)).imag
    lV = lR*V/R
    divl = sum(I_(1j*k*F_(lV[i], n), n) for i, k in enumerate(S['K']))
    # gradient with respect to the density variable
    back = I_(np.sum(S['om'].reshape((-1,)+(1,)*n)*F_(W*divl[None], n)*heat, axis=0), n)
    if m == np.inf:
        g = lP*P+back+S['om0']*ea*divl
        gs = al.copy()
        toc = lambda G_: I_(F_(G_, n)*S['mask'], n)
        dval = toc(g)/N; dsize = toc(gs)/N
    else:
        gf = lP*m*f**(m-1)+back+S['om0']*m*f**(m-1)*divl
        gsf = np.log(f)+1
        conv = lambda gg: f*gg-f*np.mean(gg*f)
        toc = lambda G_: I_(F_(G_, n)*S['mask'], n)
        dval = toc(conv(gf))/N; dsize = toc(conv(gsf))/N
    dY = np.array([np.mean(lV[i]) for i in range(n)])-dy0*Y0/y0
    diff = val-val0
    if lam_mode == 'ratio':
        # normalisation: the gain is of order |Y0|^{q-1} (finite m), |Y0|^{-2} (m=inf) for large |Y0|
        ex = 1.0 if m == np.inf else 0.5*(1-1.0/m)
        nf = (1+y0*y0)**ex; r0 = diff/size; r = r0*nf
        gr = np.concatenate([(nf*(dval-r0*dsize)/size).ravel(), nf*dY/size+r0*ex*(1+y0*y0)**(ex-1)*2*Y0])
        ex_ = np.maximum(np.abs(al)-A0, 0.0); r += 5*np.mean(ex_**2)
        gr[:N] += (I_(F_(10*ex_*np.sign(al), n)*S['mask'], n)/N).ravel()
        return r, gr
    return diff, size, V, P

def run(n, G, kmax, m, seeds, amp, maxit=400):
    S = setup(n, G, kmax); N = G**n; best = None
    for sd in range(seeds):
        rng = np.random.default_rng(sd)
        c0 = rng.normal(size=N); al = I_(F_(c0.reshape((G,)*n), n)*S['mask']/(1+S['k2'])**0.5, n); al *= amp*(0.3+rng.random())/al.std()
        Y0 = rng.normal(size=n)*(0.3+1.5*rng.random())
        x0 = np.concatenate([al.ravel(), Y0])
        r = minimize(evaluate, x0, args=(S, m, 'ratio'), jac=True, method='L-BFGS-B', options=dict(maxiter=maxit, maxcor=20))
        d, size, V, P = evaluate(r.x, S, m, 'raw')
        Y = r.x[N:]
        print('n=%d m=%s seed %d: ratio %.5f  size %.4g  |Y0|=%.3f  P range %.3g..%.3g it %d' % (n, m, sd, r.fun, size, np.linalg.norm(Y), P.min(), P.max(), r.nit), flush=True)
        if best is None or r.fun < best[0]: best = (r.fun, r.x)
    return best, S

if __name__ == '__main__':
    n, G, kmax = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    m = np.inf if sys.argv[4] == 'inf' else int(sys.argv[4])
    seeds, amp = int(sys.argv[5]), float(sys.argv[6])
    if len(sys.argv) > 8: A0 = float(sys.argv[8])
    if len(sys.argv) > 7 and sys.argv[7] == 'test':   # gradient test
        S = setup(n, G, kmax); N = G**n; rng = np.random.default_rng(1)
        x = np.concatenate([0.7*rng.normal(size=N), rng.normal(size=n)]); d = rng.normal(size=N+n)
        f0, g0 = evaluate(x, S, m, 'ratio'); h = 1e-5
        print('grad test', (evaluate(x+h*d, S, m, 'ratio')[0]-evaluate(x-h*d, S, m, 'ratio')[0])/(2*h), g0 @ d)
    run(n, G, kmax, m, seeds, amp)
