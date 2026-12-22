# Curated by Paata Ivanisvili
"""Rigorous tables for verify_point (ball arithmetic with 100 bits, python-flint).
Input:  certificate.txt (multipliers), lower_table.txt (planar lower bound), mu_table.txt (one number mu for every interval of rho; every mu>0 is allowed).
Output: nodes.txt   cos, sin of k pi/64 and k pi/128, and the bound 2^-14 for the discretization error (Section 6, step 1);
        tables.txt  for every interval of rho: the data of lower_table.txt, mu, an upper bound of x_max, and lower bounds of log D(mu,k/512)."""
import math
from flint import arb, ctx
ctx.prec = 100
ERRN = 2.0**-14; DA = 2.0**-9; XMAX2 = '2.94'                         # XMAX2: bound for X = x^2 that is used in majorant()
pi = arb.pi(); M0 = (pi*pi/4 - 1).sqrt(); H0 = arb(577)/1000

def dn(a):                                                            # a double <= a
    x = math.nextafter(float(a.mid()) - 2*float(a.rad()), -math.inf)
    while not arb(x) <= a: x = math.nextafter(x, -math.inf)
    return x
def up(a):                                                            # a double >= a
    x = math.nextafter(float(a.mid()) + 2*float(a.rad()), math.inf)
    while not arb(x) >= a: x = math.nextafter(x, math.inf)
    return x
def rows(fn):
    return [l.split() for l in open(fn) if l.strip() and l[0] != '#']

def m_low(d):
    """lower bound for m(d) = h sin(al), al + cos(al) = pi/(2h), h = sqrt(pi^2/4-d^2)"""
    h = (pi*pi/4 - d*d).sqrt(); q = pi/(2*h); lo, hi = 0.0, math.pi/2; qf = float(q.mid())
    for _ in range(45):
        m = (lo + hi)/2
        if m + math.cos(m) < qf - 1e-13: lo = m
        else: hi = m
    al = arb(lo)
    return h*al.sin() if al + al.cos() <= q else None
def xmax_up(r0, r1):
    """upper bound for x_max(rho) of Lemma 2.1(d) on r0 <= rho <= r1"""
    H = H0
    if r0 > 1.0:
        m = m_low(arb(r0))
        if m is not None:
            D = 1/(1/arb(r0)**2 + 1/m**2).sqrt()
            if D > H0: H = D
    v = arb(r1)**2/H**2 - 1
    return up(v.sqrt())

def readcert(fn):
    C = {}
    for a, v in rows(fn):
        k, _, j = a.partition('_'); C.setdefault(k, {})[int(j or 0)] = arb(int(v))/2**22
    return {k: [v.get(i, arb(0)) for i in range(max(v) + 1)] for k, v in C.items()}
