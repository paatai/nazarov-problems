# Curated by Paata Ivanisvili
# N121 audit DO2: (3/4) int T^4/int T^3 for the admissible T of Section 5 (d=4), and c_4/2 from the equation of the sheet; ball arithmetic
from flint import arb, acb, ctx, fmpq
ctx.prec = 200
w0 = arb(fmpq(37,150)); a = ((1-w0)/w0).sqrt()
# int w^2(1-w)^2 exact primitive; int (w(1-w))^(3/2) with w=(1+sin x)/2: ((cos x)/2)^3 * cos x/2 dx = cos^4 x/16 dx
P = lambda w: w**3/3 - w**4/2 + w**5/5
I4 = 2*(a**4*w0**5/5 + P(arb(1)/2)-P(w0))
x0 = (1-2*w0).asin()                 # w0 = (1-sin x0)/2
prim = lambda x: (3*x/8 + (2*x).sin()/4 + (4*x).sin()/32)/16
I3 = 2*(a**3*w0**4/4 + prim(x0)-prim(arb(0)))
q = arb(3)/4*I4/I3
print('3/4 int T^4/int T^3 =', q, ' > 0.34482:', bool(q > arb(fmpq(34482,100000))))
d = 4
def f(g):
    eta = g*(d+1)/d
    # int_eta^1 (t-g) t^2 sqrt(1-t^2) dt, t = sin x: int (sin^3 - g sin^2) cos^2
    X = eta.asin(); pi2 = arb.pi()/2
    A = lambda x: x.cos()**5/5 - x.cos()**3/3                 # int sin^3 cos^2
    B = lambda x: x/8 - (4*x).sin()/32                        # int sin^2 cos^2
    return (A(pi2)-A(X)) - g*(B(pi2)-B(X)) - eta**d/((d-1)*d*(d+1))
lo, hi = arb('0.6'), arb('0.79')
for _ in range(150):
    m = ((lo+hi)/2).mid()
    if f(m) > 0: lo = m
    elif f(m) < 0: hi = m
    else: break
print('c_4 =', (lo+hi)/2, ' c_4/2 =', (lo+hi)/4, 'f(lo)>0>f(hi):', bool(f(lo) > 0), bool(f(hi) < 0))
