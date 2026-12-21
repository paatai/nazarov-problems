# Curated by Paata Ivanisvili
# Numerical sanity check (evidence only) of the identity of Lemma 1:
#   int log|C nu| d nu = sum_{saddles} U - sum_{minima} U + m log m - m ,   #minima - #saddles = 1,
# for nu = sum of uniform discs (possibly overlapping), U = log potential, C nu = 2 dU/dz.
import numpy as np
rng = np.random.default_rng(1)

def make(n, spread, rmin, rmax):
    p = spread*(rng.standard_normal(n)+1j*rng.standard_normal(n))
    r = rng.uniform(rmin, rmax, n)
    m = rng.uniform(0.3, 1.5, n)
    return p, r, m

def field(z, p, r, m):
    z = np.asarray(z)[..., None]
    d = z-p
    ins = np.abs(d) < r
    with np.errstate(divide='ignore', invalid='ignore'):
        f = np.where(ins, np.conj(d)/r**2, 1/d)
    return (f*m).sum(-1)

def jac(z, p, r, m):
    d = z-p
    ins = np.abs(d) < r
    beta = (m[ins]/r[ins]**2).sum()
    alpha = (-m[~ins]/d[~ins]**2).sum()
    return alpha, beta

def pot(z, p, r, m):
    d = np.abs(z-p)
    return np.where(d < r, 0.5*(d**2/r**2-1)+np.log(r), np.log(np.maximum(d, 1e-300)))@m

def zeros(p, r, m):
    L = np.abs(p).max()+r.max()+1
    g = np.linspace(-L, L, 161)
    found = []
    for x in g:
        for y in g:
            z = x+1j*y
            ok = False
            for _ in range(60):
                f = field(z, p, r, m)
                a, b = jac(z, p, r, m)
                det = abs(a)**2-b**2
                if abs(det) < 1e-14: break
                # solve a*h + b*conj(h) = -f
                h = (-f*np.conj(a)+b*np.conj(f))/det
                if abs(h) > 0.5: h *= 0.5/abs(h)
                z = z+h
                if abs(h) < 1e-13: ok = True; break
            if ok and abs(field(z, p, r, m)) < 1e-9 and all(abs(z-w) > 1e-7 for w in found):
                found.append(z)
    return found

def integral(p, r, m, nr=700, nt=1400):
    x, w = np.polynomial.legendre.leggauss(nr)
    s = 0.5*(x+1); ws = 0.5*w
    t = 2*np.pi*(np.arange(nt)+0.5)/nt
    tot = 0.0
    for i in range(len(p)):
        for sk, wk in zip(s, ws):
            z = p[i]+r[i]*sk*np.exp(1j*t)
            tot += m[i]*wk*2*sk*np.log(np.abs(field(z, p, r, m))).mean()
    return tot

for (n, spread, rmin, rmax) in [(1,1,.5,.9),(2,1,.2,.5),(3,1,.2,.6),(4,1.2,.2,.7),(5,1.0,.3,.9),(6,1.5,.1,.5),(7,1.0,.2,.8)]:
    p, r, m = make(n, spread, rmin, rmax)
    M = m.sum()
    zs = zeros(p, r, m)
    mins = [z for z in zs if jac(z, p, r, m)[1] > abs(jac(z, p, r, m)[0])]
    sads = [z for z in zs if jac(z, p, r, m)[1] < abs(jac(z, p, r, m)[0])]
    lhs = integral(p, r, m)
    rhs = sum(pot(z, p, r, m) for z in sads)-sum(pot(z, p, r, m) for z in mins)+M*np.log(M)-M
    low = M*np.log(M)-M-min(pot(z, p, r, m) for z in mins)
    print(n, 'minima', len(mins), 'saddles', len(sads), 'LHS %.5f RHS %.5f lower bound %.5f' % (lhs, rhs, low))
