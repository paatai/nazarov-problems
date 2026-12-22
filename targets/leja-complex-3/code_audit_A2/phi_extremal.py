# Curated by Paata Ivanisvili
# Hostile audit A2 of leja-complex-3 (N162): the two-reference inequality (Lemma 2(i)), own program, evidence only.
# Normal form: base point 0, supporting line = real axis, references -a+ih_a, b+ih_b, node 1+is (t = 1 after scaling; t > 0 by
# reflection), weights b/(a+b), a/(a+b).  Convex h >= 0 with chord slopes in [-T,T]; the four points are on such a graph iff
#   t > b :  h_b <= b s,  (s-h_b)/(1-b) <= T,  0 <= h_a <= T a,   t < b :  b s <= h_b,  (h_b-s)/(b-1) <= T,  0 <= h_a <= T a.
# (1) maximum of Phi/scale over a deterministic grid in (a,b) and an optimization over the heights; scale = min(ab, b) is the
#     size of the main negative term in the proof (xy for x <= 1, y for x > 1), so a negative maximum is a margin, not rounding.
# (2) the critical T for kappa = 1/5.
# (3) the displayed bounds (3.4), (3.5) and the bound of case B are tested separately at random points.
import numpy as np, itertools
rng = np.random.default_rng(12)
KAP = 0.2

def Phi(a, b, ha, hb, s):
    z = 1+1j*s
    with np.errstate(divide='ignore'):
        return (b*np.log(np.abs(z+a-1j*ha))+a*np.log(np.abs(z-b-1j*hb)))/(a+b)-np.log(np.abs(z))

def max_over_heights(a, b, T, m=13):
    """a, b arrays; grid in s and in the relative position of h_b, h_a in their admissible intervals (all constraints linear)."""
    best = np.full(a.shape, -np.inf)
    u = np.linspace(0, 1, m)
    for us, ub, ua in itertools.product(u, u, (0.0, 0.25, 0.5, 0.75, 1.0)):
        s = T*us
        with np.errstate(divide='ignore', invalid='ignore'):
            lo = np.where(b < 1, np.maximum(0, s-T*(1-b)), b*s)
            hi = np.where(b < 1, b*s, np.minimum(T*b, s+T*(b-1)))
        hb = lo+(hi-lo)*ub
        best = np.maximum(best, Phi(a, b, T*a*ua, hb, s))
    return best

def table(T):
    la = np.concatenate([np.linspace(-9, -3, 25), np.linspace(-3, 3, 121), np.linspace(3, 9, 25)])
    lb = np.concatenate([np.linspace(-9, -3, 25), np.linspace(-3, np.log10(0.999), 120),
                         np.log10(np.linspace(0.99, np.exp(KAP), 60))])
    A, B = np.meshgrid(10**la, 10**lb, indexing='ij')
    A, B = A.ravel(), B.ravel()
    keep = np.abs(B-1) > 1e-9
    A, B = A[keep], B[keep]
    P = max_over_heights(A, B, T)
    scale = np.minimum(A*B, B)
    # below 1e-9 rounding dominates: use only cells with scale > 1e-9
    ok = scale > 1e-9
    r = P[ok]/scale[ok]; k = np.argmax(r)
    return r[k], A[ok][k], B[ok][k], P[ok].max()

print("(1) max over (a,b) of max_h Phi/min(ab,b)  [t = 1; negative = Lemma 2(i) holds with a margin]")
for T in (0.0, 1/6, 0.3, 0.5, 0.7):
    r = table(T)
    print("  T = %.4f : %.4f   at a = %.3g, b = %.3g;   max Phi = %.2e" % ((T,)+r), flush=True)
print("(2) critical slope for kappa = 1/5 (bisection in T on the sign of the maximum)")
lo, hi = 0.7, 1.0
for _ in range(9):
    mid = (lo+hi)/2
    if table(mid)[0] <= 0: lo = mid
    else: hi = mid
print("  T_crit in [%.4f, %.4f]" % (lo, hi), flush=True)

print("(3) displayed inequalities of the proof at 4*10^6 random points, T = 1/6: max(left - right)/scale")
T = 1/6; N = 4000000
a = 10**rng.uniform(-4, 4, N); s = T*rng.beta(.5, .5, N); ua = rng.beta(.5, .5, N); ub = rng.beta(.5, .5, N)
f = lambda v: .5*np.log1p(v*v)
# case A
b = np.minimum(10**rng.uniform(-4, 0, N), 1-1e-9)
lo = np.maximum(0, s-T*(1-b)); hb = lo+(b*s-lo)*ub; ha = T*a*ua
sm = (s-ha)/(1+a); sp = (s-hb)/(1-b)
al, be = b/(a+b), a/(a+b)
Psi = al*f(sm)+be*f(sp)-f(s); Phi0 = al*np.log1p(a)+be*np.log1p(-b)
B34 = T*T*a*b*(1/(1+a)+2/(1+a)**2+b/(2*(a+b))); B35 = -a*b*(a/(1+a)+b)/(2*(a+b)); sc = np.minimum(a*b, b)
print("  case A: slopes in range %s;  Psi - (3.4): %.2e;  Phi0 - (3.5): %.2e;  (3.4)+(3.5): %.4f;  Phi: %.4f"
      % (bool((np.abs(sm) <= T+1e-12).all() and (sp <= T+1e-9).all() and (sp >= s-1e-9).all()),
         ((Psi-B34)/sc).max(), ((Phi0-B35)/sc).max(), ((B34+B35)/sc).max(), ((Psi+Phi0)/sc).max()))
first = al*(sm-s)+be*(sp-s); exact = (a*b/(a+b))*((a+b)*(sp-hb/b)-(hb/b+ha/a))/(1+a)
print("  exact cancellation in the first-order term: max |difference|/scale = %.1e" % (np.abs(first-exact)/sc).max())
# case B
b = np.exp(KAP*rng.uniform(0, 1, N))*(1+1e-9)
hi = np.minimum(T*b, s+T*(b-1)); hb = b*s+(hi-b*s)*ub
sm = (s-ha)/(1+a); sp = (hb-s)/(b-1); al, be = b/(a+b), a/(a+b)
Psi = al*f(sm)+be*f(sp)-f(s); Phi0 = al*np.log1p(a)+be*np.log(b-1)
print("  case B: max (Psi/beta) = %.4f (bound 0.035), max (Phi0/beta) = %.4f (bound -0.28), max Phi/beta = %.4f"
      % ((Psi/be).max(), (Phi0/be).max(), ((Psi+Phi0)/be).max()))
