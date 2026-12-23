# Curated by Paata Ivanisvili
# Independent check of Lemma 1 (evidence only).  rho = sum of C^2 bumps m_j (4/(pi r^2)) (1-|z-p|^2/r^2)^3_+ .
#   (I)   int log|C nu| dnu = sum_saddles U - sum_extrema U + m log m - m        (identity, Claim A)
#   (II)  #minima - #saddles = 1, n_M(t) - n_S(t) >= 1 for min U < t             (Claims B, C)
#   (III) int log|C nu| dnu >= m log m - m - min U                              (Lemma 1)
# Critical points: sign-change search on a grid + Newton.  Quadrature: quadtree refined at the critical points.
import numpy as np
K = 4                                   # rho ~ (1-y)^(K-1), y=|z-p|^2/r^2 ; mass fraction 1-(1-y)^K

def q(y):   return 4-6*y+4*y**2-y**3            # (1-(1-y)^4)/y
def dq(y):  return -6+8*y-3*y**2
def Q(y):   return 4*y-3*y**2+4*y**3/3-y**4/4   # primitive of q

class Conf:
    def __init__(s, p, r, m):
        s.p, s.r, s.m = np.array(p, complex), np.array(r, float), np.array(m, float)
        s.M = s.m.sum()
    def f(s, z):
        d = np.asarray(z)[..., None]-s.p; y = np.abs(d)**2/s.r**2; ins = y < 1
        with np.errstate(divide='ignore', invalid='ignore'):
            v = np.where(ins, np.conj(d)/s.r**2*q(y), 1/d)
        return (v*s.m).sum(-1)
    def rho(s, z):
        d = np.asarray(z)[..., None]-s.p; y = np.abs(d)**2/s.r**2
        return (np.where(y < 1, s.m*K/(np.pi*s.r**2)*np.maximum(1-y, 0)**(K-1), 0)).sum(-1)
    def U(s, z):
        d = np.asarray(z)[..., None]-s.p; y = np.abs(d)**2/s.r**2
        with np.errstate(divide='ignore'):
            v = np.where(y < 1, np.log(s.r)-0.5*(Q(1.0)-Q(np.minimum(y, 1))), 0.5*np.log(np.maximum(y, 1e-300))+np.log(s.r))
        return (v*s.m).sum(-1)
    def ab(s, z):
        d = z-s.p; y = np.abs(d)**2/s.r**2; ins = y < 1
        a = (s.m[ins]*(np.conj(d[ins])/s.r[ins]**2)**2*dq(y[ins])).sum()-(s.m[~ins]/d[~ins]**2).sum()
        return a, np.pi*float(s.rho(z))
    def crit(s, N=700, extra=()):
        L0 = (np.abs(s.p)+s.r).max()*1.02+0.05          # rho >= 0: all critical points lie in the convex hull of the support
        if s.m.min() < 0: L0, N = 8*L0, 3000            # signed rho: saddles may lie outside
        g = np.linspace(-L0, L0, N)
        X, Y = np.meshgrid(g, g); Z = X+1j*Y; F = s.f(Z)
        def ch(A):
            mn = np.minimum(np.minimum(A[:-1, :-1], A[1:, :-1]), np.minimum(A[:-1, 1:], A[1:, 1:]))
            mx = np.maximum(np.maximum(A[:-1, :-1], A[1:, :-1]), np.maximum(A[:-1, 1:], A[1:, 1:]))
            return (mn <= 0) & (mx >= 0)
        I = np.argwhere(ch(F.real) & ch(F.imag))
        out = []
        for z in [Z[i, j]+(g[1]-g[0])*(0.5+0.5j) for i, j in I]+list(extra):
            ok = False
            for _ in range(600):
                w = s.f(z); a, b = s.ab(z); D = abs(a)**2-b**2
                if abs(D) < 1e-22: break
                h = (-w*np.conj(a)+b*np.conj(w))/D
                if abs(h) > 0.05: h *= 0.05/abs(h)
                z = z+h
                if abs(h) < 1e-11: ok = True; break
            if ok and abs(s.f(z)) < 1e-10 and all(abs(z-w) > 1e-7 for w in out): out.append(z)
        return out

