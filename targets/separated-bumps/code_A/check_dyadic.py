# Curated by Paata Ivanisvili
# Numerical sanity checks (not a proof) for constructor_A.md: dyadic model on [0,1), n = 1, resolution 2^-L.
# Every lemma of Sections 4-6 is tested separately, for p = 1.5, 2, 3 and two Young functions:
#   'log'  : Phi(t) = t (1+log^+ t)^beta, beta (p-1) = 1.3 > 1;
#   'kink' : convex, piecewise linear, slope m_j = (2^j (j+1)^2)^{1/(p-1)} on [2^{2^j}, 2^{2^{j+1}}): not doubling-regular,
#            Phi(t)/(t log t) is not monotone.
# The Amemiya norm is replaced by a minimum over a FIXED finite grid of lambda; all lemmas hold verbatim for this functional.
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
L = 9; N = 2**L

def levels(m):                      # averages over all dyadic intervals, level k has 2^k entries
    out = [None]*(L+1); out[L] = m
    for k in range(L-1, -1, -1): out[k] = out[k+1].reshape(-1, 2).mean(1)
    return out

def Phi_log(p):
    b = 1.3/(p-1)
    return lambda t: t*(1+np.log(np.maximum(t, 1.0)))**b

def Phi_kink(p):
    T = [0.0]+[2.0**(2.0**j) for j in range(0, 7)]
    m = [1.0]+[max(1.0, (2.0**j*(j+1)**2)**(1/(p-1))) for j in range(0, 7)]
    m = np.maximum.accumulate(m)
    def f(t):
        r = np.zeros_like(t)
        for j in range(len(T)):
            hi = T[j+1] if j+1 < len(T) else np.inf
            r = r+m[j]*np.clip(np.minimum(t, hi)-T[j], 0, None)
        return r
    return f

def cascade(s):
    m = np.ones(1)
    for _ in range(L):
        a = rng.beta(s, s, size=m.size); m = np.stack([2*m*a, 2*m*(1-a)], 1).ravel()
    return np.maximum(m, 1e-9)

def amemiya(u, Phi):
    best = [np.full(2**k, np.inf) for k in range(L+1)]
    for lam in np.exp(np.linspace(np.log(u.min()*1e-2), np.log(u.max()*1e3), 260)):
        lv = levels(Phi(u/lam))
        for k in range(L+1): best[k] = np.minimum(best[k], lam*(1+lv[k]))
    return best

def sparse():                       # (1/2)-sparse family, as boolean arrays per level
    S = [np.zeros(2**k, bool) for k in range(L+1)]; st = [(0, 0)]
    while st:
        k, j = st.pop(); S[k][j] = True; d = int(rng.integers(1, 3))
        if k+d <= L:
            ch = np.arange(j*2**d, (j+1)*2**d)
            st += [(k+d, int(c)) for c in rng.choice(ch, size=len(ch)//2, replace=False)]
    return S

rep = {}
def rec(key, val): rep[key] = max(rep.get(key, -np.inf), float(val))

for p in (1.5, 2.0, 3.0):
    a = (p-1)/2; G = lambda r: 1-r**(-a)
    cstar = 1-2**(-a)*(1+a/2); assert cstar > 0
    for name, Phi in (('log', Phi_log(p)), ('kink', Phi_kink(p))):
        assert Phi(np.array([1.0]))[0] >= 1
        for trial in range(12):
            u = cascade(rng.choice([.15, .4, 1.2])); U = levels(u); A = amemiya(u, Phi)
            rho = [A[k]/U[k] for k in range(L+1)]
            rec((p, name, 'max of 1/rho (must be <= 1)'), max((1/r).max() for r in rho))
            for k in range(L): rec((p, name, 'supermartingale ratio (<= 1)'), (A[k+1].reshape(-1, 2).mean(1)/A[k]).max())
            v = cascade(rng.choice([.15, .4, 1.2])); V = levels(v)
            v = v/max((V[k]*A[k]**(p-1)).max() for k in range(L+1)); V = levels(v)
            um = [U[k]*2.0**-k for k in range(L+1)]                       # u(Q)
            e = [um[k]*G(rho[k])-(um[k+1]*G(rho[k+1])).reshape(-1, 2).sum(1) for k in range(L)]
            rec((p, name, 'max of -e_Q (<= 0 up to rounding)'), max((-x).max() for x in e))
            rec((p, name, 'sum e_Q / u(R) (<= 1)'), sum(x.sum() for x in e)/um[0][0])
            S = sparse(); up = lambda x, k: np.repeat(x, 2**(L-k))
            # partial sums s(Q), H, Lmax
            s = [np.zeros(2**k) for k in range(L+1)]; s[0] = np.where(S[0], U[0], 0)
            Lm = up(np.where(S[0], U[0], 0), 0)
            for k in range(1, L+1):
                s[k] = np.repeat(s[k-1], 2)+np.where(S[k], U[k], 0); Lm = np.maximum(Lm, up(np.where(S[k], U[k], 0), k))
            H = s[L]; vol = 1.0/N
            carl = sum((um[k]*rho[k]**(-(p-1))*S[k]).sum() for k in range(L+1))/um[0][0]
            rec((p, name, 'Carleson constant (Lemma 5.1/6.1)'), carl)
            rec((p, name, 'testing constant int H^p v / u(R)'), (H**p*v).sum()*vol/um[0][0])
            for lam in np.exp(np.linspace(np.log(H.min()/8+1e-12), np.log(H.max()), 60)):
                E = (H > 4*lam) & (Lm <= lam/2); lhs = lam**p*(v*E).sum()*vol
                rhs = 0.0
                for k in range(L+1):
                    P = S[k] & (s[k]-U[k] <= lam) & (s[k] > lam) & (U[k] <= lam/2)
                    rhs += (um[k]*rho[k]**(-(p-1))*P).sum()
                    if k < L: rhs += (e[k]*((s[k] > lam) & (s[k] <= 4*lam))).sum()
                if lhs > 0: rec((p, name, 'good-lambda ratio (Prop. 5.4/6.4)'), lhs/rhs)
            # weak estimate, Lemma 5.3/6.3, for S' = S and q = max u_Q^{p-1} v_Q
            q = max((U[k]**(p-1)*V[k]*S[k]).max() for k in range(L+1))
            for t in np.exp(np.linspace(np.log(H.min()+1e-12), np.log(H.max()), 40)):
                rec((p, name, 'weak estimate ratio (Lemma 5.3/6.3)'), t**p*(v*(H > t)).sum()*vol/(q*um[0][0]))
for k in rep: print('p=%.1f %-5s %-42s %.4g' % (k[0], k[1], k[2], rep[k]))
print('bounds proved: weak estimate C_3 = 3(4(p+1))^p =', [round(3*(4*(p+1))**p) for p in (1.5, 2.0, 3.0)])
