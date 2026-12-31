# Curated by Paata Ivanisvili
# Numerical check of the bounds in Section 8.4 of the paper ("Near e_1", "Near infinity", "Near 0") and of the omitted rings in Section 8.5, for the limit values (7.2).
# Written from the text of the paper only.  Not rigorous: 60 digits, random points.  Usage: python3 check_ends.py <folder data> <number of points>
import sys, random
from mpmath import mp, mpf, exp, log, cos, sin, pi, sqrt
mp.dps = 60; D, NP = sys.argv[1], int(sys.argv[2]); random.seed(3); U = random.uniform
def K2(X, T, D2, p, q): n0 = p-q; return (X**-p-T**-p)*(X-T)/(2*D2**(q+1))+p/(2*q)*(X**-p+T**-p)/D2**q-n0/(2*q)*(X**-p*T**-q+T**-p*X**-q)
mx = dict(infinity=mpf(0), zeroA=mpf(0), zeroB=mpf(0), kB=mpf(0))
A = [(('0.0399', 1, '2.3'), ('0.0075', '0.6', '0.015'), '1.3333333', '1.3432'), (('0.0438', 1, 3), ('0.0017', '0.21', '0.0055'), '1.3432', '1.3532'), (('0.0438', 1, '1.75'), ('0.00085', '0.09', '0.0089'), '1.3532', '1.3632'), (('0.0352', 1, '0.86'), ('0.0029', '1.17', '0.5'), '1.3632', '1.3712')]
for i in range(NP):
    # near infinity: terms of 2|y|^(2q) K_0(y,zeta) with the factor T^(-p); y = |y|(cos t, sin t w), zeta = (z,h)
    s = mpf(U(4/3, 1.4012)); p, q = (s+1)/2, (3-s)/2; n0 = s-1; R = mpf(10)**U(3.01, 9); za = mpf(10)**U(-6, float(log(R, 10))-3.001); w = mpf(U(-3.1415, 3.1415)); t = mpf(U(0, 3.1415)); z, h = za*cos(w), abs(za*sin(w))
    y1, r2 = R*cos(t), (R*sin(t))**2; X = (y1-1)**2+r2; T = (z-1)**2+h*h; D2 = (y1-z)**2+r2+h*h; v = 1/R; u = za/R; a = 2*u+u*u+2*v+v*v
    val = R**(2*q)*(-(X-T)/(2*D2**(q+1))+p/(2*q)/D2**q-n0/(2*q)*X**-q); mx['infinity'] = max(mx['infinity'], abs(val)/(mpf('0.605')*(a+(u+v)**2)+mpf('0.55')*n0*a))
    # near 0
    rho = mpf(2)**U(-60, -29); h = mpf(10)**U(-18, -3); t = mpf(U(0, 3.1415)); y1, r2 = rho*cos(t), (rho*sin(t))**2; X = (y1-1)**2+r2; T = 1+h*h; D2 = rho**2+h*h; Dd = sqrt(D2)
    c = A[i % 4]; s = mpf(U(float(c[2]), float(c[3]))); p, q = (s+1)/2, (3-s)/2; H = [[mpf(x) for x in c[0]], [mpf(x) for x in c[1]]]; kk = lambda a1, b2: sum(C*((a1-aa)**2+b2+ta)**-q for C, aa, ta in H)/(2*q)
    lam = sum(C*2*q*sqrt((abs(aa)+mpf('0.01'))**2)*(max(abs(aa)-mpf('0.01'), 0)**2+ta)**(-q-1) for C, aa, ta in H)/(2*q); om = (2*kk(0, 0)+p/q)/D2**q-2*p*y1*y1/D2**(q+1)
    mx['zeroA'] = max(mx['zeroA'], abs(K2(X, T, D2, p, q)+(kk(y1, r2)+kk(0, h*h))/D2**q-om)/((mpf('15.1')+2*lam)*Dd**(1-2*q)+mpf('2.05')*(1-q)/q))
    s = mpf(U(1.3712, 1.4012)); p, q = (s+1)/2, (3-s)/2; Q = 2-s; kb = lambda a1, b2: mpf('0.075')*((a1-1)**2+b2+4)**-Q; lb = mpf('0.075')*2*Q*mpf('1.01')*(mpf('0.99')**2+4)**(-Q-1)
    mx['zeroB'] = max(mx['zeroB'], abs(K2(X, T, D2, p, q))/(mpf('1.1')*(2*p+p/q)/D2**q+mpf('2.1')*(1-q)/q)); mx['kB'] = max(mx['kB'], abs(kb(y1, r2)+kb(0, h*h)-2*kb(0, 0))/(2*lb*Dd))
