# Curated by Paata Ivanisvili
# Own floating-point check of Section 6: E(s) of (6.6) against F(q) of (6.9), the conditions (S1)-(S3), (F) and the
# numbers quoted at the end of Section 6.5.
from mpmath import mp, mpf, quad, sqrt, sin, cos, tan, atan, acos, exp, log, pi, diff, nstr
mp.dps = 25
def Xi(g, d):
    e = (d+1)*g/mpf(d)
    return quad(lambda t: (t-g)*t**(d-2)*sqrt(1-t*t), [e, 1]) - e**d/(mpf(d-1)*d*(d+1))
def cd(d):
    lo, hi = mpf(1)/100, mpf(d)/(d+1)*(1-mpf(10)**-14)
    for _ in range(75):
        m = (lo+hi)/2
        if Xi(m, d) > 0: lo = m
        else: hi = m
    return (lo+hi)/2
def data(d):
    g = cd(d); n = d-1; eta = (d+1)*g/mpf(d); a0 = acos(eta); t0 = tan(a0)
    rho = (mpf(1)/n - eta**n/d*(1-sqrt(1-eta**2)))/(1-eta) - 1
    return dict(d=d, n=n, g=g, eta=eta, a0=a0, t0=t0, rho=rho, eps=d*(1-eta), E=d*t0**2/2, A=n*d*t0**3)
def calE(s, D):
    d, n, eta = D['d'], D['n'], D['eta']
    phi0 = acos(s); as_ = acos(eta-s/d); de = atan(D['rho']*s/sqrt(1-s*s))
    lo = max(de, -D['a0'])
    return n*d*quad(lambda w: sin(phi0-w)**(n-1)*(cos(w)-eta), [lo, (lo+as_)/2, as_]) - sin(phi0-as_)**n*cos(as_)
def F(q, D):
    kap = q*D['E']; s = kap/sqrt(1+kap**2); n = D['n']
    d, t0, eta = D['d'], D['t0'], D['eta']
    rh = D['rho']*D['E']/t0
    x1 = sqrt((eta-s/d)**-2-1)/t0
    DD = lambda x: ((1+t0**2*x*x)**(-mpf(1)/2)-eta)/t0**2
    lo = max(rh*q, mpf(-1))
    I = quad(lambda x: (1-kap*t0*x)**(n-1)*(1+t0**2*x*x)**(-mpf(n+1)/2)*DD(x), [lo, (lo+x1)/2, x1])
    return D['A']*I - (eta-s/d)**d*(1-kap*t0*x1)**n/sqrt(1+kap**2)
for d in (3, 4, 5, 10, 60, 125, 400) if __name__ == "__main__" else ():
    D = data(d); E, t0, rho, eps = D['E'], D['t0'], D['rho'], D['eps']
    rh = rho*E/t0; qm = -eps/(E*sqrt(1-eps**2)); qp = 1/rh; sp = t0/sqrt(t0**2+rho**2)
    S = [t0**2 < rho, eps < D['eta'] and (1+rho)*eps**2 < 1, sp < D['g'], rh*abs(qm) < 1]
    dif = max(abs(calE(s, D) - (1-s*s)**(mpf(D['n']-1)/2)*F(s/sqrt(1-s*s)/E, D)) for s in (-eps*mpf('0.9'), -eps/3, mpf(0), sp/4, sp*mpf('0.95')))
    h = mpf('0.01')
    F2 = (F(h, D)-2*F(mpf(0), D)+F(-h, D))/h**2
    qs = [qm+(-mpf('0.16')-qm)*k/12 for k in range(13)]
    qr = [mpf('0.16')+(qp-mpf('0.16'))*k/40 for k in range(41)]
    F2s = [(F(q+h, D)-2*F(q, D)+F(q-h, D))/h**2 for q in [mpf(k)/50 for k in range(-8, 9)]]
    print('d=%d c_d=%s s_+=%s eps=%s (S1,S2,S3,rho|q-|<1)=%s |E-F|<%s F(0)=%s F\'\'(0)=%s max F\'\' on [-.16,.16]=%s max F left=%s right=%s' % (
        d, nstr(D['g'], 8), nstr(sp, 6), nstr(eps, 5), S, nstr(dif, 2), nstr(F(mpf(0), D), 2), nstr(F2, 5), nstr(max(F2s), 5), nstr(max(F(q, D) for q in qs), 4), nstr(max(F(q, D) for q in qr), 4)), flush=True)
# the limit function
if __name__ == "__main__":
    Fi = lambda q: mpf(3)/2*quad(lambda x: exp(-3*q*x/2)*(1-x*x), [5*q/8, sqrt(1+q)]) - exp(-mpf(3)/2*q*sqrt(1+q))
    print('limit: F(0)=%s F\'(0)=%s F\'\'(0)=%s F(-1)=%s F(8/5)=%s' % (nstr(Fi(mpf(0)), 3), nstr(diff(Fi, mpf(0)), 3), nstr(diff(Fi, mpf(0), 2), 5), nstr(Fi(mpf(-1)), 5), nstr(Fi(mpf(8)/5), 5)))
