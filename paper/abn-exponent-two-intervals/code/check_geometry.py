# Curated by Paata Ivanisvili
# Numerical tests (evidence only, not part of any proof) for the paper
# "The exponent in the Amrein-Berthier-Nazarov inequality for two intervals against an arbitrary set".
# The Martin function u_E of E = union of [a_i,b_i] is computed from theta' = Q/R^(1/2), Q monic of degree N,
# with integral 0 over every component (Lemma 4.1(a)).
import numpy as np
rng = np.random.default_rng(20261231)
GN, GW = np.polynomial.legendre.leggauss(200)
CH = np.cos((2*np.arange(1, 401)-1)*np.pi/800)

class Mart:
    def __init__(s, a, b):
        s.a = np.array(a, float); s.b = np.array(b, float); s.N = N = len(a)
        s.c = (s.a+s.b)/2; s.h = (s.b-s.a)/2
        A = np.zeros((N, N)); r = np.zeros(N)
        for i in range(N):
            x = s.c[i]+s.h[i]*CH; w = s.w(x, i)
            F = [x-s.c[l] for l in range(N)]
            for j in range(N):
                t = w.copy()
                for l in range(N):
                    if l != j: t = t*F[l]
                A[i, j] = t.mean()
            t = w.copy()
            for l in range(N): t = t*F[l]
            r[i] = -t.mean()
        s.d = np.linalg.solve(A, r)
        s.xi = np.array([s.root(i) for i in range(N)])
        s.mx = np.array([s.u(s.xi[i], i) for i in range(N)])
    def w(s, x, i):
        w = np.ones_like(x)
        for j in range(s.N):
            if j != i: w = w/np.sqrt(np.abs((x-s.a[j])*(x-s.b[j])))
        return w
    def Q(s, x):
        x = np.asarray(x, float); p = np.ones_like(x)
        for l in range(s.N): p = p*(x-s.c[l])
        for j in range(s.N):
            t = np.ones_like(x)*s.d[j]
            for l in range(s.N):
                if l != j: t = t*(x-s.c[l])
            p = p+t
        return p
    def root(s, i):
        lo, hi = s.a[i], s.b[i]; up = s.Q(lo) > 0
        for _ in range(100):
            m = (lo+hi)/2
            if (s.Q(m) > 0) == up: lo = m
            else: hi = m
        return (lo+hi)/2
    def u(s, x, i):                        # x in component i
        ph = np.arccos(np.clip((x-s.c[i])/s.h[i], -1, 1)); t = (GN+1)/2*ph; y = s.c[i]+s.h[i]*np.cos(t)
        return abs(np.sum(GW*s.Q(y)*s.w(y, i))*ph/2)
    def X(s, x):                           # theta' outside E
        return abs(s.Q(x))/np.sqrt(np.abs(np.prod((x-s.a)*(x-s.b))))

def aD(D): return 2*np.sqrt(D*(1+D))/(1+2*D)

def rnd(N):
    l = rng.dirichlet(np.ones(N)*rng.choice([.3, 1., 3.])); l = np.maximum(l, 1e-4); l = l/l.sum()
    g = 10**rng.uniform(-2.5, .5, N-1); a = [0.]
    for i in range(N-1): a.append(a[-1]+l[i]+g[i])
    a = np.array(a); return a, a+l, g

def test_three(n=2000):
    m1 = m2 = 1e9; cnt = 0
    for _ in range(n):
        N = int(rng.integers(2, 6)); a, b, g = rnd(N); M = Mart(a, b); G = np.concatenate([[0], np.cumsum(g)])
        for i in range(N):
            s = 2*M.mx[i]; p = i
            for j in range(i+1, N): s += 2*aD(G[j]-G[p])*M.mx[j]; p = j
            p = i
            for j in range(i-1, -1, -1): s += 2*aD(G[p]-G[j])*M.mx[j]; p = j
            m1 = min(m1, 1-s); cnt += 1
            for j in range(N):
                for k in range(j+1, N):
                    if i not in (j, k):
                        D = min(abs(G[i]-G[j]), abs(G[i]-G[k]), abs(G[j]-G[k])); m2 = min(m2, 1-2*M.mx[i]-2*aD(D)*(M.mx[j]+M.mx[k]))
    print('Theorem 4.8:', cnt, 'chains, min of |E| - right side =', m1, '; Theorem 1.3: min of 1 - left side =', m2, flush=True)

def test_crit(n=1500):
    w0 = w1 = w2 = 1e9
    for _ in range(n):
        N = int(rng.integers(1, 5)); a, b, g = rnd(N+1); E = Mart(a, b); M = Mart(a[:-1], b[:-1])
        d = E.xi[:-1]-M.xi; w1 = min(w1, d.min()); L = b[:-1]-a[:-1]
        if (L > .02).any(): w0 = min(w0, d[L > .02].min())
        for x in np.linspace(a[-1], b[-1], 5): w2 = min(w2, 1-np.prod((x-E.xi[:-1])/(x-M.xi)))
    print('Lemma 4.5: min of xi_i - xi_i^0 =', w1, '(up to rounding; for components longer than 0.02:', w0, '); min of 1 - ratio of the products in (crit) =', w2, flush=True)

