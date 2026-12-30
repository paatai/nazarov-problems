# Curated by Paata Ivanisvili
# Test W2 (4.5): linearization about psi=-sin(ax)sin y, a=3/4, period 4 pi in y: zeta_t={e,(1-(5/4)/|k|)zeta}, e=sin(ax)sin y.
import numpy as np
a = .75
def growth(cls, Jm, Km):
    # basis: exp(i j a x) exp(i k y/2), j in [-Jm,Jm], k in [-Km,Km]; class by projection
    js = np.arange(-Jm, Jm+1); ks = np.arange(-Km, Km+1); idx = {(j, k): i for i, (j, k) in enumerate((j, k) for j in js for k in ks)}
    N = len(idx); A = np.zeros((N, N), complex)
    for (j, k), i in idx.items():
        q = np.hypot(a*j, k/2)
        if q == 0: continue
        w = 1-1.25/q
        for p in (1, -1):
            for r in (2, -2):                                       # e = sum of (2i)^-2 p*sgn(r) exp(i(p a x + r y/2))
                c = p*np.sign(r)*(-.25); t = (j+p, k+r)
                if t in idx: A[idx[t], i] += c*w*(-(p*a)*(k/2)+(r/2)*(j*a))   # {f,g}=f_x g_y-f_y g_x -> -(p a)(k/2)+(r/2)(j a)
    P = []
    for (j, k), i in idx.items():                                   # real classes
        if k <= 0: continue
        if cls == "odd-odd":
            if j <= 0: continue
            v = np.zeros(N, complex)
            for sj in (1, -1):
                for sk in (1, -1): v[idx[(sj*j, sk*k)]] += sj*sk
            P.append(v/np.linalg.norm(v))
        else:
            v = np.zeros(N, complex); v[idx[(j, k)]] = 1; v[idx[(j, -k)]] = -1; P.append(v/np.sqrt(2))
    P = np.array(P).T; B = P.conj().T@A@P
    assert np.abs(A@P-P@B)[np.array([abs(j) < Jm and abs(k) < Km-1 for (j, k) in idx])].max() < 1e-12
    return np.linalg.eigvals(B).real.max()/a
w = lambda j, k: 1-1.25/np.hypot(a*j, k/2)
print("w11=%.4f w21=%.4f w23=%.4f ; bound: (1/2)(w23/16+9w21/16)^(1/2)|w11|^(1/2) = %.4f (times a)" % (w(1, 1), w(2, 1), w(2, 3), .5*np.sqrt(w(2, 3)/16+9*w(2, 1)/16)*np.sqrt(-w(1, 1))))
for J, K_ in ((6, 12), (9, 18), (12, 24)): print("class odd in x and y, truncation %d,%d: largest growth/a = %.4f" % (J, K_, growth("odd-odd", J, K_)))
for J, K_ in ((6, 12), (9, 18), (12, 24)): print("class odd in y only,  truncation %d,%d: largest growth/a = %.4f" % (J, K_, growth("odd-y", J, K_)))
