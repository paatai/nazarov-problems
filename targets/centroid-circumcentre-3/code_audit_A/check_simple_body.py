# Optional simplification of Proposition 4 (iii) (the auditor's): Q = {(xi,y): xi in P, y >= 0, |xi|^2+y^2 <= 1}, P the regular triangle inscribed in the unit circle.
# diam Q = sqrt 3 exactly: |x-x'|^2 <= 2-2<xi,xi'>-2yy' <= 2+1, because <xi,xi'> >= -1/2 on PxP (bilinear, so the minimum is attained at vertices).
# int_Q y^q = 6/((q+1)(q+3)) * int_0^{pi/3} [1-(1-1/(4cos^2 f))^((q+3)/2)] df.   Rigorous lower/upper Riemann sums: the integrand is monotone (increasing) in f.
from flint import arb, acb, ctx
ctx.prec = 80
def J(p, n=4000):   # enclosure of int_0^{pi/3} [1-(1-1/(4cos^2 f))^p] df by monotonicity
    h = arb.pi()/3/n; g = lambda i: 1-(1-1/(4*(h*i).cos()**2)).max(arb(0))**p if i < n else arb(1); v = [g(i) for i in range(n+1)]; lo = sum(v[:-1], arb(0))*h; hi = sum(v[1:], arb(0))*h; return lo, hi
def ratio_lower(d):
    q = d-2; a = J(arb(q+3)/2)[0]*6/((q+1)*(q+3)); q = d-3; b = J(arb(q+3)/2)[1]*6/((q+1)*(q+3)); return a/b
def Y(d, g):
    h = (d+1)*g/d; a0 = h.acos(); return acb.integral(lambda a, _: (a.cos()-g)*a.cos()**(d-2)*a.sin()**2, acb(0), acb(a0)).real-h**d/((d-1)*d*(d+1))
S3 = arb(3).sqrt()
for d in range(5, 24):
    r = ratio_lower(d); g = 2*r/S3; h = (d+1)*g/d; assert h > 1 or Y(d, arb(g.lower())) < 0, d
    if d in (5, 6, 7, 19, 23): print('d=%2d  lower bound for Delta_d: %s' % (d, (r/S3).str(6)))
assert ratio_lower(23) > S3/2; print('Delta_d > c_d/2 for 5 <= d <= 23 and r_23 > sqrt(3)/2, so for all d >= 5: verified with the simple body')
