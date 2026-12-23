# Curated by Paata Ivanisvili
# Hostile audit A2: Lemma B, Step 4(d) for L = R^k in R^{k+1}.  First variation at the plane {u_n=0} under density 1+delta*rho(y') and height delta*h(y'):
#   dU(y',t) = int_L psi(v) rho(y'+tv) dv + t^{-1} int_L d_n psi(v) [h(y'+tv)-h(y')] dv,   psi = phi(|u|)|u|^{-l} P(u), P a harmonic polynomial of degree l, int phi(t) t^{k-1} dt = 0.
# Claim: dU = 0 for all y', t, phi, P of degree <= 3 forces rho = const, h affine (kernel dimension 1+(k+1)).  Tested on polynomials of degree <= 4.
import numpy as np, itertools
from scipy.special import roots_gegenbauer
def harmonics(l, n):                                                                     # basis of harmonic polynomials of degree l in n variables, as {exponent: coefficient}
    E = [e for e in itertools.product(range(l+1), repeat=n) if sum(e) == l]; F = [e for e in itertools.product(range(l-1), repeat=n) if sum(e) == l-2] if l >= 2 else []
    if not F: return [{e: 1.0} for e in E]
    A = np.zeros((len(F), len(E)))
    for j, e in enumerate(E):
        for i in range(n):
            if e[i] >= 2: f = list(e); f[i] -= 2; A[F.index(tuple(f)), j] += e[i]*(e[i]-1)
    v = np.linalg.svd(A)[2][np.linalg.matrix_rank(A):]; return [{e: c for e, c in zip(E, row) if abs(c) > 1e-12} for row in v]
def ev(P, v): return sum(c*np.prod(v**np.array(e), axis=1) for e, c in P.items())
def dn(P): return {e[:-1]+(e[-1]-1,): c*e[-1] for e, c in P.items() if e[-1] >= 1}
def sphere(k, m):                                                                        # product quadrature on S^{k-1}
    if k == 2: a = 2*np.pi*np.arange(2*m)/(2*m); return np.c_[np.cos(a), np.sin(a)], np.full(2*m, np.pi/m)
    x, w = roots_gegenbauer(m, (k-2)/2)                                                    # weight (1-x^2)^{(k-3)/2}
    S, ws = sphere(k-1, m); return np.concatenate([np.c_[np.sqrt(1-a*a)*S, np.full(len(S), a)] for a in x]), np.concatenate([b*ws for b in w])
rng = np.random.default_rng(1)
from math import comb
c = lambda n, r: comb(n, r) if n >= r >= 0 else 0                                          # number of harmonic polynomials of degree l in k variables = c(l+k-1,k-1)-c(l+k-3,k-1)
for k in (2, 3, 4):
    S, wS = sphere(k, 10 if k < 4 else 9); gr, wr = np.polynomial.legendre.leggauss(24); r = gr+1.25; V = (r[:, None, None]*S[None]).reshape(-1, k); V0 = np.c_[V, np.zeros(len(V))]; Wq = (wr[:, None]*r[:, None]**(k-1)*wS[None]).ravel(); R = np.repeat(r, len(S))
    bump = lambda c: np.where(np.abs((r-c)/.9) < 1, np.exp(-1/np.maximum(1-((r-c)/.9)**2, 1e-9)), 0); base = [bump(1.2), bump(1.35), bump(1.0), bump(1.2)*(r-1), bump(1.2)*(r-1)**2]; phis = [f-(wr*f*r**(k-1)).sum()/(wr*base[0]*r**(k-1)).sum()*base[0] for f in base[1:]]
    mon = [e for e in itertools.product(range(5), repeat=k) if sum(e) <= 4]; nm = len(mon); pts = rng.uniform(-1, 1, size=(20, k)); res = []
    base_w = [Wq*np.repeat(f, len(S)) for f in phis]; WA, WB, deg = [], [], []
    for l in range(4):
        for P in harmonics(l, k+1):
            a, b = ev(P, V0), (ev(dn(P), V0) if dn(P) else 0*R)
            for f in base_w: w0 = f*R**(-float(l)); WA.append(w0*a); WB.append(w0*b); deg.append(l)
    WA, WB, deg = np.array(WA).T, np.array(WB).T, np.array(deg); res = [[] for _ in range(4)]
    for y in pts:
        y0 = np.array([np.prod(y**np.array(e)) for e in mon])
        for t in (.5, .9, 1.4):
            pw = [np.stack([(y[i]+t*V[:, i])**j for j in range(5)]) for i in range(k)]; Z = np.stack([np.prod([pw[i][e[i]] for i in range(k)], axis=0) for e in mon])
            M = np.concatenate([Z@WA, ((Z-y0[:, None])@WB)/t]).T
            for l in range(4): res[l].append(M[deg == l])
    res = [np.concatenate(x) for x in res]
    for L in (1, 2, 3):
        A = np.concatenate(res[:L+1]); A = A/np.maximum(np.linalg.norm(A, axis=1, keepdims=True), 1e-9); sv, vt = np.linalg.svd(A, full_matrices=False)[1:]; dim = int((sv < 1e-9*sv[0]).sum()); N = vt[len(sv)-dim:]
        want = np.zeros((k+2, 2*nm)); want[0, mon.index((0,)*k)] = 1; want[1, nm+mon.index((0,)*k)] = 1
        for i in range(k): want[2+i, nm+mon.index(tuple(int(j == i) for j in range(k)))] = 1
        ok = dim == k+2 and np.abs(want-want@N.T@N).max() < 1e-7
        print(f"k={k}: harmonics of degree <= {L}: kernel dimension {dim} of {2*nm}; equals {{rho const}}+{{h affine}}: {ok}; expected without degree 3: {1+sum((c(l+k-1, k-1)-c(l+k-3, k-1)) for l in range(5))}; gap {sv[len(sv)-dim-1]:.1e} / {sv[len(sv)-dim]:.1e}", flush=True)
