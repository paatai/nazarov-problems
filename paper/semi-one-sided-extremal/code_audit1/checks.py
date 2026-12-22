# Curated by Paata Ivanisvili
# Paper audit 1: independent tests of the statements as printed in main.tex (mpmath, 50 digits; v from the constraints in (1.1), not from the formulas of the paper).
import mpmath as mp, random
mp.mp.dps = 50; random.seed(2026)
def moms(w, x, N): return [mp.fsum(a*mp.expjpi(-2*q*b) for a, b in zip(w, x)) for q in range(N+1)]
def delta(c, N):
    d = [mp.mpc(1)]
    for k in range(1, N+1): d.append(-mp.mpf(2)/k*mp.fsum(q*c[q]*d[k-q] for q in range(1, k+1)))
    return d
def minim(d, K):
    n = len(K); m = max(K); A = mp.matrix(n, m); b = mp.matrix(n, 1)
    for r, k in enumerate(K):
        b[r] = -d[k]
        for i in range(1, k+1): A[r, i-1] = d[k-i]
    return [mp.mpc(1)]+list(A.H*mp.lu_solve(A*A.H, b))
n2 = lambda v: mp.fsum(abs(t)**2 for t in v)
val = lambda f, x: mp.fsum(a*mp.expjpi(2*i*x) for i, a in enumerate(f))
def E(M, n): return [t.real for t in delta([-mp.mpf(M)]*(n+1), n)]
def gram(d, S):
    S = sorted(S)
    if not S: return mp.mpf(1)
    G = mp.matrix(len(S))
    for a, s in enumerate(S):
        for b, t in enumerate(S): G[a, b] = mp.fsum(d[s-i]*mp.conj(d[t-i]) for i in range(min(s, t)+1))
    return mp.det(G).real
def rmu(J=5, sc=1): J = random.randint(1, J); return [mp.mpf(random.expovariate(1))*sc*mp.mpf(10)**random.uniform(-1, .5) for _ in range(J)], [mp.mpf(random.random()) for _ in range(J)]
bad = 0; e = [mp.mpf(0)]*8
# Lemma 2.2(b)-(d), Theorem 2(a),(b), Lemma 2.3(c), Theorem 3(c), formula (8.1)
for _ in range(60):
    w, x = rmu(); M = mp.fsum(w); K = sorted(random.sample(range(1, 12), random.randint(1, 4))); N = K[-1]; d = delta(moms(w, x, N+16), N+16); v = minim(d, K); c = n2(v)
    e[0] = max(e[0], abs(c-gram(d, K)/gram(d, [k-1 for k in K]))/c); bad += mp.fsum(mp.log(n2(minim(d, [k+i for k in K]))) for i in range(12)) > 2*M*len(K); D = gram(d, K); bad += not (1 <= D*(1+mp.mpf(10)**-30) and D <= mp.e**(2*M*len(K)))
    n = random.randint(1, 6); b = delta([-t for t in moms(w, x, n)], n); e[1] = max(e[1], abs(n2(minim(d, list(range(1, n+1))))-n2(b))/n2(b)); bad += any(abs(s) > t*(1+mp.mpf(10)**-30) for s, t in zip(b, E(M, n))); bad += n2(minim(d, [2])) > 1+4*M*M
    nu = [mp.mpf(random.gauss(0, 1)) for _ in w]; h = mp.mpf(10)**-16; F = lambda s: n2(minim(delta(moms([p+s*q for p, q in zip(w, nu)], x, N), N), K)); r = 2*(mp.fsum(p*abs(val(v, t))**2 for p, t in zip(nu, x))-mp.fsum(nu)*c); e[2] = max(e[2], abs((F(h)-F(-h))/(2*h)-r)/(1+abs(r)))
    r = [mp.fsum(v[q+i]*mp.conj(v[q]) for q in range(N+1-i)) for i in range(N+1)]; L = mp.fsum(p*2*mp.fsum(i*(r[i]*mp.expjpi(2*i*t)).real for i in range(1, N+1)) for p, t in zip(w, x)); R = mp.fsum(q*abs(t)**2 for q, t in enumerate(v)); e[3] = max(e[3], abs(L-R)/(1+R))
    k = random.randint(1, 9); G = n2(d[:k]); u = [mp.mpc(1)]+[-d[k]/G*mp.conj(d[k-i]) for i in range(1, k+1)]; z = minim(d, [k]); e[4] = max(e[4], max(abs(a-b) for a, b in zip(u, z))/mp.sqrt(n2(z)))