GX, GW = np.polynomial.legendre.leggauss(8)
def integral(c, zs, nb=160, tiny=2e-6):
    lo = (c.p.real-c.r).min(); hi = (c.p.real+c.r).max(); bo = (c.p.imag-c.r).min(); to = (c.p.imag+c.r).max()
    h = max(hi-lo, to-bo)/nb
    cells = [(lo+(i+.5)*h, bo+(j+.5)*h) for i in range(int(np.ceil((hi-lo)/h))) for j in range(int(np.ceil((to-bo)/h)))]
    cells = np.array(cells); tot = 0.0; zz = np.array(zs)
    ox, oy = np.meshgrid(GX/2, GX/2); W = np.outer(GW, GW)/4
    while len(cells):
        cz = cells[:, 0]+1j*cells[:, 1]
        near = (np.abs(cz[:, None]-zz[None, :]).min(1) < 2.0*h) & (h > tiny)
        good = cz[~near]
        for k in range(0, len(good), 2000):
            z = good[k:k+2000][:, None, None]+h*(ox+1j*oy)
            r = c.rho(z); val = np.where(r != 0, r*np.log(np.maximum(np.abs(c.f(z)), 1e-300)), 0)
            tot += (val*W).sum()*h*h
        b = cells[near]; h /= 2
        cells = np.concatenate([b+np.array([sx, sy])*h/2 for sx in (-1, 1) for sy in (-1, 1)]) if len(b) else b
    return tot

def report(name, c):
    zs = c.crit(); ab = [c.ab(z) for z in zs]
    M = [z for z, (a, b) in zip(zs, ab) if abs(b) > abs(a)]; S = [z for z, (a, b) in zip(zs, ab) if abs(b) < abs(a)]
    inS = sum(1 for z in S if c.rho(z) > 0)
    UM = np.sort([float(c.U(z)) for z in M]); US = np.sort([float(c.U(z)) for z in S])
    lv = np.sort(np.concatenate([UM, US])); mid = np.append((lv[:-1]+lv[1:])/2, lv[-1]+1); mid = mid[mid > UM.min()+1e-9]
    cnt = [int((UM < t).sum()-(US < t).sum()) for t in mid]
    lhs = integral(c, zs); rhs = US.sum()-UM.sum()+c.M*np.log(c.M)-c.M; low = c.M*np.log(c.M)-c.M-UM.min()
    print('%-22s min %2d sad %2d (in supp %d) index %2d  LHS %+.6f RHS %+.6f diff %+.1e  low.bd %+.5f slack %+.4f  min N(t) %d' %
          (name, len(M), len(S), inS, len(M)-len(S), lhs, rhs, lhs-rhs, low, lhs-low, min(cnt)))
    return lhs-rhs

if __name__ == '__main__':
    rng = np.random.default_rng(54)
    report('one bump', Conf([0.2], [0.7], [1.3]))
    report('two far', Conf([-1, 1], [.3, .4], [1, .6]))
    report('two overlapping', Conf([-.5, .5], [.8, .8], [1, 1]))
    n = 6; report('hexagon ring', Conf(np.exp(2j*np.pi*(np.arange(n)+.13)/n)*(1+0.05*rng.random(n)), [.35]*n, 1+0.2*rng.random(n)))
    n = 5; report('ring+heavy centre', Conf(np.append(np.exp(2j*np.pi*np.arange(n)/n)*(1+0.1*rng.random(n)), 0.05), [.3]*n+[.25], [0.5]*n+[3.]))
    report('thin tall + wide', Conf([0, .3+.1j, -.5j], [1.5, .05, .08], [2, .2, .3]))
    for k in range(8):
        n = int(rng.integers(3, 13)); sp = rng.uniform(.5, 1.6)
        report('random n=%d' % n, Conf(sp*(rng.standard_normal(n)+1j*rng.standard_normal(n)), rng.uniform(.08, .8, n), rng.uniform(.05, 2, n)))
    for n in (25, 40):
        report('random n=%d' % n, Conf(1.8*(rng.standard_normal(n)+1j*rng.standard_normal(n)), rng.uniform(.1, .5, n), rng.uniform(.05, 1, n)))
    # signed densities: (I) persists with "minima" replaced by all local extrema; (III) is false in general (positivity is needed there)
    print('signed densities (min = all extrema):')
    report('signed n=2', Conf([-1, 1], [.5, .4], [2, -.7]))
    for k in range(3):
        n = 7; m = rng.uniform(.2, 1.5, n); m[:3] *= -1; m[3:] *= (abs(m[:3].sum())+1.2)/m[3:].sum()
        report('signed n=7', Conf(rng.standard_normal(n)+1j*rng.standard_normal(n), rng.uniform(.2, .6, n), m))
