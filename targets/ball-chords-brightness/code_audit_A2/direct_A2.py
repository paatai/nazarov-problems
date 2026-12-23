# Curated by Paata Ivanisvili
# Hostile audit A2: direct rigorous check of Section 6, Step 2, without the table, without mu and without its monotonicity statements:
#   f_1(a,w) = Q a^2((1+w)/2)^2 + b^4/(4(rho_1+(w-1)rho_3^+)^2) > min{2+2D_1(eta(Q)), U(d_0)}   for all Q >= 4.9, a_Q <= a <= 1, w >= 1,  a_Q = max(4^-eta, d_0), d_0 = 0.2189.
# The same for Step 1 with a >= 4^-eta, as a second proof of 1.05 <= Q <= 4.9 (near Q=1 both bounds are 2+O(eta^2) and boxes are too coarse; Step 1 is a proof there).  Q >= 45 is treated at once: q in [0,45^(-1/2)].
from flint import arb, acb, fmpq, ctx
import time
ctx.prec = 64; R = lambda x, y=1: arb(fmpq(x, y)); L2 = arb(2).log(); d0 = R(2189, 10000).lower(); U0 = ((2-R(2189, 10000))**2+4/arb.pi()*R(2189, 10000)*(2-R(2189, 10000))).upper()
eta = lambda Q: 1-1/Q.sqrt() if Q <= 9 else R(1, 2)+Q/54
D1 = lambda e: acb.integral(lambda t, d: (1-(-2*e*t.log()).exp())**2+acb(e)/2*(1-(-4*e*t.log()).exp()), acb(1), acb(2)).real
def fine(Q0, qlo, qhi, a0, a1, w0, w1, G):                    # lower bound of f_1 for Q >= Q0, q in [qlo,qhi], a in [a0,a1], w in [w0,w1]
    first = Q0*a0*a0*((1+w0)/2)**2
    if first > G: return True
    if w1 is None: return False
    q, a = qlo.union(qhi), a0.union(a1); J = ((2-3*q)*(1-a)-q*a*a/4).upper(); J = J if J > 0 else arb(0); b0 = 2-a1; z = 1-qlo*a0/2+(w1-1)*J/b0; return bool(first+b0**4/(4*z*z) > G)
def slab(Q0, qlo, qhi, amin, G, stat, lim=1e-4):
    wm = arb(int(float((4/(Q0*amin*amin).sqrt()).upper()))+2)
    if not fine(Q0, qlo, qhi, amin, arb(1), wm, None, G): return False
    S = [(amin, arb(1), arb(1), wm)]
    while S:
        a0, a1, w0, w1 = S.pop(); stat[0] += 1
        if fine(Q0, qlo, qhi, a0, a1, w0, w1, G): continue
        if float(a1-a0) < lim and float(w1-w0) < lim: return False
        if float((a1-a0)/a0) > float((w1-w0)/w0): c = ((a0+a1)/2).mid(); S += [(a0, c, w0, w1), (c, a1, w0, w1)]
        else: c = ((w0+w1)/2).mid(); S += [(a0, a1, w0, c), (a0, a1, c, w1)]
    return True
def run(Q0, Qe, use_d0, lim=1e-4):
    n, stat, h, t, beg = 0, [0], 2.0**-5, time.time(), Q0
    while Q0 < Qe:
        while True:
            Q1 = (Q0+arb(h)).mid(); Q1 = Qe if Q1 > Qe else Q1; Q1 = arb(9) if Q0 < 9 and Q1 > 9 else Q1
            am = (-2*L2*eta(Q1)).exp().lower(); G = (2+2*D1(eta(Q1))).upper()
            if use_d0: am = am if am > d0 else d0; G = G if G < U0 else U0
            if slab(Q0, (1/Q1.sqrt()).lower(), (1/Q0.sqrt()).upper(), am, G, stat, lim): break
            h /= 2
            if h < 1e-6: print('FAILED at Q =', Q0); return False
        n += 1; h = min(2*h, 1.0); Q0 = Q1
    print('verified for %s <= Q <= %s: %d slabs, %d boxes, %.1f s' % (beg.str(5, radius=False), Qe.str(5, radius=False), n, stat[0], time.time()-t)); return True
if __name__ == '__main__':
    print('Curated by Paata Ivanisvili\n'); run(R(49, 10).lower(), arb(45), True); st = [0]; print('Q >= 45 (all at once):', 'verified' if slab(arb(45), arb(0), (1/arb(45).sqrt()).upper(), d0, U0, st) else 'FAILED', st[0], 'boxes'); run(R(105, 100).lower(), R(49, 10).upper(), False, 1e-6)
