# Curated by Paata Ivanisvili
# m = 2, n = 1, f a step function: closed forms for P, V, Q, p of Section 2.
#   P = d^T [arctan(ab/(t rho))] d,  V = 2 d^T [arcsinh(b/sqrt(t^2+a^2))] d,  Q = 2 d^T [1/rho] d,
# a = e_k - x, b = e_l - x, d = jumps of f at the end points e_k.
# (A) Lemma 1: Q >= 0, sup p/P^{1/2}, sup t(|grad P|+Q)/P.
# (B) the contour identity (1/m) int F^{1/m-1} Q = closed contour integral of F^{1/m} dz.
# (C) the quotients of (2.4), (2.8), (2.9) by B_eps for multi-scale densities.
import numpy as np
np.seterr(all='ignore')
rng = np.random.default_rng(1)


def jumps(c):
    return np.diff(np.concatenate([[0.0], c, [0.0]]))


def fields(c, e, X, T):
    """P,V,Q,p at the points (X,T) (1-d arrays), exact formulas"""
    d = jumps(c)
    P = np.empty(len(X)); V = P.copy(); Q = P.copy(); p = P.copy()
    for i, (x, t) in enumerate(zip(X, T)):
        a = (e - x)[:, None]; b = (e - x)[None, :]
        rho = np.sqrt(t*t + a*a + b*b)
        P[i] = d @ np.arctan(a*b/(t*rho)) @ d
        V[i] = 2*(d @ np.arcsinh(b/np.sqrt(t*t + a*a)) @ d)
        Q[i] = 2*(d @ (1/rho) @ d)
        p[i] = -(d @ np.arctan((e - x)/t))/np.pi
    return P, V, Q, p


def cantor(k, ratio, asym=0.5):
    """density of level k: each interval -> left part (mass asym), right part, lengths ratio"""
    ints = [(-1.0, 2.0, 1.0)]
    for _ in range(k):
        new = []
        for (l, L, mass) in ints:
            new.append((l, ratio*L, asym*mass)); new.append((l + (1 - ratio)*L, ratio*L, (1 - asym)*mass))
        ints = new
    e = sorted(set([l for l, L, m in ints] + [l + L for l, L, m in ints]))
    e = np.array(e); c = np.zeros(len(e) - 1)
    for (l, L, mass) in ints:
        i = np.argmin(abs(e - l)); c[i] = mass/L
    return c, e


def area_terms(c, e, eps, nx=400, nt=120):
    """trapezoidal rule in log t; uses finite differences for |grad F|^2 and |grad p|^2"""
    am, ap = -1.5, 1.5
    ts = np.exp(np.linspace(np.log(eps), np.log(2.0), nt))
    xs = np.linspace(am, ap, nx)
    PP = np.empty((nt, nx)); VV = PP.copy(); QQ = PP.copy(); pp = PP.copy()
    for j, t in enumerate(ts):
        PP[j], VV[j], QQ[j], pp[j] = fields(c, e, xs, np.full(nx, t))
    F = PP + 1j*VV
    G = F**0.5
    def integ(A):
        return np.trapezoid(np.trapezoid(A, xs, axis=1), ts)
    lhs = 0.5*integ(F**(-0.5)*QQ)
    contour = np.trapezoid(G[0], xs) + 1j*np.trapezoid(G[:, -1], ts) - np.trapezoid(G[-1], xs) - 1j*np.trapezoid(G[:, 0], ts)
    Fx = np.gradient(F, xs, axis=1); Ft = np.gradient(F, ts, axis=0)
    px = np.gradient(pp, xs, axis=1); pt = np.gradient(pp, ts, axis=0)
    s = (ts - eps)[:, None]
    B = 1 + np.trapezoid(abs(F[0])**0.5, xs)
    I24 = integ(abs(F)**(-0.5)*QQ)
    I28 = integ(s*abs(F)**(-1.5)*(abs(Fx)**2 + abs(Ft)**2))
    I29 = integ(s*(px**2 + pt**2)/pp)
    ent = np.trapezoid(pp[0]*np.log(np.maximum(pp[0], 1e-300)), xs)
    return dict(lhs=lhs, contour=contour, B=B, I24=I24, I28=I28, I29=I29, ent=ent, minQ=QQ.min(),
                p_over_sqrtP=(pp/np.sqrt(PP)).max(), tgrad=(ts[:, None]*(abs(Fx.real) + QQ)/PP).max())


if __name__ == '__main__':
    print('one interval f = 1/2 on (-1,1), eps = 1e-3')
    r = area_terms(np.array([0.5]), np.array([-1.0, 1.0]), 1e-3, nx=1201, nt=300)
    print({k: (np.round(v, 5)) for k, v in r.items()})
    for ratio, asym in ((1/3, 0.5), (0.45, 0.5), (0.45, 0.2), (0.15, 0.5)):
        for k in (1, 2, 3, 4):
            c, e = cantor(k, ratio, asym)
            r = area_terms(c, e, 0.2*ratio**k, nx=1201, nt=160)
            print('ratio %.2f asym %.1f k=%d  minQ=%.2e sup p/P^.5=%.3f  identity err=%.1e | B=%.3f  (2.4)/B=%.3f (2.8)/B=%.3f (2.9)/B=%.3f entropy/B=%.3f'
                  % (ratio, asym, k, r['minQ'], r['p_over_sqrtP'], abs(r['lhs'] - r['contour']), r['B'],
                     r['I24']/r['B'], r['I28']/r['B'], r['I29']/r['B'], r['ent']/r['B']))
