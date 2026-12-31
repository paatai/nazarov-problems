# Curated by Paata Ivanisvili
# Paper audit 1 of heat-smoothing-reversible-chains: tests on random finite reversible chains, each with a control (evidence only).
import numpy as np, itertools, math
from fractions import Fraction as Fr
rng = np.random.default_rng(11)
def chain(n, dens=.7):
    pi = np.exp(rng.normal(0, 1, n)); w = np.exp(rng.normal(0, 1.5, (n, n)))*(rng.random((n, n)) < dens); w = np.triu(w, 1)
    for i in range(n-1): w[i, i+1] += .1*np.exp(rng.normal(0, 1))
    return pi, w+w.T
def gen(pi, w): return (np.diag(w.sum(1))-w)/pi[:, None]
def spec(pi, w):
    s = np.sqrt(pi); lam, U = np.linalg.eigh(s[:, None]*gen(pi, w)/s[None, :]); return lam, U/s[:, None]          # columns: eigenfunctions, orthonormal in L^2(pi)
pw = lambda f, p: np.abs(f)**(p-2)*f if p >= 2 else np.where(f == 0, 0, np.abs(np.where(f == 0, 1, f))**(p-2)*f)
nr = lambda f, pi, p: (pi @ np.abs(f)**p)**(1/p)
I = lambda f, pi, G, p: ((pi*np.conj(pw(f, p))) @ (G @ f)).real/(pi @ np.abs(f)**p)
# 1. Proposition 7.6 with exact rational numbers
ok = 0
for t in range(6):
    n = 3; pi = [Fr(int(rng.integers(1, 4)), int(rng.integers(1, 3))) for _ in range(n)]; w = {}
    for a, b in itertools.combinations(range(n), 2): w[a, b] = w[b, a] = Fr(int(rng.integers(0, 4)), int(rng.integers(1, 3)))
    k = math.lcm(*[q.denominator for q in pi]); r0 = {e: w[e]/(pi[e[0]]*pi[e[1]]) for e in w}; l = math.lcm(*[q.denominator for q in r0.values()])
    m = [int(k*q) for q in pi]; Y = [x for x in range(n) for _ in range(m[x])]; F = [Fr(int(rng.integers(-5, 6))) for _ in range(n)]; f = [F[x] for x in Y]; Nf = [Fr(0)]*len(Y)
    for i, j in itertools.combinations(range(len(Y)), 2):
        if Y[i] != Y[j]:
            r = int(l*r0[Y[i], Y[j]])
            g = f[:]; g[i], g[j] = f[j], f[i]                     # the transposition acts on f
            for y in (i, j): Nf[y] += Fr(r, 2)*(f[y]-g[y])
    NX = [sum((w[x, z]*(F[x]-F[z]) for z in range(n) if z != x), Fr(0))/pi[x] for x in range(n)]
    ok += all(Nf[y] == Fr(k*l, 2)*NX[Y[y]] for y in range(len(Y)))
print('1. Prop. 7.6, exact: N f = (kl/2) N_X f_X in', ok, 'of 6 random rational chains')
# 2. Lemma 4.2: the angle theta_p; control: a larger angle
for p in (2.5, 3, 4, 8):
    th = np.arccos(1-2/p); mx = 0; ct = 0
    for t in range(1500):
        n = int(rng.integers(2, 5)); pi, w = chain(n); lam, U = spec(pi, w); f = rng.normal(size=n)+1j*rng.normal(size=n)
        if t % 2: f = f*np.exp(rng.normal(0, 2, n))
        c = U.T @ (pi*f); s = np.exp(rng.normal(-3, 2))/lam[-1]
        for a, tag in ((th, 0), (min(th+.12, 1.57), 1)):
            q = nr(U @ (np.exp(-s*np.exp(1j*a)*lam)*c), pi, p)/nr(f, pi, p)
            if tag: ct = max(ct, q)
            else: mx = max(mx, q)
    print('2. Lemma 4.2, p = %.1f: max ||P_z f||/||f|| - 1 at arg z = theta_p: %.1e | control theta_p+0.12: %.1e' % (p, mx-1, ct-1))
# 3. Theorem 1.6, both claims
for p in (2.3, 3, 4, 7):
    q = p/(p-1); b = 2**(1+p-q); mx = [0, 0]; er = 0
    for t in range(1500):
        n = int(rng.integers(3, 6)); pi, w = chain(n); G = gen(pi, w); lam, U = spec(pi, w); j = int(rng.integers(1, n)); u = U[:, j:] @ (rng.normal(size=n-j)*np.exp(rng.normal(0, 1, n-j)))
        for i, (r, s) in enumerate(((q, p), (p, q))):
            a = nr(G @ u, pi, r)/nr(u, pi, r); h = G @ u+a*u; eta = np.linalg.solve(G+a*np.eye(n), a*np.abs(h/a)**r)
            W = np.zeros((2*n, 2*n)); W[:n, :n] = W[n:, n:] = w*np.outer(eta, eta)
            for x in range(n): W[x, n+x] = W[n+x, x] = .5*pi[x]*eta[x]*(G @ eta+a*eta)[x]
            P = np.concatenate([pi*eta**2]*2); H = gen(P, W); f = np.concatenate([u/eta, -u/eta]); hh = np.concatenate([h/eta, -h/eta])
            er = max(er, np.max(np.abs(H @ f-hh))/np.max(np.abs(hh))); mx[i] = max(mx[i], I(f, P, H, s)/(a*b))
    print('3. Theorem 1.6, p = %.1f: largest I_s(f)/(2^{1+p-q} a) = %.3f, %.3f; identity N^ u^ = ((N+a)u)^: error %.1e' % (p, *mx, er))
# 4. Proposition 7.3, (1.6), and the constant of (1.5)
v = [9]*4
for t in range(6000):
    p = float(rng.choice([1.2, 1.6, 2, 3, 5])); n = int(rng.integers(2, 6)); pi, w = chain(n); G = gen(pi, w); lam, U = spec(pi, w); f = np.abs(rng.normal(size=n))*np.exp(rng.normal(0, 1.5, n)); s = np.exp(rng.normal(-1, 2))/lam[1]
    Pf = U @ (np.exp(-s*lam)*(U.T @ (pi*f))); v[0] = min(v[0], np.log(nr(Pf, pi, p)/nr(f, pi, p))+p*p/(4*(p-1))*s*I(f, pi, G, p))
    a, b = rng.normal(size=2)*np.exp(rng.normal(0, 1, 2)); L = (a-b)*(pw(np.array(a), p)-pw(np.array(b), p)); Q = (abs(a)**(p/2-1)*a-abs(b)**(p/2-1)*b)**2
    v[1] = min(v[1], L-4*(p-1)/p**2*Q+1e-12); v[2] = min(v[2], 2*Q-L+1e-12)
    g = rng.normal(size=n)*np.exp(rng.normal(0, 1.5, n)); g -= pi @ g/pi.sum(); v[3] = min(v[3], I(g, pi, G, p)/lam[1]/((2*p-2)/(p*p-2*p+2)))
print('4. minima: Prop. 7.3 %.2e, (1.6) left %.1e, right %.1e, (1.5) quotient to the bound %.3f' % tuple(v))
