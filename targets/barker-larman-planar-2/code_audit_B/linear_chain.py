# Curated by Paata Ivanisvili
# Audit B: many consecutive stages for the LINEARISED problem (E_{j+1} = -L_j[E_j] on 1-periodic functions, exact formulas (6.9)-(6.11)
# of the audited text, no orbit computation), in high precision.  Question: do the losses of derivatives of ALL stages together stay
# controlled by zeta_j -> 0?  Printed: the factor sup|E_{j+1}'|/sup|E_j'|, the same divided by zeta at the place of the correction,
# and the amplitude-weighted mean frequency (it must grow only polynomially in j, while zeta_j decays geometrically).
# usage: linear_chain.py delta zeta0 stages c M bits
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
    s = max(abs(fl(e)) for e in En); E = [m(e/arb(s)) for e in En]; prev = dn/s; X += 10