print('largest quotient (left side)/(bound), %d random points for each: ' % NP+', '.join('%s %s' % (k, mp.nstr(v, 5)) for k, v in mx.items()))
# near e_1: B(y) = coefficient of X^(-p) in S_j, B(e_1) = 0 and |B| = O(t)
import os
def load(name):
    L = [[mpf(x) for x in l.split()] for l in open(os.path.join(D, name+'.txt')).read().splitlines()[1:] if l.strip()]; return L
for name in ('cert_a', 'cert_b', 'cert_c', 'cert_d', 'B2_0', 'B2_a', 'B2_b', 'B2_i', 'B3_0', 'B3_a', 'B3_b', 'B3_i'):
    L = load(name); ca = name[0] == 'c'; sm, hw = L[0]; out = []
    if ca: T0, ka, wT, h0, r, wa = L[1]; i = 2; g0 = 1
    else: g0, g1, k0, k1 = L[1]; T0, wT, h0, r, wa = L[2]; i = 3
    n = int(L[i][0]); KM = 2*sum(C*ta**-((3-sm)/2 if ca else 2-sm) for C, aa, ta in L[i+1:i+1+n])/(3-sm if ca else 1); i += 1+n; N = int(L[i][0]); RR = L[i+1:i+1+N]; om = mpf(0)     # KM: upper bound of k(y)+k(0,h)
    for s in (max(sm-hw, mpf(4)/3), sm+hw):
        p, q = (s+1)/2, (3-s)/2; n0 = s-1; de = mpf(0) if ca else 1-s; lam = q if ca else 2-s; as_ = 2*lam-2*de-s/2; R = []
        for ce, dx, b, w in RR:
            z = ce+dx; n2 = z*z+b
            if ce == 0: w *= n2**(-((mpf(3)/2 if ca else mpf(1)/2) if n2 < 1 else 1)*(s-sm)/2)
            R.append((z, b, w))
        R += [(mpf(0), (h0*r**k)**2, wa*(h0*r**k)**as_) for k in range(200)] if wa else []
        def B(y1, r2):
            X = (y1-1)**2+r2; W = y1*y1+r2; a = mpf(0)
            for z, b, w in R: T = (z-1)**2+b; D2 = (y1-z)**2+r2+b; a += w*((X-T)/(2*D2**(q+1))+p/(2*q)/D2**q-n0/(2*q)*T**-q)
            return a-wT/q*T0*(T0**-q-(X+T0)**-q)-g0*n0*(W**((3*s-4)/4)-1)
        f = lambda e, c: (1+e*cos(c), (e*sin(c))**2); e = mpf(10)**-20; out.append((abs(B(mpf(1), mpf(0))), max(abs(B(*f(e, mpf(c)/8*pi)))/e for c in range(9))))
        for reg in (range(3) if wa else ()):     # omitted rings of the second program: i >= 99, in case (B) near 0 i >= 131
            for _ in range(40):
                lo, hi = [(-46.0625 if ca else -100, -0.6875), (-27.6875 if ca else -40, -0.6875), (-0.75, 23.0625 if ca else 40)][reg]; ro = exp(mpf(U(lo, hi))); c = mpf(U(0, 3.1415)); y1 = (1 if reg == 0 else 0)+ro*cos(c); r2 = (ro*sin(c))**2
                X = (y1-1)**2+r2; W = y1*y1+r2; N = X**q if reg == 0 else W**(s/4) if reg == 1 else W**q; a = mpf(0)
                if reg == 2 and X < mpf(1)/4: continue
                for k in range(131 if reg == 1 and not ca else 99, 230): h = h0*r**k; D2 = W+h*h; a += wa*h**as_*(K2(X, 1+h*h, D2, p, q)+KM*(W*h*h)**(de/2)/D2**lam)
                om = max(om, abs(N*a))
    print('%s: |B(e_1)| <= %s, |B|/t for t = 1e-20 at most %s%s' % (name, mp.nstr(max(o[0] for o in out), 3), mp.nstr(max(o[1] for o in out), 5), ', omitted rings change N S by at most %s (240 points)' % mp.nstr(om, 3) if wa else ''), flush=True)
