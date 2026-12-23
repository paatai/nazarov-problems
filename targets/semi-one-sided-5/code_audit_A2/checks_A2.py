# Curated by Paata Ivanisvili
# Numerical checks of constructor_A2.md with own code (mpmath, 40 digits): Proposition 5 (a), (b); Corollary 5.1 (e_i(1) = q_i(a), Laguerre form); the relation d/dM log dist(C_{k_i}, span)^2 = 2(1-G_ii);
# monotonicity in Proposition 6; the counterexamples 1-4 of Section 5; formula  int |v|^2 dmubar = c + c'/2.
import mpmath as mp, random
mp.mp.dps = 40; random.seed(5)
def moms(w, x, N): return [sum(a*mp.expjpi(-2*q*b) for a, b in zip(w, x)) for q in range(N+1)]
def delta(c, M, N):
    d = [mp.mpc(1)]
    for k in range(1, N+1): d.append(-2*M*sum(q*c[q]*d[k-q] for q in range(1, k+1))/k)
    return d
def GS(d, K):
    E = []; R = []
    for k in K:
        v = [mp.conj(d[k-i]) if i <= k else mp.mpc(0) for i in range(K[-1]+1)]
        for _ in range(2):
            for e in E: s = sum(a*mp.conj(b) for a, b in zip(v, e)); v = [a-s*b for a, b in zip(v, e)]
        n = mp.sqrt(sum(abs(a)**2 for a in v)); R.append(n*n); E.append([a/n for a in v])
    return E, R
val = lambda f, x: sum(a*mp.expjpi(2*i*x) for i, a in enumerate(f))
def alph(w, x, M, K):
    N = K[-1]; d = delta(moms(w, x, N), M, N); f = [mp.mpc(1)]                       # f = 1/delta
    for k in range(1, N+1): f.append(-sum(d[j]*f[k-j] for j in range(1, k+1)))
    E, R = GS(d, K); al = [sum(a*mp.conj(b) for a, b in zip(f, e)) for e in E]; V = [[val(e, t) for t in x] for e in E]
    G = [[sum(a*mp.conj(V[i][j])*V[m][j] for j, a in enumerate(w)) for m in range(len(K))] for i in range(len(K))]; return al, G, E, R, d
def cost2(d, K):                                                                   # from the constraints: v_0 = 1, sum d_{k-i} v_i = 0
    n = len(K); m = K[-1]; A = mp.matrix(n, m); b = mp.matrix(n, 1)
    for r, k in enumerate(K):
        b[r] = -d[k]
        for i in range(1, k+1): A[r, i-1] = d[k-i]
    w = A.H*mp.lu_solve(A*A.H, b); return 1+sum(abs(t)**2 for t in w), [mp.mpc(1)]+list(w)
e1 = e2 = e3 = e4 = 0
for _ in range(40):
    J = random.randint(1, 4); w = [mp.mpf(random.expovariate(1)) for _ in range(J)]; s = sum(w); w = [a/s for a in w]; x = [mp.mpf(random.random()) for _ in range(J)]; n = random.randint(1, 4); K = [0]+sorted(random.sample(range(1, 11), n)); M = mp.mpf(random.uniform(.05, 6)); h = mp.mpf(10)**-13
    al, G, E, R, d = alph(w, x, M, K); ap = alph(w, x, M+h, K); am = alph(w, x, M-h, K)
    for j in range(1, n+1): e1 = max(e1, abs(cost2(d, K[1:j+1])[0]-sum(abs(a)**2 for a in al[:j+1]))/sum(abs(a)**2 for a in al[:j+1]))
    for i in range(n+1): r = (G[i][i]-1)*al[i]+2*sum(G[i][m]*al[m] for m in range(i)); e2 = max(e2, abs((ap[0][i]-am[0][i])/(2*h)-r)/(1+abs(r))); e4 = max(e4, abs((mp.log(ap[3][i])-mp.log(am[3][i]))/(2*h)-2*(1-G[i][i].real)))
    c, v = cost2(d, K[1:]); cp = (cost2(ap[4], K[1:])[0]-cost2(am[4], K[1:])[0])/(2*h); e3 = max(e3, abs(sum(a*abs(val(v, t))**2 for a, t in zip(w, x))-c-cp/2)/c)
