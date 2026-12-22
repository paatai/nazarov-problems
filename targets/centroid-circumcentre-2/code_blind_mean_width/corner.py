# Curated by Paata Ivanisvili
# Theorem 1, the corner t in [0.95,1): the numbers in the elementary argument (report, Step 5), ball arithmetic.
# eps = 1-t <= 0.05, beta^2 = 1-t^2.  All constants are upper bounds, except bm, L0 (lower bounds).  Claim: (a+n) beta0 < bm.
from flint import arb, ctx
ctx.prec = 80
def corner(d=None, d0=None):                     # one dimension d, or all d >= d0
    D = d or d0; e = arb(5)/100; b2 = e*(2-e); b0 = b2.sqrt(); G0 = arb(D-1)/(D+1)
    s1 = 4*e/(D+1-e)                                                       # 4(s-1)
    L0 = 2*(1-e*((arb(D)**2-1)/(2*arb(D)**2) if d else arb(1)/2)).sqrt()     # L >= L0
    a = (s1+2*(2-L0))/b2                                                      # E0 <= a beta^2 (E0/eps is increasing in eps, beta^2/eps decreasing)
    bm = arb(D-1)/(2*D); Gm = G0*(1+s1/4) if d else 1+s1/4; bp = Gm/(1+2*(1-e)*Gm+Gm*Gm).sqrt()      # bm beta <= dist <= bp beta
    m = 2*bp*(a*(1+a*b2/4)).sqrt()+a*(1+a*b2/4); n = 2/L0*m
    for _ in range(12): H2 = a*a+2*a*n; n = (2*bp*H2.sqrt()*b0+H2*b2)/(L0-n*b2)
    return bool((a+n)*b0 < bm), (a+n)*b0, bm
if __name__ == '__main__':
    for d in range(4, 20): r = corner(d); print('d = %d: %s, %.4f < %.4f' % (d, 'OK' if r[0] else 'FAILS', float(r[1]), float(r[2])))
    r = corner(d0=20); print('all d >= 20: %s, %.4f < %.4f' % ('OK' if r[0] else 'FAILS', float(r[1]), float(r[2])))
