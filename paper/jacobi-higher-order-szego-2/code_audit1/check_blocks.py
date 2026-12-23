# Curated by Paata Ivanisvili
# Audit 1, numerical checks for Sections 8 and 9 (evidence only): Lemma 8.1, (8.6)-(8.9), (8.5), Proposition 8.4, Theorem 3 on slow alternating data, Lemma 9.1, (9.2).
import numpy as np, os
from numpy.polynomial import polynomial as Po
rng = np.random.default_rng(4)
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_line.py')).read().split("def energy")[0]; ns = {}; exec(src, ns); HA, phi_c = ns['HA'], ns['phi_c']
sym = lambda m, s: (lambda a: (a+a.T)/2*s)(rng.normal(size=(m, m))); fro = lambda a: np.sum(abs(a)**2); an = lambda a, b: a@b+b@a; co = lambda a, b: a@b-b@a; mp = np.linalg.matrix_power
def F(A, B):
    m = len(A[0]); n = len(A); G = np.zeros((n*m, n*m)); G0 = np.zeros_like(G)
    for i in range(n):
        G[i*m:(i+1)*m, i*m:(i+1)*m] = B[i]
        if i+1 < n: s, t = slice(i*m, (i+1)*m), slice((i+1)*m, (i+2)*m); G[s, t] = A[i]; G[t, s] = A[i].T; G0[s, t] = G0[t, s] = np.eye(m)
    f = lambda M: mp(M, 6)/6-mp(M, 4)/2-M@M; return np.trace(f(G)-f(G0))-4*sum(np.log(np.linalg.det(a)) for a in A)
def forms(A, B):
    n = len(A); I = np.eye(len(A[0])); r = range(3, n-3); h = [an(A[i], A[i+1])/2-I for i in range(n-1)]; k = [None]+[2*I-A[i-1]@A[i-1]-A[i]@A[i]-B[i]@B[i] for i in range(1, n)]
    mu = [(-1)**(i+1)*(B[i]@A[i]+A[i]@B[i+1]) for i in range(n-1)]; g = [A[i]@A[i+1]-I for i in range(n-1)]
    X, Y, Z = {i: k[i]-h[i]-h[i-2] for i in r}, {i: h[i]-h[i-2] for i in r}, {i: mu[i+1].T-mu[i] for i in r}; S = {i: mp(A[i-1]-A[i], 2)+B[i]@B[i] for i in r}
    M2 = sum(fro(X[i])+fro(Y[i])+fro(Z[i]) for i in r); S3 = sum(np.trace(mp(S[i], 3)) for i in r)
    c = sum(-np.trace(mp(k[i], 3))/6-np.trace(k[i]@(mu[i]@mu[i].T+mu[i-1].T@mu[i-1]+g[i]@g[i].T+g[i-2].T@g[i-2]))/2-np.trace(mu[i]@mu[i+1]@g[i].T)-2/3*np.trace(mp(g[i], 3)) for i in r)
    th = sum(-2*np.log(np.linalg.det(I+g[i]))+2*np.trace(g[i])-np.trace(mp(g[i], 2))+2/3*np.trace(mp(g[i], 3)) for i in r); return h, k, mu, g, X, Y, Z, S, r, M2, S3, c, th
for m in (1, 2, 3):
    A = [np.eye(m) for _ in range(17)]; B = [np.zeros((m, m)) for _ in range(17)]
    for i in range(6, 11): A[i] = np.eye(m)+sym(m, 0.08); B[i] = sym(m, 0.08)
    h, k, mu, g, X, Y, Z, S, r, M2, S3, c, th = forms(A, B); E = [a-np.eye(m) for a in A]; Ep = lambda i: E[i]+E[i-1]; Eo = lambda i: E[i+1]-E[i-1]; Bp = lambda i: B[i]+B[i+1]; e = 0
    for i in r:
        Q = mp(E[i-1], 2)+mp(E[i], 2)+mp(B[i], 2)+an(E[i], E[i+1])/2+an(E[i-2], E[i-1])/2
        e = max(e, abs(-X[i]-(4*Ep(i)+Eo(i)-Eo(i-1)+Q)).max(), abs(Y[i]-(Eo(i)+Eo(i-1)+an(Eo(i-1), E[i+1])/2+an(E[i-2], Eo(i))/2)).max(), abs(mu[i]-(-1)**(i+1)*(Bp(i)+co(B[i], E[i])+E[i]@Bp(i))).max(),
                abs(Bp(i)+Bp(i+1)-((-1)**i*Z[i]-co(B[i], Ep(i+1))+co(Bp(i), E[i+1])-Bp(i+1)@E[i+1]-E[i]@Bp(i))).max(), abs((mu[i]-mu[i].T)/2-(-1)**(i+1)*(co(B[i], E[i])+co(E[i], Bp(i))/2)).max(), abs(k[i]+S[i]+2*h[i-1]).max())
    print('m=%d Lemma 8.1: F = %.12f, M2/2+sum c+sum theta = %.12f; relations (8.6)-(8.9), asym(mu), k_i+S_i=-2h_{i-1}: error %.0e' % (m, F(A, B), M2/2+c+th, e))
