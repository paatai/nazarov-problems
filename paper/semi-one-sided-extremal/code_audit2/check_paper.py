# Curated by Paata Ivanisvili
"""Independent numerical tests for the paper audit (evidence only; no proof uses them).
The cost is computed from its definition by least squares, the determinants separately.
"""
import numpy as np
rng = np.random.default_rng(7)

def series_exp(a, N):                         # exp of a power series a (a[0]=0), coefficients 0..N
    e = np.zeros(N+1, complex); e[0] = 1
    for q in range(1, N+1): e[q] = sum(j*a[j]*e[q-j] for j in range(1, q+1))/q
    return e
def muhat(w, z, N): return np.array([np.sum(w*np.conj(z)**q) for q in range(N+1)])
def delta(mu, N): a = -2*mu[:N+1].astype(complex); a[0] = 0; return series_exp(a, N)
def minimizer(d, K):
    K = sorted(K); N = max(K); A = np.array([[d[k-i] if i <= k else 0 for i in range(1, N+1)] for k in K]); b = -d[K]
    w = A.conj().T@np.linalg.solve(A@A.conj().T, b); return np.concatenate([[1], w])
def rand_mu(n=None):
    n = n or rng.integers(1, 6); return rng.exponential(1, n)*rng.choice([.2, 1., 2.]), np.exp(2j*np.pi*rng.random(n))
def E(M, n): return series_exp(np.concatenate([[0], np.full(n, 2*M)]), n).real
def D2(M, n): return np.sum(E(M, n)**2)
def Lam(M, n): return np.sum(E(M, n))
def gram(d, S):
    S = sorted(S); return np.linalg.slogdet(np.array([[sum(np.conj(d[s-i])*d[t-i] for i in range(min(s, t)+1)) for t in S] for s in S]))[1] if S else 0.
def randK(m, n): return sorted(rng.choice(np.arange(1, m+1), size=n, replace=False).tolist())

bad = dict(thm2b=0, conj=0, thm4=0, short=0, long=0); worst = dict(gram=0, deriv=0, virial=0); ratio = -9
for _ in range(3000):
    w, z = rand_mu(); K = randK(9, rng.integers(1, 5)); N = max(K); mu = muhat(w, z, N); d = delta(mu, N); v = minimizer(d, K); c2 = np.sum(abs(v)**2); M = w.sum()
    r = abs(np.log(c2)-(gram(d, K)-gram(d, [k-1 for k in K]))); worst['gram'] = max(worst['gram'], r)
    ac = np.array([np.sum(v[:N+1-q]*np.conj(v[q:])) for q in range(N+1)])                          # r_q
    vir = 2*np.sum(np.arange(N+1)*(mu*ac).real); rhs = np.sum(np.arange(N+1)*abs(v)**2); worst['virial'] = max(worst['virial'], abs(vir-rhs)/(1+rhs))
    h = 1e-5; f = lambda t: np.sum(abs(minimizer(delta(mu*t, N), K))**2); num = (f(1+h)-f(1-h))/(2*h)
    ev = abs(np.polynomial.polynomial.polyval(z, v))**2; ex = 2*(np.sum(w*ev)-M*c2); worst['deriv'] = max(worst['deriv'], abs(num-ex)/(1+abs(ex)))
    bad['conj'] += c2 > D2(M, len(K))*(1+1e-9); ratio = max(ratio, np.log(c2)/np.log(D2(M, len(K))))
    d = delta(muhat(w, z, 2), 2); bad['thm2b'] += abs(d[2])**2 > 4*M*M*(1+abs(d[1])**2)*(1+1e-12)
print("max |log cost^2 - log D(K)/D(K-1)| = %.1e, relative error of the identity (1.4) = %.1e, of the derivative (2.1) along rays = %.1e" % (worst['gram'], worst['virial'], worst['deriv']))
print("violations: Theorem 2(b) %d, Conjecture 1 %d (largest log cost^2 / log D^2 = %.4f)" % (bad['thm2b'], bad['conj'], ratio))

