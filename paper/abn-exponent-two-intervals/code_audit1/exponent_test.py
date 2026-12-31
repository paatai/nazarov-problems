# Curated by Paata Ivanisvili
# Direct test of Theorems 1.1 and 1.2: -log(1-lambda_max(P_Sigma P_E))/(2 pi t) for finite unions, |E| = |Sigma| = 1, by Gauss-Legendre quadrature in high precision-free form
# (1-lambda is computed from the complementary operator only through the eigenvalue, so t is limited by double precision). The numbers decrease to A(E,Sigma) up to log t / t. Evidence only.
import numpy as np
rng = np.random.default_rng(12)
def lam(E, S, t):
    x = []; w = []
    for a, b in E: n = int(14+14*t*(b-a)*(S[-1][1]-S[0][0])+8); g, v = np.polynomial.legendre.leggauss(min(n, 400)); x += list((a+b)/2+(b-a)/2*g); w += list((b-a)/2*v)
    x = np.array(x); w = np.sqrt(np.array(w)); d = x[:, None]-x[None, :]; K = sum(np.exp(2j*np.pi*d*t*(p+q)/2)*t*(q-p)*np.sinc(d*t*(q-p)) for p, q in S); return np.linalg.eigvalsh(w[:, None]*K*w[None, :])[-1]
def un(l, g): x = 0; I = []; [I.append((x+sum(l[:i])+sum(g[:i]), x+sum(l[:i+1])+sum(g[:i]))) for i in range(len(l))]; return I
base = {t: -np.log(1-lam([(0, 1)], [(0, 1)], t))/(2*np.pi*t) for t in (3, 5, 7)}
print('one interval against one interval (limit 1/2):', {t: round(v, 4) for t, v in base.items()})
big = {t: -9 for t in base}; g12 = {t: -9 for t in base}
for r in range(260):
    N = int(rng.integers(1, 5)); l = rng.dirichlet(np.ones(N)*rng.choice([.5, 2])); E = un(l, np.exp(rng.normal(-2.5, 1.3, N-1))); q = rng.uniform(.05, .5); k = np.exp(rng.normal(-2, 1.5)) if r % 2 else rng.uniform(.5, 3); S = un([1-q, q], [k])
    if S[-1][1] > 6 or E[-1][1] > 4: continue
    for t in base:
        v = -np.log(max(1-lam(E, S, t), 1e-14))/(2*np.pi*t); big[t] = max(big[t], v-base[t])
        if k > .5: g12[t] = max(g12[t], v-base[t]*(1-q+q/(2*k)))
print('max over random pairs of (value) - (value for two intervals): ', {t: round(v, 4) for t, v in big.items()}, '(Theorem 1.1: limsup <= 0)')
print('max of (value) - (1-q+q/(2k)) (value for two intervals), k > 1/2:', {t: round(v, 4) for t, v in g12.items()}, '(Theorem 1.2: limsup <= 0; terms of the size log t/t are possible)')
