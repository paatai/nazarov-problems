# Curated by Paata Ivanisvili
# Hostile audit A, N080.  Corollaries 2 and 3 of constructor_A.md: numerical check of every inequality.
import mpmath as mp, math
mp.mp.dps = 30
bad = 0
def ck(name, ok):
    global bad
    if not ok:
        bad += 1; print('VIOLATION', name)

# ---- Corollary 2: the example f_N, E_N ----
for N in list(range(1, 60))+[100, 1000]:
    lognu = -(2*N+1)*mp.log(2)+mp.log(2)-N
    ck('log(2/mu)<=4N', mp.log(2)-lognu <= 4*N)
    ck('arc fits', 2*mp.e**(-N) < 1)
    norm2 = mp.binomial(4*N, 2*N)/mp.mpf(2)**(4*N)
    ck('norm', norm2 >= mp.mpf(1)/(4*N+1))
    # exact energy on E_N versus the bound used
    if N <= 40:
        e = mp.quad(lambda th: mp.sin(2*mp.pi*th)**(4*N), [0, mp.e**(-N)])*2/mp.mpf(2)**(2*N+1)
        ck('energy', e <= mp.exp(-4*N**2+4*N*mp.log(2*mp.pi)))
        if N in (1, 2, 5, 10, 20, 40):
            y = mp.log(2)-lognu
            print(f'N={N:3d}  log(ratio)/log^2(2/mu) = {mp.nstr(mp.log(norm2/e)/y**2, 6)}')

# ---- Corollary 3 ----
def yinv(C, lam):
    """least y>=log 2 with C y^2 log(e+y) >= 2 lam"""
    f = lambda y: C*y*y*mp.log(mp.e+y)-2*lam
    lo, hi = mp.log(2), mp.log(2)
    if f(lo) >= 0:
        return lo
    while f(hi) < 0:
        hi *= 2
    for _ in range(80):
        m = (lo+hi)/2
        if f(m) < 0: lo = m
        else: hi = m
    return hi

for C in [1, 3, 30, 1000, 10**6]:
    c = min(mp.log(2), 1/mp.sqrt(C))
    for k in range(-20, 60):
        lam = mp.mpf(2)**(mp.mpf(k)/1.5)
        u = mp.sqrt(lam/mp.log(mp.e+lam))
        ck('y>=cu', yinv(C, lam) >= c*u)
    # least admissible A_1
    A1 = mp.mpf(1)
    while c*c*A1*A1 < 16*(3+mp.log(mp.e+A1*A1)):
        A1 *= mp.mpf('1.01')
    row = []
    for p in [1, 1.3, 2, 3.7, 10, 40, 300]:
        p = mp.mpf(p)
        lp = (A1*p)**2*mp.log(mp.e+p)
        R = mp.sqrt(lp/mp.log(mp.e+lp))
        ck('cR>=4p', c*R >= 4*p*(1-mp.mpf(10)**-20))
        ck('e+lp', mp.e+lp <= (mp.e+A1**2)*(mp.e+p)**3)
        ck('Gamma', mp.loggamma(4*p+1) <= 4*p*mp.log(4*p))
        # monotonicity consequence on a grid
        for v in [1, 1.01, 1.5, 3, 20, 1000]:
            lam = lp*mp.mpf(v)**4
            ck('monotone', mp.sqrt(lam/mp.log(mp.e+lam)) >= v*R*(1-mp.mpf(10)**-20))
        # true value of int p lam^{p-1} min(1,2 exp(-c sqrt(lam/log(e+lam)))) dlam / lp^p, lam = lp v^4
        g = lambda v: 4*p*v**(4*p-1)*min(mp.mpf(1), 2*mp.exp(-c*mp.sqrt(lp*v**4/mp.log(mp.e+lp*v**4))))
        I = mp.quad(g, [0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 2, 3, 5, 10, 40])
        ck('int<=3 lp^p', I <= 3)
        # last step 4 (A_1 p)^{2p} log^p <= (2 A_1 p)^{2p} log^p
        ck('4<=4^p', 4 <= 4**p)
        row.append(mp.nstr(I, 4))
    print(f'C={C}: c={mp.nstr(c,4)}, A_1={mp.nstr(A1,5)}, int h_1^p/lambda_p^p for p=1,1.3,2,3.7,10,40,300:', row)
# (log u)^p <= (p/2e)^p u^2
for p in [1, 1.5, 2, 5, 20, 100]:
    ck('logp', all(p*mp.log(mp.log(u)) <= p*mp.log(p/(2*mp.e))+2*mp.log(u)+mp.mpf(10)**-20 for u in [mp.e**(mp.mpf(p)/2), 1.5, 2, 5, 100, 1e6]))
# sharpness: normalised f_N with N = ceil(p) gives int |log|f||^p >= (c p)^{2p}
for p in [1, 2, 5, 10, 50, 200]:
    N = p
    norm2 = mp.binomial(4*N, 2*N)/mp.mpf(2)**(4*N)
    low = 2*N*(N-mp.log(2*mp.pi))+mp.log(norm2)/2          # -log|f| on E_N is at least this
    if low <= 0: continue
    val = p*mp.log(low)-(2*N+1)*mp.log(2)+mp.log(2)-N
    print(f'p={p}: lower bound (int)^(1/2p)/p >= {mp.nstr(mp.exp(val/(2*p))/p, 5)}')
print('violations', bad)
