# Curated by Paata Ivanisvili
# Audit B: many consecutive stages for the LINEARISED problem (E_{j+1} = -L_j[E_j] on 1-periodic functions, exact formulas (6.9)-(6.11)
# of the audited text, no orbit computation), in high precision.  Question: do the losses of derivatives of ALL stages together stay
# controlled by zeta_j -> 0?  Printed: the factor sup|E_{j+1}'|/sup|E_j'|, the same divided by zeta at the place of the correction,
# and the amplitude-weighted mean frequency (it must grow only polynomially in j, while zeta_j decays geometrically).
# With GEV=1 (last argument) also the Gevrey norm of (4.1) is followed, through its majorant sum |C_k| 2 pi k I_0(2 rho sqrt(2 pi k)) for E',
# with the shrinking radii (7.1), rho_*=0.2: printed is C_j = ||E_{j+1}'||_{rho_{j+1}} Delta_j^4/(zeta_j ||E_j'||_{rho_j}), which by (6.1) must be bounded.
# usage: linear_chain.py delta zeta0 stages c M bits [GEV]
import sys, math
from flint import arb, acb, acb_poly, ctx
from local import Local, m
d = sys.argv[1]; z0 = float(sys.argv[2]); NST = int(sys.argv[3]); c = int(sys.argv[4]); M = int(sys.argv[5]); BITS = int(sys.argv[6])
L = Local(d, N=40, bits=BITS); fl = lambda x: float(x.mid()); pi = arb.pi(); zero = arb(0); kap = m(L.kap)
W = arb('0.2')
def hh(t): return (-1/t).exp() if fl(t) > 0 else zero
def step(t):
    if fl(t) <= 0: return zero
    if fl(t) >= 1: return arb(1)
    a = hh(t); b = hh(1 - t); return m(a/(a + b))
def chi(t): return step((t + W)/(2*W)) - step((t - 1 + W)/(2*W))
GL = []
for i in range(5):
    q, w = arb.legendre_p_root(5, i, weight=True); GL.append((m((1 + q)/2), m(w/2)))
def coef(E):
    F = acb.dft([acb(e) for e in E]); return [acb(0)] + [acb(m(F[k].real), m(F[k].imag))*2/M for k in range(1, M//2)]
X = arb(int(-math.log(z0)/fl(kap)) + 1)
E = [m((2*pi*i/M).sin()) for i in range(M)]; tot = 0.0; prev = None
print('delta=%s c=%+d kappa=%.4f, start zeta=%.3e, %d nodes, %d bits, stages 10 units apart' % (d, c, fl(kap), fl((-kap*X).exp()), M, BITS))
GEV = len(sys.argv) > 7
def I0(x):   # modified Bessel function by its series
    q = m(x*x/4); t = arb(1); r = arb(1); n = 1
    while fl(t) > 1e-20*fl(r): t = m(t*q/(n*n)); r += t; n += 1
    return m(r)
def gev(C, rho): return sum(((m(q.real)**2 + m(q.imag)**2).sqrt()*2*pi*k*I0(2*arb(rho)*(2*pi*k).sqrt()) for k, q in enumerate(C) if k), zero)
RS = 0.2; rad = RS; Dl = lambda j: RS/8*fl(kap)/(1 + fl(kap)*j)**2; gprev = None
def supd(C): 
    P = acb_poly([q*acb(0, 2*pi*k) for k, q in enumerate(C)]); return max(abs(fl(P(acb(0, 2*pi*i/M).exp()).real)) for i in range(M))
for j in range(NST):
    C = coef(E); P = acb_poly(C); ev = lambda s: m(P(acb(0, 2*pi*(s - X)).exp()).real); ds = supd(C) if prev is None else prev
    num = zero; den = zero; nq = 600
    for i in range(1, nq):
        t = X + 1 - W + (1 + 2*W)*arb(i)/nq; w = m(chi(t - X - 1)/L.a1x(t + 4, c)); num += w*ev(t); den += w
    cE = m(-num/den)
    def dbh(s):
        t = s - 5; tt = fl(t - X - 1)
        return m(chi(t - X - 1)*(ev(t) + cE)/L.a1x(t + 4, c)) if -0.2 < tt < 1.2 else zero
    En = []
    for n in range(M):
        r = zero
        for i in range(4, 8):
            p = X + 1 + arb(n)/M + i - 1
            if not (4.7 < fl(p - X) < 7.3 + 0.1): continue
            A = L.a1x(p, c); T = L.theta(p, c); base = dbh(p + 1)
            r += A*sum((w*(dbh(p + 1 + T + q*A) - base) for q, w in GL), zero)
        En.append(m(-r))
    mean = m(sum(En, zero)/M); En = [m(e - mean) for e in En]
    C2 = coef(En); dn = supd(C2); am = [abs(complex(q)) if abs(complex(q)) > 0 else 0.0 for q in C2]
    mk = sum(k*a for k, a in enumerate(am))/sum(am); tail = max(am[-M//20:])/max(am)
    zb = fl((-kap*(X + 6)).exp()); fac = dn/ds; tot += math.log10(fac)
    print('stage %2d zeta_b=%.2e  factor %.3e  factor/zeta_b=%8.2f  mean frequency after %7.2f  relative tail %.1e  log10(total factor)=%.2f' % (j, zb, fac, fac/zb, mk, tail, tot), flush=True)
    if GEV:
        g0 = gev(C, rad); r1 = rad - Dl(j); g1 = gev(C2, r1); z = fl((-kap*X).exp()); D4 = Dl(j)**4
        print('          radius %.4f -> %.4f, Delta=%.2e: norm factor %.3e, norm factor/zeta_j %.2f, C_j=%.3e' % (rad, r1, Dl(j), fl(g1/g0), fl(g1/g0)/z, fl(g1/g0)/z*D4), flush=True); rad = r1
    s = max(abs(fl(e)) for e in En); E = [m(e/arb(s)) for e in En]; prev = dn/s; X += 10
