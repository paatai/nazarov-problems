# Curated by Paata Ivanisvili
# 0 < s < 1: Lemmas 4.1-4.3.  Triangles are normalized by L = 1 (longest side); sides a <= b <= 1, a+b >= 1.
# Printed: minimum over all triangles of Sym F_eps (times L^{2s}) for h = Fourier transform of a bump, and the bound (2-2^s)/2 of Lemma 4.1;
# maximum of |Sym K K| for random odd kernels of the class K(s,1) near degenerate triangles.
import numpy as np
rng = np.random.default_rng(1)
g, w = np.polynomial.legendre.leggauss(400)
bump = np.exp(-1/(1-g**2)); bump /= (w*bump).sum()
U = np.linspace(0, 60, 60001); TAB = np.concatenate([np.cos(np.multiply.outer(p, g))@(w*bump) for p in np.array_split(U, 60)])
def h(u): return np.interp(np.abs(u), U, TAB)   # |log(a/b)| <= 21 here
# triangles: uniform + graded towards the degenerate ones
def tri(N):
    a = np.concatenate([10**rng.uniform(-9, 0, N), rng.uniform(0, 1, N)])
    tau = np.concatenate([10**rng.uniform(-12, 0, N), rng.uniform(0, 1, N)]); rng.shuffle(tau)
    b = 1-a+a*tau                       # b in [1-a, 1]
    ok = b >= a
    return a[ok], b[ok], tau[ok]
def cosines(a, b, tau):
    # angles opposite to a, b, 1 ; stable formulas (1-b = a(1-tau))
    d = a*(1-tau)
    ca = 1-(a*a-d*d)/(2*b)              # cos opposite a: ((b^2+1)-a^2)/(2b) = 1-(a^2-(1-b)^2)/(2b)
    cb = (a*a+1-b*b)/(2*a); cb = (a*a+d*(1+b))/(2*a)
    c1 = (a*a+b*b-1)/(2*a*b); c1 = (a*a-d*(1+b))/(2*a*b)
    return ca, cb, c1
for s in (.05, .3, .6, .9, .99):
    a, b, tau = tri(400000); ca, cb, c1 = cosines(a, b, tau)
    def sym(eps):
        # vertex opposite to a has sides b,1 ; opposite b: a,1 ; opposite 1: a,b
        H = lambda r: h(eps*np.log(r)) if eps > 0 else 1.
        T = ca*b**(-s)*H(b)
        # the two vertices of the short side a: a^{-s}[cb*H(a) + c1*b^{-s}*H(a/b)]
        return T+a**(-s)*(cb*H(a)+c1*b**(-s)*H(a/b))
    m = [sym(e).min() for e in (0., .02, .1, .3, 1.)]
    print('s=%.2f  bound of Lemma 4.1: %.4f   min Sym F_eps for eps = 0, .02, .1, .3, 1:  ' % (s, (2-2**s)/2), ' '.join('%.4f' % x for x in m))
# Lemma 4.3, plane, random kernels of the class: K(u)=|u|^{-s} Re sum_n c_n psi_n(log|u|) e^{i n theta}, n odd, normalized numerically
print('Lemma 4.3: max |Sym K K| L^{2s} / (size of the class norm)^2')
for s in (.3, .9, 1.):
    best = 0
    for trial in range(30):
        ns = rng.choice([1, 3, 5, 7], 3); om = rng.uniform(-3, 3, 3); ph = rng.uniform(0, 6.28, 3); c = rng.normal(size=3)
        def K(u):
            r = np.hypot(u[0], u[1]); th = np.arctan2(u[1], u[0]); lr = np.log(r)
            return r**(-s)*sum(ci*np.cos(n*th+o*lr+p) for ci, n, o, p in zip(c, ns, om, ph))
        nrm = sum(abs(ci)*(1+n+abs(o)+s) for ci, n, o in zip(c, ns, om))
        N = 40000; al = 10**rng.uniform(-6, 0, N); th = rng.uniform(0, 6.28, N); ph0 = rng.uniform(0, 6.28, N)
        x = np.zeros((2, N)); y = al*np.array([np.cos(th), np.sin(th)]); z = np.array([np.cos(ph0), np.sin(ph0)])
        L = np.maximum(np.maximum(np.hypot(*(x-y)), np.hypot(*(x-z))), np.hypot(*(y-z)))
        S = K(x-y)*K(x-z)+K(y-z)*K(y-x)+K(z-x)*K(z-y)
        best = max(best, (np.abs(S)*L**(2*s)).max()/nrm**2)
    print('  s=%.1f: %.3f' % (s, best))
