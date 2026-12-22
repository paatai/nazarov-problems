# Numerical tests (evidence only) for blind_reconstruction_A.md, Theorem A.
# 1. exact identity F = M/2 + C_3 + sum theta_i, |theta_i| <= |g_i|^4   (Lemma 1, Lemma 2)
# 2. leading cubic form: C_3 against (1/16) tr(qq*)^3 + (3/4)|Nq|^2      (Lemma 5)
# 3. ratio F/(M+Sigma) for slowly modulated sequences (2.-6. of the output)
import numpy as np
rng = np.random.default_rng(5)
fro2 = lambda a: float(np.sum(np.abs(a)**2))
sym = lambda a: (a + a.T)/2

def Fdirect(A, B, m):
    # A[i], B[i], i = 0..n-1 (free outside); padding of 4 blocks on each side
    n = len(A); L = n + 8
    G = np.zeros((L*m, L*m)); G0 = np.zeros_like(G)
    for i in range(L):
        a = A[i-4] if 4 <= i < n+4 else np.eye(m); b = B[i-4] if 4 <= i < n+4 else np.zeros((m, m))
        G[i*m:(i+1)*m, i*m:(i+1)*m] = b
        if i+1 < L:
            G[i*m:(i+1)*m, (i+1)*m:(i+2)*m] = a; G[(i+1)*m:(i+2)*m, i*m:(i+1)*m] = a.T
            G0[i*m:(i+1)*m, (i+1)*m:(i+2)*m] = np.eye(m); G0[(i+1)*m:(i+2)*m, i*m:(i+1)*m] = np.eye(m)
    def Phi(X):
        X2 = X@X; return X2@X2@X2/6 - X2@X2/2 - X2
    return np.trace(Phi(G) - Phi(G0)) - 4*sum(np.linalg.slogdet(a)[1] for a in A)

def pieces(A, B, m):
    n = len(A); I = np.eye(m); O = np.zeros((m, m)); pad = 6
    a = [I]*pad + list(A) + [I]*pad; b = [O]*pad + list(B) + [O]*pad; N = len(a)
    r = range(3, N-3)
    h = {i: sym(a[i]@a[i+1]) - I for i in range(N-1)}; g = {i: a[i]@a[i+1] - I for i in range(N-1)}
    k = {i: 2*I - a[i-1]@a[i-1] - a[i]@a[i] - b[i]@b[i] for i in range(1, N)}
    mu = {i: (-1)**(i+1)*(b[i]@a[i] + a[i]@b[i+1]) for i in range(N-1)}
    X = {i: k[i]-h[i]-h[i-2] for i in r}; Y = {i: h[i]-h[i-2] for i in r}; Z = {i: mu[i+1].T-mu[i] for i in r}
    S = {i: (a[i-1]-a[i])@(a[i-1]-a[i]) + b[i]@b[i] for i in r}
    M = sum(fro2(X[i])+fro2(Y[i])+fro2(Z[i]) for i in r); Sig = sum(np.trace(S[i]@S[i]@S[i]) for i in r)
    C3 = 0.; th = 0.; g4 = 0.; lead = 0.
    for i in r:
        C3 += -np.trace(k[i]@k[i]@k[i])/6 - .5*np.trace(k[i]@(mu[i]@mu[i].T + mu[i-1].T@mu[i-1] + g[i]@g[i].T + g[i-2].T@g[i-2])) \
              - np.trace(mu[i]@mu[i+1]@g[i].T) - 2/3*np.trace(g[i]@g[i]@g[i])
        t = -2*np.linalg.slogdet(I+g[i])[1] + 2*np.trace(g[i]) - np.trace(g[i]@g[i]) + 2/3*np.trace(g[i]@g[i]@g[i])
        th += t; g4 += fro2(g[i])**2
        E = a[i]-I; q = b[i] + 2j*(-1)**(i+1)*E; W = (h[i]-h[i-1]) + 1j*sym(mu[i]); Hq = q@q.conj().T
        lead += np.trace(Hq@Hq@Hq).real/16 + .75*fro2(W@q)
    return M, Sig, C3, th, g4, lead

print('1. identity, random finite perturbations')
for m in (1, 2, 3):
    for eta in (.02, .1):
        n = 9; A = [np.eye(m)+eta*sym(rng.normal(size=(m, m))) for _ in range(n)]; B = [eta*sym(rng.normal(size=(m, m))) for _ in range(n)]
        F = Fdirect(A, B, m); M, Sig, C3, th, g4, lead = pieces(A, B, m)
        print('  m=%d eta=%.2f F=%.10f  F-(M/2+C3+theta)=%.1e  |theta|/sum|g|^4=%.3f' % (m, eta, F, F-(M/2+C3+th), abs(th)/g4))

