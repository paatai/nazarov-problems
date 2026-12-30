# Curated by Paata Ivanisvili
"""Paper audit 1 of abn-short-intervals: numerical tests (evidence only).  One thread, double precision, fixed seeds.
delta(E,Sigma) is the smallest eigenvalue of 1-A, A(xi,eta) = int_E e(x(eta-xi)) dx on L^2(Sigma), Gauss-Legendre nodes."""
import math
import numpy as np
from numpy.polynomial.legendre import leggauss

# (1) the inequalities between the constants in Section 3
rng = np.random.default_rng(1); bad = 0
for _ in range(20000):
    C0 = 1+rng.exponential(30); q = rng.integers(1, 8); eps = rng.uniform(1e-3, 1); th = rng.uniform(1e-3, 1); c0 = rng.uniform(1e-3, 1)
    eta = eps*th/(24*C0*q*q); T0 = max(1/eta, math.log(128/c0**2)); T = T0*(1+rng.exponential(1))+1e-9
    n = math.ceil(eta*T); h0 = th/(q*n); Z = 2*q/h0
    bad += not all([n <= 2*eta*T, C0*Z+4*q*n <= eps*T/2*(1+1e-12), q*eta/th <= 1/(24*q)+1e-15,
                    2*T >= C0*Z+2*q*n+math.log(128/c0**2), h0*T <= th/(q*eta)*(1+1e-12)])
print("(1) constants of Section 3, 20000 random parameters: violations", bad)

# (2) Lemma 4.1 for random unions
bad = 0
for _ in range(300):
    m = rng.integers(1, 6); p = np.sort(rng.uniform(0, 10, 2*m)); a, b = p[::2], p[1::2]; l = np.sum(b-a)
    r = np.array([np.prod(b[i]-a)/np.prod(np.delete(b[i]-b, i)) for i in range(m)])
    B = lambda z: l+l/np.sum(r/(np.asarray(z)[..., None]-b), axis=-1)
    z = rng.uniform(-5, 15, 200)+1j*rng.exponential(1, 200); x = rng.uniform(-3, 13, 2000); v = B(x)
    inE = np.any((x[:, None] > a) & (x[:, None] < b), axis=1)
    bad += (np.min(r) <= 0)+(abs(r.sum()-l) > 1e-8*l)+np.any(B(z).imag < z.imag-1e-9)+np.any(((v > 0) & (v < l)) != inE)
print("(2) Lemma 4.1, 300 random unions: violations", bad)

def nodes(iv, n):
    x, w = leggauss(n)
    return np.concatenate([(a+b)/2+(b-a)/2*x for a, b in iv]), np.concatenate([(b-a)/2*w for a, b in iv])

def delta(E, S, f=4):
    hull = max(b for a, b in E)-min(a for a, b in E); xi, w = nodes(S, 20+int(f*max(b-a for a, b in S)*hull)); q = np.sqrt(w); d = xi[None]-xi[:, None]
    A = sum(np.exp(1j*np.pi*(a+b)*d)*(b-a)*np.sinc((b-a)*d) for a, b in E)
    return np.linalg.eigvalsh(np.eye(len(xi))-q[:, None]*A*q)[0]

def union(m, tot, gap):
    l = rng.dirichlet(np.ones(m))*tot; g = rng.exponential(gap, m)*tot+1e-3; S = []; p = 0
    for a, b in zip(l, g): S.append((p, p+a)); p += a+b
    return S

def merge(E):
    out = [list(sorted(E)[0])]
    for a, b in sorted(E)[1:]:
        if a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return [tuple(x) for x in out]

# (3) Lemma 2.1(b),(c)
rng = np.random.default_rng(7); e = 0
for _ in range(40):
    E = union(rng.integers(1, 4), 1., .5); S = union(rng.integers(1, 4), rng.uniform(.5, 4), .5); d = delta(E, S)
    e = max(e, abs(np.log(delta(S, [(-b, -a) for a, b in E])/d)), abs(np.log(delta([(2*a, 2*b) for a, b in E], [(a/2, b/2) for a, b in S])/d)))
print("(3) Lemma 2.1(b),(c), 40 random pairs: largest |log ratio| %.1e" % e)

# (4) removal of one short interval R at a random position, |E| = 1, |Sigma'| = 6, theta = 0.1
rng = np.random.default_rng(7); exc = tot = 0
for rho in (.3, .1, .03, .01, .003):
    m = 9.; used = 0
    for _ in range(80):
        S = [(0., 6.)]; c = rng.uniform(-12, 18); R = (c-3*rho, c+3*rho); E = union(rng.integers(1, 4), 1., .4)
        if not (R[1] < 0 or R[0] > 6): continue
        tot += 1; Es = merge([(a-.1, b) for a, b in E]); a1, a2, b1, b2 = delta(E, S+[R], 4), delta(E, S+[R], 8), delta(Es, S, 4), delta(Es, S, 8)
        if min(a2, b2) <= 1e-12 or abs(np.log(abs(a1)/a2)) > 1e-2 or abs(np.log(abs(b1)/b2)) > 1e-2: exc += 1; continue
        used += 1; m = min(m, np.log(a2/b2))
    print("(4) |R| = %.3f |Sigma'|, %d pairs: smallest log(delta(E,Sigma'+R)/delta(E#,Sigma')) = %.2f" % (rho, used, m))
print("    excluded (not converged):", exc, "of", tot)

# (5) Theorem 1.4 for the weight 1 off an interval I that contains 0: K_E <= K_J
def K(E, I):
    x, w = nodes(E, 30+int(4*(I[1]-I[0])*max(b-a for a, b in E))+int(2*(I[1]-I[0])*(E[-1][1]-E[0][0]))); q = np.sqrt(w); d = x[None]-x[:, None]
    A = np.exp(1j*np.pi*(I[0]+I[1])*d)*(I[1]-I[0])*np.sinc((I[1]-I[0])*d)
    return (q @ np.linalg.solve(np.eye(len(x))-q[:, None]*A*q, q+0j)).real
worst = -9.
for _ in range(400):
    L = rng.uniform(.3, 5); s = rng.uniform(0, 1); I = (-s*L, (1-s)*L); E = union(rng.integers(2, 6), 1., rng.choice([.05, .4, 1.5]))
    worst = max(worst, np.log(K(E, I)/K([(0., 1.)], I)))
print("(5) Theorem 1.4, 400 random E, I: largest log(K_E/K_J) = %.2e (claim: <= 0)" % worst)

# (6) Remark 4.3: the matrix e_k(x_i)/sqrt(B'(x_i)) is orthogonal
w = 0
for _ in range(100):
    m = rng.integers(2, 6); p = np.sort(rng.uniform(-3, 3, m-1)); c = rng.uniform(.1, 2, m-1); y = rng.uniform(-3, 3)
    pol = np.poly1d([1., -y])*np.poly1d(np.poly(p))-sum(c[k]*np.poly1d(np.poly(np.delete(p, k))) for k in range(m-1))
    x = np.sort(pol.roots.real); Bp = 1+(c/(x[:, None]-p)**2).sum(1)
    M = np.vstack([np.ones(m)]+[np.sqrt(c[k])/(x-p[k]) for k in range(m-1)])/np.sqrt(Bp); w = max(w, abs(M @ M.T-np.eye(m)).max())
print("(6) Remark 4.3, 100 random maps: largest defect of orthogonality %.1e" % w)
