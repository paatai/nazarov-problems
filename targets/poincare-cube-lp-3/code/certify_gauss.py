# Curated by Paata Ivanisvili
# Rigorous certificate (ball arithmetic, python-flint / Arb) for Theorem 2 of constructor_A.md:
#   phi(x) = sign(x) (1-(1+a|x|)^(1-k)) / (a(k-1)),  a = 2686/10000, k = 2326/100,
#   R(p) = int|phi'|^p dgamma / int|phi|^p dgamma < 1   for all p in [P0, P1].
# N(p) = int_0^inf (1+ax)^(-kp) e^{-x^2/2} dx and D(p) = int_0^inf phi^p e^{-x^2/2} dx are nonincreasing in p
# (0 < phi' <= 1 and 0 <= phi < 1/(a(k-1)) < 1), so R(p) <= N(p_j)/D(p_{j+1}) on [p_j, p_{j+1}].
# Usage: python3 certify_gauss.py [P0 P1]   (exact decimals; default 1 and 1.1155)
import sys
from flint import arb, acb, ctx, fmpq
ctx.prec = 100
a = arb(fmpq(2686, 10000)); k = arb(fmpq(2326, 100))
X = arb(12); delta = arb(fmpq(1, 10**8))
nan = acb('nan')

def N(p):
    def f(x, analytic):
        w = 1 + a*x
        if analytic and not (w.real > 0): return nan
        return w**(-k*p) * (-x*x/2).exp()
    I = acb.integral(f, 0, X).real
    tail = (-X*X/2).exp()/X                                 # (1+ax)^(-kp) <= 1 on [X, inf)
    return I + arb(0, 1)*tail/2 + tail/2                    # I + [0, tail]

def D(p):
    def f(x, analytic):
        w = 1 + a*x
        if analytic and not (w.real > 0): return nan
        base = (1 - w**(1-k))/(a*(k-1))
        if analytic and not (base.real > 0): return nan
        return base**p * (-x*x/2).exp()
    I = acb.integral(f, delta, X).real
    head = delta**(p+1)/(p+1)                               # 0 <= phi(x) <= x on [0, delta]
    sup_phi = 1/(a*(k-1))
    tail = sup_phi**p*(-X*X/2).exp()/X
    return I + (head + tail)/2 + arb(0, 1)*(head + tail)/2  # I + [0, head + tail]

def certify(P0, P1, h0=fmpq(1, 200)):
    stack = [(P0, P1)]; done = []; worst = arb(0)
    while stack:
        lo, hi = stack.pop()
        if hi - lo > h0:
            mid = (lo + hi)/2; stack += [(mid, hi), (lo, mid)]; continue
        b = N(arb(lo))/D(arb(hi))
        if b < 1:
            done.append((lo, hi, b))
        else:
            if hi - lo < fmpq(1, 10**9): raise SystemExit('FAILED near p = %s' % lo)
            mid = (lo + hi)/2; stack += [(mid, hi), (lo, mid)]
    return sorted(done, key=lambda t: t[0])

if __name__ == '__main__':
    P0 = fmpq(*[int(s) for s in (sys.argv[1] if len(sys.argv) > 1 else '1/1').split('/')]) if len(sys.argv) > 1 and '/' in sys.argv[1] else fmpq(int(round(float(sys.argv[1])*10**6)), 10**6) if len(sys.argv) > 1 else fmpq(1)
    P1 = fmpq(int(round(float(sys.argv[2])*10**6)), 10**6) if len(sys.argv) > 2 else fmpq(11155, 10000)
    res = certify(P0, P1)
    print('Certified: R(p) < 1 for every p in [%s, %s], using %d intervals.' % (P0, P1, len(res)))
    for lo, hi, b in res[-5:]:
        print('  [%s, %s]: N(lo)/D(hi) = %s' % (lo, hi, b.str(12)))
    print('  first interval [%s, %s]: bound %s' % (res[0][0], res[0][1], res[0][2].str(12)))
