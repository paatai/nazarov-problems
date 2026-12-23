# Curated by Paata Ivanisvili
# Second verification that the certificates cover all parameters (c,v,w) of a normalized solution (adaptive subdivision, ball arithmetic of python-flint).
#   usage: python3 second_cover.py second_verify_n5.txt > second_cover_n5.txt        (only certificates that second_verify.py has verified are used)
# In the comments v0 stands for the parameter v of the paper, and Q for the function q in (5.2).
# Region: 1 <= c <= sqrt((n+1)(n+2)/6), 1 <= v0 <= sqrt((n+2)/3), 0 <= w <= (n-1)/3.  This contains all solutions:
#   r <= min h <= 1 with V_sharp <= 1/3 gives (1+w) v0^2 <= (n+2)/3;  c <= max h <= R and min h <= 1 give c <= (V_sharp/V_flat)^(1/2) <= ((1/3)/V_flat(1/n))^(1/2).
# A box is finished if it is empty (reasons a-f) or if ONE certificate has [c1,c2] containing its c-interval, r_cert <= r, R_cert >= R on the whole box:
#   a: v0 > c^n   b: I = kappa_n v0/(2 kappa_{n-1} c) outside [1/n,1]   c: r > 1   d: R < c   e: E rho^{n+2} = (1+w) v0^3 larger than its maximum for given E rho^{n-1}=1, E rho^n = v0, rho <= R
#   f: v0 > R (impossible because E rho^n <= R E rho^{n-1} = R)
# Reason (e) is also used with the simpler bound E rho^{n+2} <= R^3 E rho^{n-1} = R^3.
# The maximum in (e) is bounded by duality: Q(x) = A + B x^{n-1} + C x^n - x^{n+2} >= 0 on [0,R], double zero at xi, zero at R; here Q >= 0 is
# proved again for every polynomial that is used, by exact division: Q = (x-xi)^2 (R-x) S(x) with S having only positive coefficients.
import sys, re, time, math
from fractions import Fraction
from flint import arb, fmpq, fmpq_poly, ctx
ctx.prec = 100

def kap(m): return arb.pi()**(arb(m)/2)/(arb(m)/2+1).gamma()
def lo(x): return x.lower()
def up(x): return x.upper()
def fq(x): f = Fraction(x); return fmpq(f.numerator, f.denominator)

class Geo:
    def __init__(s, n):
        s.n = n; s.k = kap(n)/(2*kap(n-1)); s.bin = [math.comb(n-1, j) for j in range(n)]
        s.beta = [fmpq(math.factorial(j+2)*math.factorial(n-1-j), math.factorial(n+2)) for j in range(n)]
        s.co = [arb(s.bin[j]*s.beta[j]) for j in range(n)]
    def Vflat(s, I):                       # value at the number I (arb), g = 1 on [0,a], linear to 0 at 1
        n = s.n; a = (n*I-1)/(n-1); u = 1-a
        return (a**3/3+u*(a*a/n+2*a*u/(n*(n+1))+2*u*u/(n*(n+1)*(n+2))))/I
    def Vsharp_upper(s, I):                # upper bound of V_sharp on [1/n, I]
        n = s.n
        if not I < 1: return arb(1)/3
        J = float(I); a, b = 0., 1.
        for _ in range(50):
            m = .5*(a+b); t = 0.
            for _j in range(n): t = t*m+1
            if t/n >= J: b = m
            else: a = m
        x = arb(min(1., b+1e-13)); I0 = I2 = arb(0); p = arb(1)
        for j in range(n): I0 += p; I2 += p*s.co[j]; p *= x
        I0 = I0/n
        return up(I2/I0) if I0 >= I else arb(1)/3
    def rR(s, c1, c2, v1, v2, w1, w2):     # lower bound for r, upper bound for R on the box; None if I is outside [1/n,1]
        n = s.n; I2 = up(s.k*v2/arb(c1)); I1 = lo(s.k*v1/arb(c2))
        if I2*n < 1 or I1 > 1: return None
        I1 = I1 if I1*n > 1 else arb(fmpq(1, n))
        r2 = (1+arb(w1))*arb(v1)**2/((n+2)*s.Vsharp_upper(I2)); R2 = (1+arb(w2))*arb(v2)**2/((n+2)*s.Vflat(I1))
        return lo(r2.sqrt()), up(R2.sqrt())
    def moment_max(s, R, v2):              # upper bound of E rho^{n+2} for rho <= R, E rho^{n-1} = 1, E rho^n <= v2
        m, t = s.dual(R, v2), up(R**3); return t if m is None or t < m else m
    def dual(s, R, v2):                    # the bound by duality; None if it is not available
        a, b, d = s.n-1, s.n, s.n+2; Rf = float(R)*(1+1e-14); v = float(v2)
        f = lambda x: x**b+(1-x**a)/(Rf**a-x**a)*(Rf**b-x**b)-v
        if Rf <= 1+1e-9: return None
        p, m = 0., min(1., Rf)             # f decreasing from f(0) = R-v (mass at 0 and R) to f(1) = 1-v
        if f(0.) <= 0: return None
        for _ in range(45):
            t = .5*(p+m)
            if f(t) > 0: p = t
            else: m = t
        xi = round(p, 7)
        if not 0.01 < xi < Rf*(1-1e-4): return None
        x, r = fq(xi), fq(math.ceil(Rf*2**20)/2**20)
        if not arb(r) >= R: return None
        C = (r**d-x**d-fmpq(d, a)*x**(d-a)*(r**a-x**a))/(r**b-x**b-fmpq(b, a)*x**(b-a)*(r**a-x**a)); B = (d*x**(d-a)-b*C*x**(b-a))/a; A = x**d-B*x**a-C*x**b
        co = [fmpq(0)]*(d+1); co[0] = A; co[a] = B; co[b] = C; co[d] = fmpq(-1); X = fmpq_poly([0, 1])
        S, rem = divmod(fmpq_poly(co), (X-x)*(X-x)*(r-X))
        if rem != 0 or min(S.coeffs()) < 0 or not C > 0: return None
        return arb(A+B+C*fq(v2))