print('Lemma 2.2(c) %s; Theorem 2(a) %s; Lemma 2.3(c) %s; (1.4) %s; (8.1) %s; violations of Lemma 2.2(b),(d), Theorem 2(a),(b): %d' % (*[mp.nstr(t, 2) for t in e[:5]], bad))
# Theorem 4 as printed, with random clusters, W and J; Lemmas 6.1 and 6.2; (G3)
bad = [0]*4; worst = -mp.inf
for _ in range(150):
    eta = random.choice([mp.mpf('.3'), mp.mpf('.5'), mp.mpf('.6'), mp.mpf('.7')]); R = next(r for r in range(1, 99) if eta**r < 1-eta); W = sorted({0}|set(random.sample(range(1, 5), random.randint(0, 2)))); Ks = []; prev = 0
    for _ in range(random.randint(1, 5)):
        x0 = max(1, int(mp.ceil(prev/eta)))+random.randint(0, 2); T = set(random.sample(W, random.randint(1, len(W)))) if random.random() < .7 else set(random.sample(range(0, 6), random.randint(1, 4))); T = {t-min(T) for t in T}; Kj = sorted(x0+t for t in T)
        if Kj[-1] > 46: break
        Ks.append(Kj); prev = Kj[-1]
    w, x = rmu(4, .6); M = mp.fsum(w); A = sorted(set().union(*Ks)); d = delta(moms(w, x, 52), 52); c = mp.sqrt(n2(minim(d, A))); J = [K for K in Ks if not set(k-K[0] for k in K) <= set(W)]; B = mp.e**(R*len(W)*M)
    for K in J: B *= mp.mpf(2)**(K[-1]-K[0])*mp.e**(3*M)
    bad[0] += c > B; worst = max(worst, mp.log(c)/mp.log(B)) if B > 1 else worst
    L = Ks[-1]; A0 = sorted(set().union(*Ks[:-1])) if len(Ks) > 1 else []; c0 = n2(minim(d, A0)) if A0 else mp.mpf(1); x0 = L[0]; T = [l-x0 for l in L]; g = x0-(A0[-1] if A0 else 0)-1; bad[1] += c*c > c0*gram(d, [x0+t for t in T])/gram(d, [g+t for t in T])*(1+mp.mpf(10)**-25); bad[2] += c > mp.mpf(2)**(L[-1]-x0)*mp.e**(3*M)*mp.sqrt(c0)
    y1, y2 = sorted(random.sample(range(0, 20), 2)); f = lambda y: gram(d, [y+t for t in W])/gram(d, [y+t for t in W[:-1]]); bad[3] += f(y1) > f(y2)*(1+mp.mpf(10)**-25)
