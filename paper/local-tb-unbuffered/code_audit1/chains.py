# Curated by Paata Ivanisvili
# Paper audit 1, test 2 (own code): cells and chains of Sections 5-8 in a finite model that is exact.
# On a ball B_i the test functions are combinations of 1 and sigma, all kernels are finite sums out(x) in(y) with out, in in span(theta_B, tilde theta_B);
# <theta_B,1> = I0 rho^d, <tilde theta_B,sigma> = I1 rho^d, the mixed products vanish.  chi_I is one more output/functional with <chi_I, g e1^ + A e2^> = g |I|.
# Parts: (A) dimension 3: sizes of the links, L^p norms of the test functions, the parcel outside of Q; (B) exit links: Z f_Q = -A chi_I on Q for nested cubes;
# (C) dimension 4: exchange links of Section 7; (D) zone and connecting kernels of Section 8.
import numpy as np
rng = np.random.default_rng(5)
def consts(d, n=1500):                                                 # I0 = int theta, I1 = int |x_1| theta, sup |x_1| theta ; theta = exp(1 - 1/(1-|x|^2))
    from math import gamma, pi
    from numpy.polynomial.legendre import leggauss
    t, w = leggauss(n); r = (t+1)/2; w = w/2; th = np.exp(1-1/(1-r*r)); S = 2*pi**(d/2)/gamma(d/2); mean = gamma(d/2)/(pi**.5*gamma((d+1)/2))
    return S*np.sum(w*r**(d-1)*th), S*mean*np.sum(w*r**d*th), np.max(r*th)
class Chain:
    def __init__(s, d, kap, kap1, J, M, c0=.5):                        # balls 0..M ; |I| = 1
        s.d, s.J, s.M = d, J, M; i = np.arange(M+1); ib = np.minimum(i, J); s.I0, s.I1, s.smax = consts(d)
        s.rho = 2.0**(-ib-5); s.a = c0*2.0**(kap*ib); s.a1 = c0*2.0**(kap1*ib); s.rho[0] = 1/32; s.a[0] = s.a1[0] = 1.0
        s.vol = np.array([s.I0, s.I1])[None, :]*s.rho[:, None]**d       # <theta,1>, <tilde theta,sigma>
        s.nb = M+1
    def n(s, i, k, prime=False):                                        # dual functions n_{i,k}, n'_{i,k} as coefficient vectors
        v = np.zeros((s.nb, 2)); v[i, k-1] = 1/((s.a1 if prime else s.a)[i]*s.vol[i, k-1]); return v
    def e(s, k, prime=False, upto=None):                                # e_k (or e'_k) on the balls <= upto : coefficients of 1, sigma
        v = np.zeros((s.nb, 2)); a = (s.a1 if prime else s.a).copy(); v[:, k-1] = a
        if upto is not None: v[upto+1:] = 0
        return v
    def ip(s, u, f): return float(np.sum(u*f*s.vol))
def rank_kernel(ip, f, f1, n, n1, g, g1):                               # Lemma 5.1; checks the compatibility condition
    C = np.array([[ip(ga, fb) for fb in f1] for ga in g]); D = np.array([[ip(gb, fa) for gb in g1] for fa in f]); s = max(1, np.max(np.abs(C)))
    assert np.max(np.abs(C-D)) < 1e-9*s, 'compatibility fails'
    return [(ga, na) for ga, na in zip(g, n)]+[(nb, gb) for nb, gb in zip(n1, g1)]+[(-C[a, b]*n1[b], n[a]) for a in range(len(n)) for b in range(len(n1))]
def T(ip, K, f): return sum(o*ip(i, f) for o, i in K)
def Ts(ip, K, f): return sum(i*ip(o, f) for o, i in K)
def sup(c, u): return np.abs(u[:, 0])+c.smax*np.abs(u[:, 1])            # bound for sup of u on each ball
def size(c, K, i):                                                     # rho^d sup|K| (upper bound, ball by ball)
    m = 0
    P = sum(np.outer(sup(c, o)[[i, i+1]], sup(c, k)[[i, i+1]]) for o, k in K) if True else 0
    return float(np.max(P))*c.rho[i]**c.d