# Theorem 2(a) in 60 digits (in double precision the linear system is too ill conditioned for large masses)
import mpmath as mp
mp.mp.dps = 60
def sexp(a, N):
    e = [mp.mpc(1)]
    for q in range(1, N+1): e.append(sum(j*a[j]*e[q-j] for j in range(1, q+1))/q)
    return e
b1 = b2 = 0
for _ in range(600):
    nn = rng.integers(1, 6); w = [mp.mpf(float(x)) for x in rng.exponential(1, nn)*rng.choice([.2, 1., 4.])]; z = [mp.expjpi(2*mp.mpf(float(x))) for x in rng.random(nn)]; M = sum(w); n = int(rng.integers(1, 7))
    mu = [sum(a*mp.conj(b)**q for a, b in zip(w, z)) for q in range(n+1)]; d = sexp([0]+[-2*t for t in mu[1:]], n); b = sexp([0]+[2*t for t in mu[1:]], n); Eq = sexp([0]+[2*M]*n, n)
    A = mp.matrix(n, n); rh = mp.matrix(n, 1)
    for k in range(1, n+1):
        rh[k-1] = -d[k]
        for i in range(1, k+1): A[k-1, i-1] = d[k-i]
    y = A.H*mp.lu_solve(A*A.H, rh); v = [mp.mpc(1)]+[y[i] for i in range(n)]
    b1 += max(abs(v[i]-b[i]) for i in range(n+1)) > mp.mpf(10)**-20*max(abs(t) for t in b); b2 += any(abs(b[q]) > Eq[q].real*(1+mp.mpf(10)**-40) for q in range(n+1))
print("violations: Theorem 2(a), minimizer is the Taylor polynomial of 1/delta: %d, |b_q| <= E_q: %d (600 tests)" % (b1, b2))

# Lemmas 6.1, 6.2, Theorem 4
for _ in range(1500):
    w, z = rand_mu(); M = w.sum(); eta = rng.choice([.3, .45, .5, .6]); R = next(r for r in range(1, 99) if eta**r < 1-eta)
    q = rng.integers(1, 5); Ks = []; x = int(rng.integers(1, 4))
    for j in range(q):
        T = {0}|set(rng.integers(0, 4, rng.integers(0, 3)).tolist()); Kj = sorted(x+t for t in T); Ks.append(Kj); x = int(np.ceil(Kj[-1]/eta))+int(rng.integers(0, 3))
        if x > 60: break
    W = {0}|set(rng.integers(0, 4, rng.integers(0, 4)).tolist()); J = [k for k in Ks if not {a-k[0] for a in k} <= W]; K = sum(Ks, []); N = max(K)
    d = delta(muhat(w, z, N), N); lc = .5*np.log(np.sum(abs(minimizer(d, K))**2)); bd = R*len(W)*M+sum((k[-1]-k[0])*np.log(2)+3*M for k in J); bad['thm4'] += lc > bd+1e-7
    A = sum(Ks[:-1], []); L = Ks[-1]; ca = np.log(np.sum(abs(minimizer(d, A))**2)) if A else 0.; g = L[0]-(max(A) if A else 0)-1
    bad['short'] += 2*lc > ca+gram(d, L)-gram(d, [g+l-L[0] for l in L])+1e-7; bad['long'] += lc > (L[-1]-L[0])*np.log(2)+3*M+ca/2+1e-7
print("violations: Lemma 6.1 %d, Lemma 6.2 %d, Theorem 4 %d" % (bad['short'], bad['long'], bad['thm4']))