def slow(m, Len, amp, comm=False, comp=True):
    # A_i = I+alpha+(-1)^i delta, B_i = (-1)^i beta, bump profiles; alpha compensates X to leading order
    d1, d2, b1, b2 = [sym(rng.normal(size=(m, m))) for _ in range(4)]
    if comm: d1, d2, b1, b2 = [np.diag(np.diag(x)) for x in (d1, d2, b1, b2)]
    n = 4*Len; A = []; B = []
    f = lambda t: np.exp(-t*t)
    for i in range(n):
        t = (i-n/2)/Len*2.2
        dl = amp*(d1*f(t) + d2*f(t-.5)*np.sin(t)); be = amp*(b1*f(t+.3) + b2*f(t)*np.cos(2*t))
        al = -(be@be)/8 if comp else 0*dl      # X_i = -8 alpha - beta^2 + (order 3)
        A.append(np.eye(m)+al+(-1)**i*dl); B.append((-1)**i*be)
    return A, B
print('2./3. slow sequences: amplitude eta, length 1/eta: all terms of order 6 are comparable')
for m in (1, 2, 3):
    for amp in (.1, .05, .025, .0125):
        A, B = slow(m, int(round(1.5/amp)), amp); F = Fdirect(A, B, m); M, Sig, C3, th, g4, lead = pieces(A, B, m)
        print('  m=%d eta=%.4f F=%.4e  M/2=%.4e  C3=%.4e  lead=%.4e  (C3-lead)/(M+Sig)=%+.4f  F/(M+Sig)=%.4f' % (m, amp, F, M/2, C3, lead, (C3-lead)/(M+Sig), F/(M+Sig)))
print('4. long slow sequences (length c/eta, c large): the cubic part dominates; amplitudes do not commute')
for m in (2, 3):
    for amp, c in ((.1, 3), (.05, 3), (.025, 3), (.0125, 3), (.1, 12), (.05, 12), (.025, 12), (.0125, 12)):
        A, B = slow(m, int(round(c/amp)), amp); F = Fdirect(A, B, m) if m*4*c/amp < 1500 else float('nan'); M, Sig, C3, th, g4, lead = pieces(A, B, m)
        if F != F: F = M/2+C3+th
        com = max(np.abs(a@b-b@a).max() for a, b in zip(A, B))/amp**2
        print('  m=%d eta=%.3f c=%d  Sig/(M+Sig)=%.3f  |[A,B]|/eta^2=%.2f  C3/lead=%.4f  F/(M+Sig)=%.4f' % (m, amp, c, Sig/(M+Sig), com, C3/lead, F/(M+Sig)))
print('5. smallest ratio F/(M+Sig) over 3000 random profiles (amplitude at most 0.05, length c/0.05, c between 0.5 and 12, m = 1,2,3)')
worst = {1: 9, 2: 9, 3: 9}; big = {1: 0, 2: 0, 3: 0}
for t in range(3000):
    m = 1+t % 3; c = np.exp(rng.uniform(np.log(.5), np.log(12))); A, B = slow(m, max(3, int(round(c/.05))), .05*rng.uniform(.2, 1))
    M, Sig, C3, th, g4, lead = pieces(A, B, m); x = (M/2+C3+th)/(M+Sig); worst[m] = min(worst[m], x); big[m] = max(big[m], x)
print('  min', {m: round(float(x), 4) for m, x in worst.items()}, ' max', {m: round(float(x), 4) for m, x in big.items()}, ' (limit value of the lower constant: 1/16 = 0.0625)')
print('6. one fixed profile, m = 2, amplitude eta and length 3/eta, eta -> 0')
for amp in (.1, .05, .025, .0125, .00625):
    rng = np.random.default_rng(11); A, B = slow(2, int(round(3/amp)), amp); M, Sig, C3, th, g4, lead = pieces(A, B, 2)
    print('  eta=%.5f  C3/lead=%.5f  |C3-lead|/(M+Sig)=%.5f  theta/(M+Sig)=%.1e  F/(M+Sig)=%.4f' % (amp, C3/lead, abs(C3-lead)/(M+Sig), th/(M+Sig), (M/2+C3+th)/(M+Sig)))
