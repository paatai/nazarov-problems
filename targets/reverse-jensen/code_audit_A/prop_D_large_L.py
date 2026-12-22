# Curated by Paata Ivanisvili
# Proposition D for large L (floating point with 60 digits): the chain on v_0..v_L,y is tridiagonal after elimination of x; b is the exact value for ||T|| = rho found by bisection (Sturm count).
from mpmath import mp, mpf, log
mp.dps = 60
def G0inv_tridiag(L):               # -Q on {v_0..v_L}, killed at y, x eliminated: killing r=L/(L+1) at v_0
    r = mpf(L)/(L + 1); up = [mpf(2)**(i + 1) for i in range(L)] + [mpf(2)**L]
    diag = [(up[i] + (up[i - 1] if i else r)) for i in range(L + 1)]; return diag, up[:L], r
def solve(diag, off, rhs):          # Thomas algorithm, symmetric tridiagonal with off-diagonal -off
    n = len(diag); d = diag[:]; b = rhs[:]
    for i in range(1, n): m = -off[i - 1]/d[i - 1]; d[i] -= m*(-off[i - 1]); b[i] -= m*b[i - 1]
    x = [mpf(0)]*n; x[-1] = b[-1]/d[-1]
    for i in range(n - 2, -1, -1): x[i] = (b[i] + off[i]*x[i + 1])/d[i]
    return x
def data(L, b):
    """E_x[e^A] and E_x[A] for the full chain (killed at y with rate Lam); also decides whether ||T|| < 1 for the weights b 2^i."""
    diag, off, r = G0inv_tridiag(L); Lam = mpf(2)**(L + 1)*L; q = [b*mpf(2)**i for i in range(L + 1)]
    A = [diag[i] - q[i] for i in range(L + 1)]
    d = A[0]; ok = d > 0            # positive definiteness of (G^0)^{-1} - q, i.e. ||T^0|| < 1
    for i in range(1, L + 1): d = A[i] - off[i - 1]**2/d; ok = ok and d > 0
    if not ok: return None
    ex = [mpf(0)]*(L + 1); ex[0] = r; ex[L] += mpf(2)**L; u = solve(A, off, ex)     # gauge up to T_y from v_i
    m = solve(diag, off, q)                                                          # mean of A up to T_y
    ux = (u[0] + L)/(L + 1); mx = m[0]/(L + 1)
    # excursions from y: from y jump to v_L (2^L), to x (L), killed (Lam): u_y = (2^L u_L u_y + L u_x u_y + Lam)/(2^L + L + Lam)
    den = 2**L + L + Lam - mpf(2)**L*u[L] - L*ux
    if den <= 0: return None                                                          # ||T|| >= 1
    uy = Lam/den; my = (mpf(2)**L*m[L] + L*mx)/Lam
    return ux*uy, mx + my
def norm1(L):                       # ||T|| for b=1: 1/b* where b* = sup{b: gauge finite, ||T||<1}
    lo, hi = mpf(1)/7, mpf(2)
    for _ in range(120):
        mid = (lo + hi)/2
        if data(L, mid) is None: hi = mid
        else: lo = mid
    return 1/lo
if __name__ == "__main__":
    for rho in (mpf('0.2'), mpf('0.5'), mpf('0.9')):
        for L in (36, 100, 300, 1000):
            b = rho/norm1(L); g, m = data(L, b)
            print("rho=%.1f L=%4d: b=%.6f  E A=%.6f  E e^A=%s  lower bound of (3): %s" % (rho, L, b, m, mp.nstr(g, 6), mp.nstr(mp.exp(b*(L + 1)/2)/(L + 1), 6)))
            assert m <= 4*rho and rho/7 <= b <= 2*rho and g >= mp.exp(b*(L + 1)/2)/(L + 1)