def ordinary(c, i): b = c.n(i+1, 1, True)-c.n(i, 1, True); b1 = c.n(i+1, 1)-c.n(i, 1); return [(b, c.n(i, 2)), (c.n(i, 2, True), b1)]
def exit_link(c, i, g, A):
    e = [c.e(1), c.e(2)]; e1 = [c.e(1, True), c.e(2, True)]; cut = lambda v: np.where(np.arange(c.nb)[:, None] == i, v, 0)
    f = e+[cut(g*e[0]+A*e[1])]; f1 = e1+[cut(g*e1[0]+A*e1[1])]; V2 = g*g+A*A
    xi = A*c.n(i+1, 1, True)-g*c.n(i+1, 2, True); xi1 = A*c.n(i+1, 1)-g*c.n(i+1, 2)
    ga = [0*xi, c.n(i+1, 1, True)-c.n(i, 1, True), -A*c.n(i, 1, True)+xi]; ga1 = [0*xi, c.n(i+1, 1)-c.n(i, 1), -A*c.n(i, 1)+xi1]
    n = [c.n(i+1, 1), c.n(i+1, 2), (g*(c.n(i, 1)-c.n(i+1, 1))+A*(c.n(i, 2)-c.n(i+1, 2)))/V2]
    n1 = [c.n(i+1, 1, True), c.n(i+1, 2, True), (g*(c.n(i, 1, True)-c.n(i+1, 1, True))+A*(c.n(i, 2, True)-c.n(i+1, 2, True)))/V2]
    return rank_kernel(c.ip, f, f1, n, n1, ga, ga1)
if __name__ == '__main__':
    print('(A) dimension 3: rho^3 sup|K| for the links (upper bounds), independent of J and of (g,A)')
    for p, q, ka, kb in ((1.1, 1.1, 1.6, 1.6), (1.2, 1.2, 1.6, 1.6), (1.05, 1.6, 1.85, 1.2)):
        assert ka < 2/p and kb < 2/q and ka+kb > 3 and 1/p+1/q > 1.5
        for J in (4, 8, 16, 32):
            c = Chain(3, ka, kb, J, J+8); o = max(size(c, ordinary(c, i), i) for i in range(1, J+7))
            x = max(size(c, exit_link(c, J+3, *(10.0**rng.uniform(-3, 3)*np.array([np.cos(t), np.sin(t)]))), J+3) for t in rng.uniform(0, 2*np.pi, 200))
            n = 4*2.0**(J+5)/4                                         # balls on an arc of length 4, |I| = 1
            chainp = n*4.19*c.rho[J]**3*c.a[J]**p; chainq = n*4.19*c.rho[J]**3*c.a1[J]**q; cell = sum(4.19*c.rho[i]**3*(c.a[i]**p+c.a1[i]**q) for i in range(1, J+1))
            q1 = q/(q-1); out = 4.19*c.rho[J]**3*(1/(c.a1[J]*c.vol[J+1, 1]))**q1
            print('   p=%.2f q=%.2f kappa=%.2f kappa\'=%.2f J=%2d: ordinary %.1e, exit %.1e ; int over the balls in the cell %.1e, on the chain (length 4 l) %.1e + %.1e ; int |xi|^{q\'} outside Q, g = 1: %.1e'
                  % (p, q, ka, kb, J, o, x, cell, chainp, chainq, out))
    print('(B) dimension 3: nested cubes R_1 < R_2 < R_3, one chain, random (g_R, A_R): max |Z f_R + A_R (|I| n\'_{1,1})| on R relative to the parcel, and what is left outside')
    c = Chain(3, 1.6, 1.6, 5, 60); ex = {1: 14, 2: 27, 3: 41}; co = {k: rng.normal(size=2)*10**rng.uniform(-1, 1) for k in ex}
    Ks = [exit_link(c, i, *co[[k for k in ex if ex[k] == i][0]]) if i in ex.values() else ordinary(c, i) for i in range(1, c.M)]
    for k in ex:
        g, A = co[k]; f = g*c.e(1, upto=ex[k])+A*c.e(2, upto=ex[k]); f1 = g*c.e(1, True, ex[k])+A*c.e(2, True, ex[k])
        for name, val, nn in (('Z ', sum(T(c.ip, K, f) for K in Ks), c.n(1, 1, True)), ('Z*', sum(Ts(c.ip, K, f1) for K in Ks), c.n(1, 1))):
            r = val+A*nn; s0 = np.max(np.abs(A*nn)); print('   R_%d, %s: inside %.1e, ball after the exit %.2e, further outside %.1e (parcel %.1e)' % (k, name, np.max(np.abs(r[:ex[k]+1]))/s0, np.max(sup(c, r)[ex[k]+1]), np.max(np.abs(r[ex[k]+2:]))/s0, np.max(sup(c, A*c.n(ex[k], 1, name == 'Z ')))))