print('Theorem 4: violations %d of 150 (largest log cost/log bound %s); Lemma 6.1: %d; Lemma 6.2: %d; (G3): %d' % (bad[0], mp.nstr(worst, 4), *bad[1:]))
# Corollary 1.2 through Lemma 3.1: |h^(N)| for the extremal h is not needed; Lemma 3.1 with random h, F = union of two arcs
import numpy as np
rng = np.random.default_rng(1); q = 0; G = 2**13
for _ in range(300):
    N = int(rng.integers(0, 9)); t = np.arange(G)/G; F = ((t-rng.random()) % 1 < rng.uniform(.3, .6)) | ((t-rng.random()) % 1 < .2); nu = F.mean(); z = np.exp(2j*np.pi*t); h = np.polynomial.polynomial.polyval(z, (rng.normal(size=14)+1j*rng.normal(size=14))*(rng.random(14) < .6)); h = h*np.exp(-rng.uniform(0, 4)*np.convolve(F, np.ones(1), 'same')*0); h /= np.sqrt((abs(h)**2).mean()); rho = np.sqrt((abs(h)**2*F).mean()); l = np.log(1/rho)
    if not 0 < rho < 1: continue
    hh = np.fft.fft(h)/G; K = [k for k in range(1, N+1) if abs(hh[N-k]) > 1e-12]; mu = np.fft.fft(l*(1-F))/G; d = np.zeros(N+1, complex); d[0] = 1
    for k in range(1, N+1): d[k] = -2/k*sum(a*mu[a]*d[k-a] for a in range(1, k+1))
    if K: A = np.array([[d[k-i] if i <= k else 0 for i in range(1, N+1)] for k in K]); v = -np.linalg.pinv(A)@d[K]; c = np.sqrt(1+(abs(v)**2).sum())
    else: c = 1
    q = max(q, abs(hh[N])/(np.sqrt(2)*rho**nu*c))
print('Lemma 3.1: largest |h^(N)|/(sqrt2 rho^nu cost) in 300 random cases: %.4f' % q)
# Theorem 5: cost = D(q) form (7.2), flow (7.3) and the condition, for random K; the last inequality of the theorem
def lagp(k, a): return [mp.fsum((-1)**m*mp.binomial(k, m)/mp.factorial(m)*mp.binomial(m, r)*a**(m-r) for m in range(r, k+1)) for r in range(k+1)]      # L_k(a+u) in powers of u
ip = lambda f, g: mp.fsum(p*s*mp.factorial(i+j) for i, p in enumerate(f) for j, s in enumerate(g))
def ortho(K, a):                                                                                   # coefficients of q_i in L_0, L_k1, ...; values q_i(a)
    P = [lagp(k, a) for k in K]; Q = []; 
    for i in range(len(K)):
        c = [mp.mpf(j == i) for j in range(len(K))]
        for _ in range(2):
            for q0 in Q:
                f = [mp.fsum(c[j]*(P[j][r] if r < len(P[j]) else 0) for j in range(i+1)) for r in range(K[i]+1)]; g = [mp.fsum(q0[j]*(P[j][r] if r < len(P[j]) else 0) for j in range(i+1)) for r in range(K[i]+1)]; s = ip(f, g); c = [a1-s*b1 for a1, b1 in zip(c, q0)]
        f = [mp.fsum(c[j]*(P[j][r] if r < len(P[j]) else 0) for j in range(i+1)) for r in range(K[i]+1)]; n = mp.sqrt(ip(f, f)); Q.append([t/n for t in c])
    return Q, [mp.fsum(q0[j]*P[j][0] for j in range(len(K))) for q0 in Q]
e5 = e6 = 0; mx = 0
for _ in range(25):
    K = [0]+sorted(random.sample(range(1, 11), random.randint(1, 4))); a = mp.mpf(random.uniform(.05, 12)); h = mp.mpf(10)**-15; Q, qa = ortho(K, a); Qp = ortho(K, a+h)[0]; Qm = ortho(K, a-h)[0]; al = [q0[0] for q0 in Q]; c = n2(minim(delta([a/2]*(K[-1]+1), K[-1]), K[1:])); e5 = max(e5, abs(c-mp.fsum(t*t for t in al))/c)
    for i in range(len(K)): r = (qa[i]**2-1)*al[i]/2+qa[i]*mp.fsum(qa[l]*al[l] for l in range(i)); e6 = max(e6, abs((Qp[i][0]-Qm[i][0])/(2*h)-r)/(1+abs(r)))
    mx = max(mx, max(abs(t) for t in qa)); 
print('Theorem 5: (7.2) %s, (7.3) %s, largest |q_i(a)| in 25 random cases %s' % (mp.nstr(e5, 2), mp.nstr(e6, 2), mp.nstr(mx, 12)))