for eps, L in ((0.1, 40), (0.05, 160), (0.025, 640)):      # E_i, B_i ~ (-1)^i eps*phi(i/L)*(fixed matrices), second order part of E chosen such that X, Y are small
    P, Q = sym(2, 1), sym(2, 1); n = 6*L; f = np.exp(-((np.arange(n)-n/2)/L)**2); E0 = [(-1)**i*eps*f[i]*P for i in range(n)]; B = [(-1)**i*eps*f[i]*Q for i in range(n)]; E = list(E0)
    for i in range(2, n-2): E[i] = E0[i]-(2*mp(E0[i], 2)+mp(B[i], 2)+an(E0[i], E0[i+1])/2+an(E0[i-2], E0[i-1])/2)/8
    A = [np.eye(2)+e for e in E]; h, k, mu, g, X, Y, Z, S, r, M2, S3, c, th = forms(A, B); q = {i: B[i]+2j*(-1)**(i+1)*E[i] for i in r}; N = {i: h[i]-h[i-1]+1j*(mu[i]+mu[i].T)/2 for i in r}
    main = M2/2+sum(np.trace(mp(q[i]@q[i].conj().T, 3)).real for i in r)/16+0.75*sum(fro(N[i]@q[i]) for i in r); M = M2+S3
    print('Prop. 8.4, eps=%.3f: F/M = %.4f, (F - asymptotic form)/M = %.1e, M2/M = %.3f' % (eps, (M2/2+c+th)/M, (M2/2+c+th-main)/M, M2/M))
def cheb(m):
    T0, T1, U0, U1 = [2.0], [0, 1.0], [0.0], [1.0]
    for _ in range(m-1): T0, T1 = T1, Po.polysub(Po.polymul([0, 1.0], T1), T0); U0, U1 = U1, Po.polysub(Po.polymul([0, 1.0], U1), U0)
    return np.array(T1), np.array(U1)
for m in (1, 2, 3):
    Tm, Um = cheb(m); A0 = m*Po.polymul(Po.polypow(Tm, 4), Po.polypow(Um, 2)); Phi, c = phi_c(A0); comp = np.array([0.0])
    for k, a in enumerate([0, 0, -1.0, 0, -0.5, 0, 1/6]): comp = Po.polyadd(comp, a*Po.polypow(Tm, k))
    d = Po.polysub(Phi, comp); N = 4*m; p = 1+0.12*rng.normal(size=N+1); q = 0.12*rng.normal(size=N); nb = 16; n = nb*m; off = 6*m; Q = np.zeros(n); P = np.ones(n+1); Q[off:off+N] = q; P[off:off+N+1] = p
    J = np.diag(Q)+np.diag(P[1:n], 1)+np.diag(P[1:n], -1); TJ = np.zeros((n, n))
    for a in Tm[::-1]: TJ = TJ@J+a*np.eye(n)
    At = [TJ[i*m:(i+1)*m, (i+1)*m:(i+2)*m] for i in range(nb-1)]; Bt = [TJ[i*m:(i+1)*m, i*m:(i+1)*m] for i in range(nb)]; At[0] = At[-1] = np.eye(m); Bt[0] = Bt[-1] = np.zeros((m, m)); O = np.eye(m); A, B, s = [], [], 0
    for i in range(nb-1):
        w, V = np.linalg.eigh(At[i]@At[i].T); O1 = ((V/np.sqrt(w))@V.T@At[i]).T@O; Ai = O.T@At[i]@O1; s = max(s, abs(Ai-Ai.T).max()); A.append(Ai); B.append(O.T@Bt[i]@O); O = O1
    A.append(np.eye(m)); B.append(np.zeros((m, m)))
    print('m=%d Lemma 9.1: c = %.10f, Phi - Phi_4(T_m) up to a constant %.0e;  (9.2): H_{A_0}(x) = %.10f, F(G) = %.10f, asymmetry of A_i %.0e' % (m, c, np.max(np.abs(np.append(d[1:], 0))), HA(p, q, A0), F(A, B), s))
