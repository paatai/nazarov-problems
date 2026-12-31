# Curated by Paata Ivanisvili
"""Tests (not proofs) of the dual estimate: the identity
u_K(zeta) - 2 Im(zeta z) = Re(R cos(b-b_0)) and the maximum of the exponent on the path."""
import numpy as np, math, cmath
from martin import Martin
rng = np.random.default_rng(11)

err = 0
for tr in range(2000):
    z = complex(rng.uniform(-30, 30), -rng.uniform(.01, 30)); b = complex(rng.uniform(.01, 3.1), rng.uniform(-2, 2))
    R = cmath.sqrt(.25-z*z); R = R if R.real > 0 else -R
    b0 = -1j*cmath.log(1j*z/R+1j*.5/R)
    ze = cmath.cos(b)/2; lhs = cmath.sin(b).real/2-2*(ze*z).imag; rhs = (R*cmath.cos(b-b0)).real
    err = max(err, abs(lhs-rhs)/(1+abs(lhs)))
print('identity: largest relative error', err)

def path_max(M, N, r, La, al):
    """max over the path of (u_T(zeta) - 2 Im(zeta z) - u_K(z)) / (2 e_+ y), and the same without the part |s| <= eps/4"""
    rho = 1/(4*La*math.sqrt(r)); iz = rho*cmath.exp(-1j*al); z = iz/1j; y = iz.real; eps = math.cos(al)
    R = cmath.sqrt(.25-z*z); R = R if R.real > 0 else -R; b0 = -1j*cmath.log(1j*z/R+1j*.5/R)
    prof = []; ep = 0
    for i in range(1, len(N)+1):
        xx, u = M.on_comp(i); w = np.empty_like(xx); w[1:-1] = .5*(xx[2:]-xx[:-2]); w[0] = .5*(xx[1]-xx[0]); w[-1] = .5*(xx[-1]-xx[-2])
        prof.append((np.arccosh(2*np.abs(xx)), u*w/np.sqrt(xx*xx-.25), xx.mean() > 0))
        if xx.mean() > 0: ep += 2/np.pi*prof[-1][1].sum()
    def v(b):
        s = 0
        for bb, W, right in prof:
            for sg in (1, -1):
                q = b-1j*sg*bb
                s += np.sum(W*((1/np.tan(q/2)).real if right else np.sin(b.real)/(np.cosh(q.imag)+np.cos(b.real))))/(2*np.pi)
        return s
    def Th(b): return cmath.sin(b).real/2+v(b)-2*(cmath.cos(b)/2*z).imag-(R.real)
    A = 16/eps; f = lambda s: b0+s/(2*rho)*cmath.exp(1j*al/2)
    sl = 2*rho*b0.real/math.cos(al/2)
    S = np.concatenate([np.linspace(-sl*.9999, A, 1500), np.linspace(-eps/4, eps/4, 400)])
    val = np.array([Th(f(s)) for s in S]); inner = np.abs(S) <= eps/4
    be = f(A); vert = max(Th(complex(be.real, t)) for t in np.linspace(be.imag, 0, 200))
    real = max(Th(complex(t, 0)) for t in np.linspace(be.real, math.pi-1e-6, 400))
    return val[inner].max()/(2*ep*y), max(val[~inner].max(), vert, real)

for La in (5, 20, 80):
    hi = 0; oth = -9e9
    for tr in range(12):
        r = 1e-8; k = rng.integers(1, 5); c = np.sort(rng.uniform(.05, 1, 2*k))*r
        N = [(.5+c[2*i], .5+c[2*i+1]) for i in range(k)]
        if min(np.diff(c)) < 1e-3*r: continue
        N += [(-.5-.6*r, -.5-.3*r)]
        M = Martin([(-.5, .5)]+N, 1e-13)
        # on_comp indices: components are sorted; reorder
        cc = M.c; NN = [i for i in range(len(cc)) if cc[i][1]-cc[i][0] < .5]
        class W: pass
        w = W(); w.on_comp = lambda i, M=M, NN=NN: M.on_comp(NN[i-1])
        for al in (0, .6, -.9, 1.2):
            a, b = path_max(w, NN, r, La, al); hi = max(hi, a); oth = max(oth, b)
    print('Lambda = %g: max of (exponent - u_K(z))/(2 e_+ y) on |s| <= eps/4: %.5f; exponent - u_K(z) on the other parts <= %.3g' % (La, hi, oth))
