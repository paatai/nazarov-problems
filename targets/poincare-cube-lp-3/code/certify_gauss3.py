# Curated by Paata Ivanisvili
# Rigorous certificate (python-flint / Arb) for Theorem 2': the odd phi with
#   phi'(x) = (1+a|x|)^(-k) (1+b|x|),  a = 8384/10000, k = 11642/1000, b = 43845/10000  (b <= k a, so 0 < phi' <= 1),
# has int|phi'|^p dgamma < int|phi|^p dgamma for all p in [P0, P1]. Same method as certify_gauss.py.
# Usage: python3 certify_gauss3.py [P0 P1] (decimals; default 1 and 1.115575)
import sys
from flint import arb, acb, ctx, fmpq
ctx.prec = 120
a = arb(fmpq(8384, 10000)); k = arb(fmpq(11642, 1000)); b = arb(fmpq(43845, 10000))
X = arb(12); delta = arb(fmpq(1, 10**8)); nan = acb('nan')
assert b < k*a                                                     # Bernoulli: 1 + b x <= (1 + a x)^k, so phi' <= 1
phi_inf = (b/a)/(a*(k-2)) + (1-b/a)/(a*(k-1))                    # sup of phi (phi increasing)
assert phi_inf < 1 and phi_inf > 0
def phi(x):
    w = 1 + a*x
    return (b/a)*(1 - w**(2-k))/(a*(k-2)) + (1 - b/a)*(1 - w**(1-k))/(a*(k-1))
def N(p):
    def f(x, analytic):
        w = 1 + a*x; v = 1 + b*x
        if analytic and not (w.real > 0 and v.real > 0): return nan
        return w**(-k*p) * v**p * (-x*x/2).exp()
    tail = (-X*X/2).exp()/X
    return acb.integral(f, 0, X).real + (1 + arb(0, 1))*tail/2
def D(p):
    def f(x, analytic):
        w = 1 + a*x
        if analytic and not (w.real > 0): return nan
        base = phi(x)
        if analytic and not (base.real > 0): return nan
        return base**p * (-x*x/2).exp()
    head = delta**(p+1)/(p+1); tail = phi_inf**p*(-X*X/2).exp()/X
    return acb.integral(f, delta, X).real + (1 + arb(0, 1))*(head + tail)/2
def certify(P0, P1, h0=fmpq(1, 200)):
    stack = [(P0, P1)]; done = []
    while stack:
        lo, hi = stack.pop()
        if hi - lo > h0:
            mid = (lo + hi)/2; stack += [(mid, hi), (lo, mid)]; continue
        bd = N(arb(lo))/D(arb(hi))
        if bd < 1: done.append((lo, hi, bd))
        else:
            if hi - lo < fmpq(1, 10**10): raise SystemExit('FAILED near p = %s' % lo)
            mid = (lo + hi)/2; stack += [(mid, hi), (lo, mid)]
    return sorted(done, key=lambda t: t[0])
if __name__ == '__main__':
    P0 = fmpq(int(round(float(sys.argv[1])*10**6)), 10**6) if len(sys.argv) > 1 else fmpq(1)
    P1 = fmpq(int(round(float(sys.argv[2])*10**6)), 10**6) if len(sys.argv) > 2 else fmpq(1115575, 10**6)
    res = certify(P0, P1)
    print('sup phi = %s;  b < k a checked' % phi_inf.str(10))
    print('Certified: R(p) < 1 for every p in [%s, %s], using %d intervals.' % (P0, P1, len(res)))
    for lo, hi, bd in res[-4:]: print('  [%s, %s]: N(lo)/D(hi) = %s' % (lo, hi, bd.str(12)))
    print('  first interval [%s, %s]: bound %s' % (res[0][0], res[0][1], res[0][2].str(12)))