def majorant(cert):
    """M with |g| <= M for g = g_0, g_11, g_12, g_22, g_d on the strip cosh(2 Im psi) <= 1.34, for 0.577 <= rho <= M0, X <= XMAX2 (there Re(1+X cos^2 psi) >= 1/2);
    then the bound for ||(g-p_N)'||_2 on (0,pi) and for |<g>-<p_N>|"""
    X = arb(XMAX2); ch = arb('1.34'); re = 1 - (X/2)*(ch - 1); assert re >= arb('0.5')
    K = (1 + ch)/2                                                    # bound for |cos^2|, |sin^2|, |sin cos|
    i = 1/re.sqrt(); s2 = 1 + X*K; s = s2.sqrt(); a2 = X*K            # bounds for 1/|s|, |s^2|, |s|, |a^2| ; |1/(1+s)| <= 1 because Re s > 0
    T = arb('0.4231'); rho = arb('1.2115')
    P = lambda a: sum((abs(c)*T**k for k, c in enumerate(a)), arb(0))
    dP = lambda a: P([k*c for k, c in enumerate(a)][1:] or [arb(0)])
    ddP = lambda a: P([k*(k - 1)*c for k, c in enumerate(a)][2:] or [arb(0)])
    k1 = K*i; k3 = K*(1 + s + s2)*i**3
    g0 = rho*(K*(2 + 3*a2)*i + 2*K) + abs(cert['c2'][0])*rho*K; al = rho*(k3 + K*i**3); be = 2*rho*K*(i + i**3); ga = arb(0); gd = rho*k3
    for m, key, km in ((1, 'h1', k1), (3, 'h3', k3)):
        h = P(cert[key]); hy = rho*dP(cert[key]); g0 += hy*a2*km + h*(s2*km + m*K*i**m); al += h*(km + m*K*i**(m + 2))
    for m in (0, 1, 3):
        for j in (1, 2):
            if f'h{m}{j}' not in cert: continue
            c = cert[f'h{m}{j}']; h = P(c); hy = rho*dP(c); B = X**(j - 1)*K**j; im = i**m; s2m = {0: s2, 1: s, 3: i}[m]
            g0 += B*(hy*a2*im + h*(s2m + 6*a2*im)); al += h*B*im*(1 + m*a2*i*i); be += 2*j*h*K*(X*K)**(j - 1)*im
    F1 = rho*dP(cert['F']); F2 = rho*(dP(cert['F']) + rho*ddP(cert['F']))
    g0 += (F2 + 3*F1)*X*K*K + F1*K; be += 4*F1*K; ga += F1*K
    M = g0 + gd + 3*K*(al + be + ga)
    q = 1/(ch + (ch*ch - 1).sqrt())                                   # the Fourier coefficients of g are at most M q^|m|
    e = 4*M*q**32*(32/(1 - q) + q/(1 - q)**2) + 256*M*q**33/((1 - q)*(1 - q**64))      # frequencies >= 32, and aliasing
    return M, q, e*pi.sqrt() + 2*M*q**64/(1 - q**64)

def Dtable(mu, K):
    """lower bounds of log D(mu,k DA), k<K, D(mu,a) = mu int_{-pi/2}^{pi/2} exp(mu cos t) cos t dt + 2 int_0^a sinh(mu z/sqrt(1+z^2)) dz:
    partial sums of the power series (positive terms), left Riemann sums (increasing integrand)"""
    W = [pi, arb(2)]                                                  # W[m] = int cos^m
    for m in range(2, 42): W.append(W[m - 2]*(m - 1)/m)
    mu = arb(mu); D = arb(0); c = mu
    for k in range(40): D += c*W[k + 1]; c = c*mu/(k + 1)
    out = [dn(D.log())]
    for k in range(1, K):
        z = arb(DA)*(k - 1); D += 2*arb(DA)*(mu*z/(1 + z*z).sqrt()).sinh(); out.append(dn(D.log()))
    return out

if __name__ == '__main__':
    M, q, e = majorant(readcert('certificate.txt'))
    print('majorant %.1f, q = %.4f, discretization error <= %.3e' % (float(M.mid()), float(q.mid()), float(e.mid()))); assert e < ERRN
    with open('nodes.txt', 'w') as f:
        for n, top in ((64, 129), (128, 256)):
            for k in range(top):
                c = (pi*k/n).cos(); s = (pi*k/n).sin(); f.write('%r %r %r %r\n' % (dn(c), up(c), dn(s), up(s)))
        f.write('%r\n' % ERRN)
    R = [tuple(map(float, r)) for r in rows('lower_table.txt')]; MU = [float(r[0]) for r in rows('mu_table.txt')]
    assert arb(R[0][0]) <= H0 and arb(R[-1][1]) >= M0 and all(R[i][1] == R[i + 1][0] for i in range(len(R) - 1)) and len(MU) == len(R) and min(MU) > 0
    xm = [xmax_up(r[0], r[1]) for r in R]; assert arb(max(xm))**2 <= arb(XMAX2); K = int(1.73/DA) + 1; assert max(xm) <= (K - 1)*DA
    with open('tables.txt', 'w') as f:
        f.write('%d %d %r\n' % (len(R), K, DA))
        for (r0, r1, c, l, s), mu, x in zip(R, MU, xm):
            f.write('%r %r %r %r %r %r %r\n' % (r0, r1, c, l, s, mu, x) + ' '.join('%r' % v for v in Dtable(mu, K)) + '\n')
    print('intervals %d, largest x_max %.5f' % (len(R), max(xm)))
