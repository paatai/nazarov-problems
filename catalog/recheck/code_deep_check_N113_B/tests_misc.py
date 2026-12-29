# Curated by Paata Ivanisvili
"""Floating-point attacks (no certificates).
(1) Lemma 6.1: fourth moment of densities with concave (n-1)st root against the plateau family.
(2) Prop. 2.2(iii): V <= 3.2 D in dimension one.   (3) cube: a, b in high dimension against Theorem 1.2.
(4) Lemma 8.1 and the energies of Sections 10-11 on bodies of revolution, n = 50 (exact values against the certified bounds)."""
import numpy as np, sys, functools
print = functools.partial(print, flush=True)
from scipy.special import gammaln, eval_gegenbauer, ndtr, log_ndtr, ndtri
from scipy.optimize import brentq
from math import factorial, comb
rng = np.random.default_rng(3)

def pj(n, j, z):
    s = (1-z)**(j+1)/(j+1)
    for i in range(j+1):
        c = factorial(j)/factorial(j-i)*n**i
        for r in range(1, i+1): c /= (n+r)
        s = s + c*(1-z)**(j-i)*z**(i+1)
    return s
XG, WG = np.polynomial.legendre.leggauss(40)
def pl_moments(n, kn, va):
    """moments 0..4 of the density proportional to g^(n-1), g piecewise linear and concave (composite Gauss-Legendre)"""
    m = np.zeros(5)
    for a, b, ga, gb in zip(kn, kn[1:], va, va[1:]):
        s = (ga-gb)/(b-a); W = b-a if s <= 0 else min(b-a, 40*ga/(s*(n-1))); K = max(1, int(np.ceil((n-1)*s*W/ga/2))) if s > 0 else 1
        e = np.linspace(0, W, K+1)
        for u, v in zip(e, e[1:]):
            t = a+(u+v)/2+(v-u)/2*XG; g = np.maximum(ga-s*(t-a), 0)**(n-1)*WG*(v-u)/2
            for j in range(5): m[j] += (g*t**j).sum()
    return m
def part1(trials=1500):
    for n in (3, 10, 23, 50, 98, 200, 474):
        worst = -9; below = 0; mz = lambda z: pj(n, 1, z)/np.sqrt(pj(n, 2, z))
        for _ in range(trials):
            k = rng.integers(1, 6); sl = np.sort(rng.exponential(rng.choice([.02, .2, 1, 5, 20])/n*10, size=k)); le = rng.exponential(1, size=k)*rng.choice([.01, .1, 1], size=k)
            if rng.choice([0, 1]): sl[0] = 0
            kn = [0.]; va = [1.]
            for s_, l_ in zip(sl, le):
                nv = va[-1]-s_*l_
                if nv <= 0: kn.append(kn[-1]+va[-1]/s_); va.append(0.); break
                kn.append(kn[-1]+l_); va.append(nv)
            m = pl_moments(n, kn, va); m = m/m[0]; m1 = m[1]/np.sqrt(m[2]); m4 = m[4]/m[2]**2
            if m1 >= mz(0.)-1e-12: z = 0.
            elif m1 <= mz(1.): below = max(below, mz(1.)-m1); z = 1.
            else: z = brentq(lambda z: mz(z)-m1, 0, 1, xtol=1e-14)
            worst = max(worst, m4/(pj(n, 4, z)/pj(n, 2, z)**2)-1)
        print("(1) n=%d: max of (fourth moment)/(plateau value) - 1 over %d random densities: %.1e; mean below the cone value by at most %.1e" % (n, trials, worst, below))
def part2():
    x = np.linspace(-9, 9, 400001); g = np.exp(-x*x/2); g /= g.sum()
    def test(name, T):
        tau = np.gradient(T, x); tau = np.maximum(tau, 1e-300); tau = tau/(g*tau).sum(); V = (g*(tau-1)**2).sum(); D = -(g*np.log(tau)).sum()
        print("(2) %-28s V/D = %.4f" % (name, V/D))
    test("uniform", 2*ndtr(x)-1); test("two-sided exponential", -np.sign(x)*(log_ndtr(-np.abs(x))+np.log(2)))
    # truncated exponential  exp(-c|x|), |x|<1
    for c in (1., 5., 20.): u = 2*ndtr(np.abs(x))-1; test("exp(-%g|x|) on [-1,1]" % c, -np.sign(x)*np.log1p(-u*(1-np.exp(-c)))/c)
