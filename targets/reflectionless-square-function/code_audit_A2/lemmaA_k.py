# Curated by Paata Ivanisvili
# Hostile audit A2: Lemma A for k-planes (2.1).  chi_t(v) = (4 pi t)^{-k/2} exp(-|v|^2/4t), X_t = chi_t*nu, P(t) = int X_t^2 dnu, k_t(y,z) = chi_t(y)[chi_t(y-z)-chi_{2t}(z)], q_t(x) = iint k_t(y-x,z-x) dnu dnu.
# (1) P(t)-P(2t) = 2 int q_t dnu - int (X_t-X_2t)^2 dnu;  (2) the two integrals of k_t over a k-plane (quadrature against the formulas, signs);  (3) q_t(0) = iint k_t dT dT + linear terms, T = nu-c H^k|_L.
import numpy as np
rng = np.random.default_rng(3)
def chi(v2, t, k): return (4*np.pi*t)**(-k/2)*np.exp(-v2/(4*t))
gx, gw = np.polynomial.hermite.hermgauss(24)
for k, d in [(2, 3), (3, 4), (3, 5), (4, 5), (4, 6)]:
    e1 = e2 = e3 = 0; top = -9e9
    for _ in range(60):
        n = 25; X = rng.normal(size=(n, d))*np.exp(rng.uniform(-1, 1)); m = rng.random(n)**2; t = np.exp(rng.uniform(-2, 1.5)); c = np.exp(rng.uniform(-3, 2)); Q = np.linalg.qr(rng.normal(size=(d, d)))[0]; Y = X@Q
        D2 = ((X[:, None]-X[None])**2).sum(-1); K1, K2 = chi(D2, t, k), chi(D2, 2*t, k); X1, X2 = K1@m, K2@m
        q = np.array([m@(K1[i][:, None]*(K1-K2[i][None]))@m for i in range(n)]); lhs = m@X1**2-m@X2**2; e1 = max(e1, abs(lhs-2*m@q+m@(X1-X2)**2)/(m@X1**2))
        a2, b2 = (Y[:, :k]**2).sum(1), (Y[:, k:]**2).sum(1)                              # L = first k coordinates (after rotation), centre 0
        F1 = chi(a2+b2, t, k)*(np.exp(-b2/(4*t))-1); F2 = (8*np.pi*t)**(-k/2)*np.exp(-a2/(8*t))*(np.exp(-b2/(4*t))-np.exp(-b2/(8*t))); top = max(top, F1.max(), F2.max())
        i = rng.integers(n); y1, r2 = Y[i, :k], b2[i]                                    # quadrature over L, product Gauss-Hermite
        G = np.stack(np.meshgrid(*[gx]*k, indexing='ij'), -1).reshape(-1, k) if k <= 3 else np.stack(np.meshgrid(*[gx[6:18]]*k, indexing='ij'), -1).reshape(-1, k); W = np.prod(np.stack(np.meshgrid(*[gw if k <= 3 else gw[6:18]]*k, indexing='ij'), -1).reshape(-1, k), 1)
        if k <= 3:
            s1 = np.sqrt(4*t); I1 = chi(a2[i]+r2, t, k)*((chi((s1*G)**2@np.ones(k)+r2, t, k)*np.exp((G**2).sum(1))*W).sum()*s1**k-(chi((np.sqrt(8*t)*G)**2@np.ones(k), 2*t, k)*np.exp((G**2).sum(1))*W).sum()*np.sqrt(8*t)**k)
            s2 = np.sqrt(2*t); Z = y1/2+s2*G; I2 = ((chi((Z**2).sum(1), t, k)*chi(((Z-y1)**2).sum(1)+r2, t, k))*np.exp((G**2).sum(1))*W).sum()*s2**k-chi(a2[i]+r2, 2*t, k)*(chi((s1*G)**2@np.ones(k), t, k)*np.exp((G**2).sum(1))*W).sum()*s1**k
            sc = chi(0, t, k); e2 = max(e2, abs(I1-F1[i])/sc**2, abs(I2-F2[i])/sc)
        # (3) by expansion: iint k dT dT = q_t(0) - c int F1 dnu - c int F2 dnu + c^2*0
        K0 = chi(a2+b2, t, k)[:, None]*(chi(D2, t, k)-chi(a2+b2, 2*t, k)[None]); q0 = m@K0@m; TT = q0-c*(m@F1)-c*(m@F2); e3 = max(e3, (q0-TT)/abs(TT))
    print(f"k={k} d={d}: identity error {e1:.1e}; plane integrals against the formulas {f'{e2:.1e}' if k <= 3 else 'not computed'}; largest value of the two plane integrals {top:.1e} (must be <= 0); q_t(0) <= iint k dT dT: {e3 <= 0}", flush=True)