def ph(ab, N):                             # (p_1..p_N, h_1..h_N) from the end points
    M = Mart(ab[:N], ab[N:]); s0 = 0.; t = (GN+1)/2*np.pi
    for i in range(N):
        y = M.c[i]+M.h[i]*np.cos(t); uu = np.array([M.u(v, i) for v in y]); s0 += np.sum(GW*uu/(ab[0]-y)*M.h[i]*np.sin(t))*np.pi/2
    p = [ab[0]-s0/np.pi]
    for i in range(N-1):
        lo, hi = M.b[i], M.a[i+1]; y = (lo+hi)/2+(hi-lo)/2*np.cos(t); w = np.array([M.X(v) for v in y])
        p.append(p[-1]+np.sum(GW*w*(hi-lo)/2*np.sin(t))*np.pi/2)
    return np.concatenate([p, M.mx]), M

def test_var(n=6):
    er = 0.
    for _ in range(n):
        N = int(rng.integers(2, 4)); l = rng.uniform(.2, 1, N); g = rng.uniform(.2, 1, N-1); a = [0.]
        for i in range(N-1): a.append(a[-1]+l[i]+g[i])
        a = np.array(a); ab = np.concatenate([a, a+l]); f0, M = ph(ab, N); e = 1e-5; I = np.eye(2*N)
        J = np.array([(ph(ab+e*I[k], N)[0]-ph(ab-e*I[k], N)[0])/(2*e) for k in range(2*N)]).T
        for i in range(N):
            rhs = np.zeros(2*N); rhs[N+i] = 1; v = np.linalg.solve(J, rhs)
            R = abs(np.prod((M.xi[i]-M.a)*(M.xi[i]-M.b))); ka = np.prod([abs(M.xi[i]-M.xi[j]) for j in range(N) if j != i])/np.sqrt(R)
            er = max(er, np.abs(v-1/(ka*(ab-M.xi[i]))).max())
    print('Lemma 4.2: largest difference between numerical and predicted velocities =', er, flush=True)

def test_algebra(n=400000):
    mu, p0, g = [10**rng.uniform(-3, 2, n) for _ in range(3)]; v = p0*rng.uniform(1e-6, 1-1e-6, n); A1 = v*(p0-v); t = g+v; A2 = t*(t+mu)
    lhs = (p0*np.sqrt(A2/A1)-mu*np.sqrt(A1/A2))/(t+mu/2)
    print('Lemma 4.6: min of left side / right side =', (lhs/(2*aD(g/(mu+p0)))).min(), flush=True)

def test_close(n=800):
    w = 1e9
    for _ in range(n):
        N = int(rng.integers(2, 5)); a, b, g = rnd(N); M = Mart(a, b)
        for i in range(N):
            for x in np.linspace(a[i], b[i], 7)[1:-1]:
                tail = (b[i]-x)+sum(b[j]-a[j] for j in range(i+1, N)); w = min(w, np.sqrt(tail*(1-tail))-M.u(x, i))
    print('Lemma 4.3: min of u_{M_c}(Tx) - u_M(x) =', w, flush=True)

def test_sigma(n=1500):
    w4 = w5 = 1e9
    for _ in range(n):
        q = 10**rng.uniform(-3, np.log10(.5)); k = 10**rng.uniform(-4, np.log10(.5)); M = Mart([-(1-q)-k/2, k/2], [-k/2, k/2+q])
        R = q+k/2; La = 2*np.arcsinh(np.sqrt(2*q/k+1)); Us = np.sqrt(q*(1-q+k)); w5 = min(w5, q/(2*aD(k))/M.mx[1]-1)
        for x in np.linspace(k/2, R, 9)[1:-1]: w4 = min(w4, (np.sqrt((1-q+k/2+x)*(R-x))-Us*np.arccosh(R/x)/La-M.u(x, 1))/Us)
    print('Lemma 6.2: min of (bound - u_Sigma)/U_* =', w4, '; min of n_1/n - 1 =', w5, flush=True)

def test_identity(n=1000):
    q = rng.uniform(.001, .1, n); s = rng.uniform(0, .99, n); l = 1+(1-q)/q*2*s**2/(1+s**2)-(1-q)*(1+s)/(1-s)
    r = ((q-s)**2+s**2*(1-2*q-2*s)+q**2*s*(1+s+s**2))/(q*(1-s)*(1+s**2))
    print('Lemma 6.1, identity: largest relative error =', np.abs((l-r)/(1+np.abs(l))).max(), flush=True)

if __name__ == '__main__':
    assert abs(Mart([0.], [2.]).mx[0]-1) < 1e-12
    test_identity(); test_algebra(); test_var(); test_sigma(); test_close(); test_crit(); test_three()
