# Curated by Paata Ivanisvili
# Paper audit 2 of paper/reflectionless-all-dimensions: Section 9.  (1) identity (9.3) for finite measures seen from a random point;
# (2) Lemmas 9.2, 9.3 and 9.5 for the lattice alpha*Z^2 (exact convolution on a grid): I_n, n*I_n -> k/2, sum I_n <= log(e(N)/e(1));
# (3) sigma(alpha) of Remark 9.7; (4) the elementary inequalities in the proof of Lemma 9.3.
import numpy as np, math
rng = np.random.default_rng(3)
print('Curated by Paata Ivanisvili')
def fisher(points, w, a, n=1201, L=9.0):
    # nu = mu-x with x of law mu/|mu|; a constant (constants are invariant); d = 2, left and right side of (9.3)
    P, w = np.asarray(points, float), np.asarray(w, float); M = w.sum(); left = 0
    for i in range(len(P)):
        y = P-P[i]; g = np.exp(-(y**2).sum(1)/2); left += w[i]/M*np.sum(w*(a @ a-(y @ a)**2)*g)
    left *= math.pi/2
    lo, hi = P.min()-L, P.max()+L; t = np.linspace(lo, hi, n); X, Y = np.meshgrid(t, t, indexing='ij'); W = np.zeros_like(X); dW = np.zeros_like(X); 
    for p, q in zip(P, w):
        e = q*np.exp(-(X-p[0])**2-(Y-p[1])**2); W += e; dW += e*(-2)*((X-p[0])*a[0]+(Y-p[1])*a[1])
    # sum over i of w_i/M * int G(x)(a.grad W_{mu-p_i}(x))^2/W dx = (1/M) int W (a.grad W)^2/W dx = (1/M) int (a.grad W_mu)^2 dx  (translation)
    right = np.sum(dW**2)*(t[1]-t[0])**2/M
    return left, right
for k in range(3):
    n = 6; print('(9.3):', ['%.8f' % v for v in fisher(rng.uniform(-1.5, 1.5, (n, 2)), rng.uniform(.2, 2, n), rng.normal(size=2))])
def lattice(alpha, N):
    m = 2*int(7*math.sqrt(N)/alpha)+61; x = alpha*(np.arange(m)-m//2); g = np.exp(-x**2/2); F = g.sum(); p1 = g/F; s1 = (x**2*p1).sum()
    p = p1.copy(); tot = 0; out = []; e = lambda r: np.exp(-(alpha*np.arange(-4000, 4001))**2/(2*r)).sum()
    for n in range(2, N+1):
        q = np.convolve(p, p1, 'same'); I = 0
        # I_n = E over X_1 of the relative entropy of the law of X_n given X_1 with respect to the law of X_n (one coordinate; two coordinates: twice)
        for i in np.nonzero(p1 > 1e-13)[0]:
            sh = i-m//2; r = np.zeros(m); 
            if sh >= 0: r[sh:] = p[:m-sh]
            else: r[:sh] = p[-sh:]
            ok = (r > 1e-14) & (q > 1e-300); I += p1[i]*np.sum(r[ok]*np.log(r[ok]/q[ok]))
        tot += I; p = q
        if n in (2, 5, 20, 60): out.append((n, round(float(2*n*I), 5), round(float(2*tot), 5), round(2*math.log(float(e(n)/e(1))), 5)))
    return s1, out
for al in (.7, 1.5, 3.0): s1, out = lattice(al, 60); print('lattice alpha=%.1f, k=2: s_1 = %.5f; (n, n I_n, sum I, log e(n)/e(1)) =' % (al, 2*s1), out)
sig = lambda a: sum((a*n)**2*math.exp(-(a*n)**2/2) for n in range(-400, 401))/sum(math.exp(-(a*n)**2/2) for n in range(-400, 401))
print('sigma(alpha):', [(a, round(sig(a), 6)) for a in (.1, .5, 1, 2, 3, 4, 6)])
u = np.linspace(-60, 60, 2400001); ps = np.clip(u, -1, 1); print('|psi(u)-u| <= |u|^3:', bool(np.all(np.abs(ps-u) <= np.abs(u)**3+1e-15)), ' e^psi-1 <= u+u^2/2+2|u|^3:', bool(np.all(np.exp(ps)-1 <= u+u*u/2+2*np.abs(u)**3+1e-14)))