# Theorem 5: orthonormal polynomials at the end point, the flow (7.3), the criterion and the last inequality
from numpy.polynomial.laguerre import lagval, laggauss
xs, ws = laggauss(60)
def qend(K, a):                                # values q_i(a) and coefficients alpha_i at L_0
    idx = [0]+sorted(K); Phi = np.array([lagval(a+xs, np.eye(max(K)+1)[k]) for k in idx]); G = (Phi*ws)@Phi.T; C = np.linalg.inv(np.linalg.cholesky(G))
    return C@np.array([lagval(a, np.eye(max(K)+1)[k]) for k in idx]), C[:, 0]
b1 = b2 = b3 = 0; ef = 0; hyp = 0
for _ in range(400):
    K = randK(7, rng.integers(1, 5)); a = rng.uniform(.05, 9); q, al = qend(K, a); d = delta(np.full(max(K)+1, a/2), max(K)); c2 = np.sum(abs(minimizer(d, K))**2)
    b1 += abs(np.sum(al**2)-c2) > 1e-5*c2; h = 1e-5; der = (qend(K, a+h)[1]-qend(K, a-h)[1])/(2*h)
    pred = .5*(q**2-1)*al+q*np.array([np.sum(q[:i]*al[:i]) for i in range(len(q))]); ef = max(ef, np.max(abs(der-pred)/(1+abs(pred))))
    ok = all(np.all(abs(qend(K, t)[0]) <= 1+1e-9) for t in np.linspace(0, a, 25)); hyp += ok; b2 += ok and c2 > D2(a/2, len(K))*(1+1e-9)
    n = rng.integers(1, 6); k = n+rng.integers(0, 6); b3 += np.any(abs(qend(list(range(1, n))+[int(k)], a)[0]) > 1+1e-7)
print("Theorem 5: cost formula (7.2) fails %d times, relative error of the flow (7.3) %.1e, criterion satisfied for %d of 400 sets, then bound violated %d times, |q_i(a)|>1 for {1..n-1,k}: %d" % (b1, ef, hyp, b2, b3))
x = np.linspace(0, 60, 3001); v = 0
for k in range(1, 30):
    c = np.array([delta(np.full(k+1, t/2), k).real for t in x[::30]]); v += np.any(c[:, k]**2 > x[::30]**2*np.sum(c[:, :k]**2, 1)*(1+1e-9)+1e-12)
print("last inequality of Theorem 5, k < 30, 0 <= x <= 60: violated for %d values of k" % v)

# Theorem 3(a) for K={3}: maximize over two and three atoms, compare d/dM log max with 2(U-1)
from scipy.optimize import minimize
def best(M, K, na=3, tries=12):
    N = max(K); B = (-1, None)
    def f(p): m = np.exp(p[:na]); m = M*m/m.sum(); return -np.log(np.sum(abs(minimizer(delta(muhat(m, np.exp(1j*np.concatenate([[0], p[na:]])), N), N), K))**2))
    for _ in range(tries):
        r = minimize(f, np.concatenate([rng.normal(0, 1, na), rng.uniform(0, 2*np.pi, na-1)]), method='Nelder-Mead', options=dict(maxiter=4000, maxfev=4000, xatol=1e-9, fatol=1e-13))
        if -r.fun > B[0]: B = (-r.fun, r.x)
    m = np.exp(B[1][:na]); m = M*m/m.sum(); z = np.exp(1j*np.concatenate([[0], B[1][na:]])); v = minimizer(delta(muhat(m, z, N), N), K); t = np.exp(2j*np.pi*np.arange(4096)/4096)
    return B[0], np.max(abs(np.polynomial.polynomial.polyval(t, v))**2)/np.sum(abs(v)**2), np.log(D2(M, len(K)))
for K in ([3], [2, 3]):
    for M in (.4, 1.1):
        h = .01; F = [best(M+s*h, K) for s in (-1, 0, 1)]
        print("K=%s M=%.1f: d/dM log max = %.4f, 2(U-1) = %.4f, log max = %.5f <= log D^2 = %.5f" % (K, M, (F[2][0]-F[0][0])/(2*h), 2*(F[1][1]-1), F[1][0], F[1][2]))