def part3():
    s = (np.arange(500)+.5)*.04
    for n in (47, 100, 475, 1000):
        M = 1200; X = []
        for _ in range(M//200):
            u = rng.normal(size=(200, n)); u /= np.linalg.norm(u, axis=1)[:, None]; lp = np.zeros((200, len(s)))
            for i in range(0, n, 25): y = u[:, i:i+25, None]*s; q = np.sin(y)/y; lp += np.log(np.abs(q)).sum(1); sg = np.sign(q).prod(1); lp = np.where(sg > 0, lp, -745.)
            X.append(np.log(np.exp(lp).sum(1)))
        X = np.concatenate(X); v = X.var(); b = (n*n/2+n)*v
        a = n/2*np.log((n+2)/3) - (n*np.log(2)-(n/2*np.log(np.pi)-gammaln(n/2+1)))
        print("(3) cube n=%d: a = %.4f, b ~ (n^2/2+n) Var(log z) = %.3e, b/a = %.2e (Theorem 1.2: %s)" % (n, a, b, b/a, .7*475/n if n >= 475 else '-'))
def part4(n=50):
    sys.path.insert(0, '.'); import harmonic as h
    from tests_revolution import cyl, cone, psum, slab, nodes, Rev
    x, w = nodes(n); lam = (n-2)/2; G = {j: eval_gegenbauer(j, lam, x) for j in range(0, 60)}; g2 = {j: (w*G[j]**2).sum() for j in G}
    eta = {0: 1.}; L = lambda j: j*(n+j-2)
    for j in range(0, 58, 2): eta[j+2] = -(j+1)/(n+j-1)*eta[j]
    P, rs, i, r = h.solve(n); f_ = lambda q: float(q.upper()); As = float(P['a'].upper())
    print("(4) n=%d, bounds computed for all a <= a_* = %.4f" % (n, As))
    for nm, f0 in (("cylinder", cyl), ("double cone", cone), ("p=1.2", psum(1.2)), ("p=6", psum(6)), ("slab", slab(1/np.sqrt(n)))):
        def mk(k):
            lr = lambda t: f0(t*np.exp(k)/np.sqrt(np.exp(2*k)*t*t+1-t*t)) - .5*np.log(np.exp(2*k)*t*t+1-t*t); l = (n-1)*lr(x); g = np.exp(l-l.max()); return g/(w*g).sum(), lr
        lo, hi = -6., 6.
        for _ in range(100):
            m = (lo+hi)/2
            if (w*mk(m)[0]*(n*x*x-1)).sum() > 0: lo = m
            else: hi = m
        f, lr = mk(lo); a = Rev(n, lr).data()[3]; ent = (w*f*np.log(f)).sum(); c = {j: (w*f*G[j]).sum()/g2[j] for j in range(0, 58, 2)}
        K = Rev(n, lr); l0 = (n-1)*lr(x); l0 = l0.max()+np.log((w*np.exp(l0-l0.max())).sum()); zz = np.exp(K.funk_log(lambda t: (n-1)*lr(t), x)-l0); zz /= (w*zz).sum(); z2 = {j: (eta[j]*c[j])**2*g2[j] for j in c}; b = K.data(np.log(zz))[3]
        cf = {j: (w*x*f*G[j]).sum()/g2[j] for j in range(1, 56, 2)}      # t f
        # directional energies for e = axis: E|U^{(j)}.e|^2 = n (j eta_{j-1})^2 |Pi_j(theta_e f)|^2
        ax = {j: n*(j*eta[j-1])**2*cf[j]**2*g2[j] for j in range(3, 56, 2)}
        tot4 = n*(1+L(4))*z2[4]; tail8 = n*sum((1+L(j))*z2[j] for j in range(8, 58, 2)); e6 = n*(1+L(6))*z2[6]
        Aj = {j: factorial(j)/float(h.Nj(n, j))*(w*f*G[j]**2).sum()/g2[j] for j in (2, 3, 4, 5)}
        print("  %-11s a=%.4f <f log f>=%.4f max z=%.4f (z_+=%.3f) b=%.2e <= a*C/lambda=%.2e" % (nm, a, ent, zz.max(), f_(P['zp']), b, a*f_(r)))
        print("     axis d_j: %s  bounds %s" % (["%.2e" % v for v in (ax[3], ax[5], sum(ax[j] for j in ax if j >= 7))], ["%.3f" % f_(P['d'][j]) for j in (3, 5, 7)]))
        print("     deg 4: %.2e <= a u_4=%.2e;  deg 6: %.2e <= %.2e;  deg>=8: %.2e <= %.2e;  n/2<z^4-1>=%.2e <= %.2e" % (tot4, a*f_(n*(1+L(4))*P['R4']/L(4)**2), e6, a*f_(n*(1+L(6))*P['R6']/L(6)**2), tail8, a*f_(P['R8']), n/2*((w*zz**4).sum()-1), a*f_(P['U0'])))
        print("     zonal E_*P[X^j]^2, j=2..5: %s  bounds %s" % (["%.3g" % Aj[j] for j in Aj], ["%.3g" % f_(P['A'][j]) for j in Aj]))
if __name__ == "__main__":
    [globals()['part'+k]() for k in (sys.argv[1] if len(sys.argv) > 1 else '1234')]
