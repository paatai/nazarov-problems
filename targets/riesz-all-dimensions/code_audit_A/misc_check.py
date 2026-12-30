# Curated by Paata Ivanisvili
# Hostile audit: (A) Theorem 5(a), t dC/dt = t/2 Lap C + t v.grad C + C^2 - C, for a random discrete measure, d=3, s=1.3
# (exact cumulants, finite differences only for the check).  (B) Theorem 2 on finite self-similar measures:
# A_e <= F, sum A_e = s F + O(1), sum A_e(F-A_e) >= <s>(1-<s>)F^2 - C F.
import numpy as np
rng = np.random.default_rng(1)
P = rng.normal(size=(7, 3)); W = rng.uniform(0.2, 1, 7); d = 3
def ell(x, t):  # log F up to the factor t^{-s/2}, which does not influence C and v
    return np.log(np.sum(W*np.exp(-np.sum((P-x)**2, 1)/(2*t))))
def vC(x, t):
    D = P-x; w = W*np.exp(-np.sum(D**2, 1)/(2*t)); w /= w.sum()
    m = w @ D; S = (D*w[:, None]).T @ D-np.outer(m, m)
    return m/t, S/t
x0 = np.array([0.3, -0.2, 0.5]); t0 = 0.8; h = 1e-3
v, C = vC(x0, t0)
Ct = (vC(x0, t0+h)[1]-vC(x0, t0-h)[1])/(2*h)
E = np.eye(3)
grad = [(vC(x0+h*E[i], t0)[1]-vC(x0-h*E[i], t0)[1])/(2*h) for i in range(3)]
lap = sum((vC(x0+h*E[i], t0)[1]-2*C+vC(x0-h*E[i], t0)[1])/h**2 for i in range(3))
rhs = 0.5*t0*lap+t0*sum(v[i]*grad[i] for i in range(3))+C @ C-C
print('(A) max |t C_t - rhs| = %.2e, max |t C_t| = %.2e' % (np.abs(t0*Ct-rhs).max(), np.abs(t0*Ct).max()))
def cantor(lam, B, n):
    Q = np.zeros((1, B.shape[1]))
    for _ in range(n): Q = np.concatenate([lam*Q+b for b in B])
    return Q
def test(name, lam, B, n):
    B = np.array(B, float); Q = cantor(lam, B, n); m = len(Q); s = np.log(len(B))/-np.log(lam)
    D = (Q[:, None, :]-Q[None, :, :]); D2 = (D**2).sum(2)
    for periods in (2, 4):
        K = 16*periods; A = np.zeros(B.shape[1]); F = 0
        for k in range(K):
            r = lam**(-(k+0.5)/16)*lam**(n-1)
            G = np.exp(-D2/(2*r*r))*r**(-s)/m**2; dl = -np.log(lam)/16
            F += G.sum()*dl; A += np.array([(G*D[:, :, e]**2).sum()/r**2 for e in range(B.shape[1])])*dl
        a = A/F; f = s-np.floor(s)
        print('(B) %s s=%.4f periods=%d F=%.3f alpha=%s sum=%.4f  sum a(1-a)=%.4f  <s>(1-<s>)=%.4f' %
              (name, s, periods, F, np.round(a, 4), a.sum(), (a*(1-a)).sum(), f*(1-f)))
test('three maps', 0.3, [[0, 0], [0.7, 0.1], [0.5, 0.7]], 7)
test('four corners', 0.35, [[0, 0], [0.65, 0], [0, 0.65], [0.65, 0.65]], 6)
test('thin (almost a line)', 0.45, [[0, 0], [0.55, 0], [0, 0.02], [0.55, 0.02]], 6)