print('Prop. 5(a) rel. error %s; 5(b) %s; (log dist^2)\' = 2(1-G_ii): %s; int|v|^2 dmubar = c + c\'/2: %s' % tuple(mp.nstr(t, 3) for t in (e1, e2, e4, e3)))
# Laguerre form: |q_i(a)| from Gram-Schmidt of L_k in L^2([a,oo), e^{-(s-a)}) with exact Gram matrix int_0^oo e^{-u} L_j(a+u) L_k(a+u) du
def lagpoly(k, a):                                                                 # coefficients in u of L_k(a+u)
    c = [mp.mpf(0)]*(k+1)
    for m in range(k+1):
        t = (-1)**m*mp.binomial(k, m)/mp.factorial(m)
        for r in range(m+1): c[r] += t*mp.binomial(m, r)*a**(m-r)
    return c
def ip(f, g): return sum(a*b*mp.factorial(i+j) for i, a in enumerate(f) for j, b in enumerate(g))
err = 0; mx = 0
for _ in range(40):
    n = random.randint(1, 5); K = [0]+sorted(random.sample(range(1, 13), n)); M = mp.mpf(random.uniform(.05, 8)); a = 2*M; E, R = GS(delta([mp.mpf(1)]*(K[-1]+1), M, K[-1]), K); Q = []
    for k in K:
        f = lagpoly(k, a)
        for _ in range(2):
            for g in Q: s = ip(f, g); f = [(f[i] if i < len(f) else 0)-(s*g[i] if i < len(g) else 0) for i in range(max(len(f), len(g)))]
        nn = mp.sqrt(ip(f, f)); Q.append([t/nn for t in f])
    for e, g in zip(E, Q): err = max(err, abs(abs(sum(e))-abs(g[0]))); mx = max(mx, abs(g[0]))
print('Cor. 5.1: | |e_i(1)| - |q_i(a)| | <= %s; largest |q_i(a)| in 40 random cases %s' % (mp.nstr(err, 3), mp.nstr(mx, 8)))
E_ = lambda M, n: delta([mp.mpf(1)]*(n+1), -M, n)
w = [mp.mpf(t) for t in ('0.167', '0.673', '0.16')]; x = [mp.mpf(t) for t in ('0.3556', '0.9791', '0.5985')]; al, G, E, R, d = alph(w, x, mp.mpf('11.934'), [0, 6]); c, v = cost2(d, [6]); print('Sect. 5, 1: int|v|^2 =', mp.nstr(sum(a*abs(val(v, t))**2 for a, t in zip(w, x)), 8), ' Psi_1 =', mp.nstr((1+mp.sqrt(c-1))**2, 8), '; 2: int|e_1|^2 =', mp.nstr(G[1][1].real, 7), '; 4: int|delta_{<6}|^2/|delta_{<6}|^2 =', mp.nstr(sum(a*abs(val(d[:6], t))**2 for a, t in zip(w, x))/sum(abs(t)**2 for t in d[:6]), 6))
w = [mp.mpf(t) for t in ('0.3513', '0.2839', '0.0185', '0.0429', '0.0106', '0.2929')]; s = sum(w); w = [t/s for t in w]; x = [mp.mpf(t) for t in ('0.62066', '0.95487', '0.96006', '0.96457', '0.75003', '0.2908')]; M = mp.mpf('1.0275'); d = delta(moms(w, x, 12), M, 12); c, v = cost2(d, [3, 6, 9, 12]); print('Sect. 5, 3: max|v|/Lambda =', mp.nstr(max(abs(val(v, mp.mpf(j)/2000)) for j in range(2000))/sum(E_(M, 4)), 6), ' int|v|^2/Lambda^2 =', mp.nstr(sum(a*abs(val(v, t))**2 for a, t in zip(w, x))/sum(E_(M, 4))**2, 6))
