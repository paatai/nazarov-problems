# Curated by Paata Ivanisvili
"""Section 6, p = 4: delta_alpha(n) computed exactly (moments of nu_alpha in high precision), against e(theta)^(1/2) |xi|_4."""
from mpmath import mp, mpf, sqrt, gamma, rf, findroot
mp.dps = 120
p = 4
def lag(n, al):
    # monic Laguerre coefficients
    c = [mpf(1)]                              # coefficient of s^n, going down
    out = [mpf(0)]*(n+1); out[n] = mpf(1)
    for k in range(n-1, -1, -1): out[k] = -out[k+1]*(k+1)*(k+1+al)/(n-k)
    return out
def mul(a, b):
    r = [mpf(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    return r
def delta(n, al):
    P, Q = lag(n, al), lag(n+1, al); mom = [mpf(1)]
    for k in range(1, 4*(n+1)+1): mom.append(mom[-1]*(al+k))
    E = lambda f: sum(x*mom[i] for i, x in enumerate(f))
    P2, PQ, Q2 = mul(P, P), mul(P, Q), mul(Q, Q)
    M = [E(mul(P2, P2)), E(mul(P2, PQ)), E(mul(PQ, PQ)), E(mul(PQ, Q2)), E(mul(Q2, Q2))]
    # F(a) = M0-4aM1+6a^2M2-4a^3M3+a^4M4, convex; a ~ 1/(n w)
    f = lambda a: M[0]-4*a*M[1]+6*a**2*M[2]-4*a**3*M[3]+a**4*M[4]
    df = lambda a: -4*M[1]+12*a*M[2]-12*a**2*M[3]+4*a**3*M[4]
    lo, hi = mpf(0), mpf(1)/n
    while df(hi) < 0: hi *= 2
    for _ in range(300):
        mid = (lo+hi)/2
        if df(mid) < 0: lo = mid
        else: hi = mid
    return (f(lo)/M[0])**(mpf(1)/4)
def e(th):
    b = 1+mpf(th); w = ((p-2)+sqrt((p-2)**2+4*(p-1)*b))/2; u = (1+w)*(w+b)/w
    return u*w*w/((w*w-b)*(w*w+(p-1)*b))
xi = mpf(3)**(mpf(1)/4)
print("limits: theta=0: %.5f  theta=0.1: %.5f  theta=0.3: %.5f" % tuple(float(sqrt(e(t))*xi) for t in (0, .1, .3)), "| e(0) =", mp.nstr(e(0), 8), "= 1/(p-2)")
h = mpf(10)**(-20); print("e'(0) numerically %.10f, formula %.10f" % (float((e(h)-e(0))/h), -(p-1)/(p*p*(p-2))))
for n in (10, 20, 40, 80):
    r = [float(sqrt(mpf(n))*delta(n, al)) for al in (-mpf(1)/2, mpf(int(mpf('0.1')*n)), mpf(int(mpf('0.3')*n)))]
    print("n = %3d  sqrt(n)*delta: alpha=-1/2 %.5f   floor(0.1n) %.5f   floor(0.3n) %.5f" % (n, *r))