def cover(n, certs, tol=2e-4, verbose=True):
    G = Geo(n); ends = sorted(set([x[0] for x in certs]+[x[1] for x in certs])); cmax = math.sqrt((n+1)*(n+2)/6)*(1+1e-12)
    assert ends[0] == 1.0
    vmax = math.sqrt((n+2)/3)*(1+1e-12); wmax = (n-1)/3*(1+1e-12); grid = [e for e in ends if e < cmax]+[cmax]
    cnt = dict(boxes=0, cover=0, a=0, b=0, c=0, d=0, e=0, f=0); used = set(); bad = []; cneed = 1.0; rmin, Rmax = 9., 0.
    for c1, c2 in zip(grid[:-1], grid[1:]):
        st = [(c1, c2, 1.0, vmax, 0.0, wmax)]; S = [(i, x) for i, x in enumerate(certs) if x[0] <= c1 and x[1] >= c2]
        while st:
            B = st.pop(); a1, a2, v1, v2, w1, w2 = B; cnt['boxes'] += 1
            if arb(v1) > arb(a2)**n: cnt['a'] += 1; continue
            t = G.rR(*B)
            if t is None: cnt['b'] += 1; continue
            r, R = t
            if r > 1: cnt['c'] += 1; continue
            if R < a1: cnt['d'] += 1; continue
            if R < v1: cnt['f'] += 1; continue
            hit = next((i for i, x in S if r >= x[2] and R <= x[3]), None)
            if hit is not None: cnt['cover'] += 1; used.add(hit); cneed = max(cneed, a2); rmin = min(rmin, float(r)); Rmax = max(Rmax, float(R)); continue
            dv, dw, dc = v2-v1, w2-w1, a2-a1
            if dv < .05 and dw < .05:
                M = G.moment_max(R, v2)
                if (1+arb(w1))*arb(v1)**3 > M: cnt['e'] += 1; continue
            if max(dv, dw, dc) < tol: bad.append((B, float(r), float(R))); 
            if len(bad) > 5: break
            if max(dv, dw, dc) < tol: continue
            j = max(range(3), key=lambda i: (dc*1.0, dv*1.5, dw*.5)[i]); l, h = B[2*j], B[2*j+1]; m = .5*(l+h)
            p, q = list(B), list(B); p[2*j+1] = m; q[2*j] = m; st += [tuple(p), tuple(q)]
    print("n=%d: c <= %.5f a priori; %s; certificates used: %d of %d; largest c in a non-empty box: %.4f; %s" % (n, cmax, cnt, len(used), len(certs), cneed, "ALL COVERED" if not bad else "NOT COVERED: %s" % bad[:3]))
    return not bad

if __name__ == "__main__":
    L = []
    for fn in sys.argv[1:]:
        for l in open(fn):
            m = re.match(r"\d+ n=(\d+) near=(\d) c=\[(\S+),(\S+)\] r=(\S+) R=(\S+) : VERIFIED", l)
            if m: L.append((int(m[1]),)+tuple(float(m[i]) for i in (3, 4, 5, 6)))
    print("# Curated by Paata Ivanisvili"); t0 = time.time()
    for n in sorted(set(x[0] for x in L)): cover(n, [x[1:] for x in L if x[0] == n]); print("# %.0f s" % (time.time()-t0))
