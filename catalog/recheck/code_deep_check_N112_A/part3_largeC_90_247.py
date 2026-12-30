# Curated by Paata Ivanisvili
# Deep check N112 (reader A), arXiv:2612.41854, Sections "A lower bound for the gradient energy" / "An upper bound from the double transform":
# rigorous proof (ball arithmetic) that C = c/A < 1.32 for every solution in covariance position, 90 <= n <= 247 (used at main.tex l. 2520, 2606).
# Inequality (gradbase):  1 <= (1+V_z)/c + sqrt((r^-2-1)(G+V_z)),  r = s L_0(C), c = C A, 1<=A<=s<=S_n.  RHS decreases in C, so C=1.32 suffices.
# Usage: python3 part3_largeC_90_247.py [n1 n2]
from flint import arb, fmpq, fmpq_poly, ctx
import sys, time
ctx.prec = 128
Q = fmpq; A_ = arb
def up(x): return arb(x.upper())
def lo(x): return arb(x.lower())
CTH = Q(132, 100); hent = Q(12296, 10000)
# own pairs (xi, lambda): <y^{n-6}(1-xi y^3)^2> <= lambda (A-1) + (1-xi)^2.  Pointwise: after division by f=y^m, with K=lambda+5(1-xi)^2+6xi(1-xi):
#   lambda(y-1)+(1-xi)^2+K (y^-m-1)/m - y^-5 (1-xi y^3)^2 >= 0  for y>0; (y^-m-1)/m increases with m, so m=89 suffices for n>=90.
def pair_ok(xi, lam, m):
    K = lam + 5*(1-xi)**2 + 6*xi*(1-xi)
    # multiply by m y^m : polynomial p(y) = m y^m(lam(y-1)+(1-xi)^2) + K(1-y^m) - m y^{m-5}(1-xi y^3)^2 , double zero at 1
    c = [Q(0)]*(m+3)
    c[m+1] += m*lam; c[m] += m*((1-xi)**2-lam); c[0] += K; c[m] -= K
    c[m-5] -= m; c[m-2] += 2*m*xi; c[m+1] -= m*xi*xi
    p = fmpq_poly(c); d = fmpq_poly([1, -2, 1]); q, r = divmod(p, d); assert r == 0
    # positivity of q on (0,inf): Sturm chain is heavy; use shifted coefficients/bisection: [0,1] by Bernstein-like substitution, [1,inf) by Taylor shift
    def pos_on(q, l, r, depth=0):
        # all coefficients of (1+u)^D q((l+ru)/(1+u)) positive
        D = q.degree()
        a = q(fmpq_poly([l, r-l]))      # q(l+(r-l)v), v in [0,1]
        # Bernstein positivity through v=u/(1+u): coefficients sum_{i<=k} a_i binom(D-i,k-i)
        co = [a[i] for i in range(D+1)]; res = co[:]
        # b(u)=sum a_i u^i (1+u)^(D-i): Horner
        poly = fmpq_poly([co[D]])
        pw = fmpq_poly([1, 1]); acc = fmpq_poly([0]); 
        b = fmpq_poly([0]); 
        for i in range(D+1):       # b = (1+u)^D * sum a_i (u/(1+u))^i  = Horner in w=(1+u), u
            pass
        # direct via Taylor shift of the reversed polynomial: b(u) = u^D rev? use  rev(a)(1+1/u) trick:
        rev = fmpq_poly(co[::-1])                      # rev(z)=z^D a(1/z)
        sh = rev(fmpq_poly([1, 1]))                    # rev(1+w), w=1/u : (1+u)^D a(u/(1+u)) = u^D rev(1+1/u)
        if all(sh[i] > 0 for i in range(D+1)): return True
        if depth > 14: return False
        mid = (l+r)/2; return pos_on(q, l, mid, depth+1) and pos_on(q, mid, r, depth+1)
    if not pos_on(q, Q(0), Q(1)): return False
    sh = q(fmpq_poly([1, 1])); return all(sh[i] > 0 for i in range(sh.degree()+1)) or (pos_on(q, Q(1), Q(2)) and all(q(fmpq_poly([2, 1]))[i] >= 0 for i in range(q.degree()+1)))
PAIRS = [(Q(1), None)]
import numpy as np
def propose(xi, m):
    y = np.exp(np.linspace(np.log(.3), np.log(4), 20000)); x = float(xi.p)/float(xi.q)
    lhs = y**-5*(1-x*y**3)**2-(1-x)**2-(5*(1-x)**2+6*x*(1-x))*(y**-float(m)-1)/m; den = (y-1)+(y**-float(m)-1)/m; ok = np.abs(y-1) > 3e-3
    return Q(int(np.ceil(np.max(lhs[ok]/den[ok])*1000+2)), 1000)
t0 = time.time(); pairs = []
MAIN = __name__ == "__main__"
for xi in ((Q(6,10), Q(7,10), Q(8,10), Q(9,10)) if MAIN else ()):
    lam = propose(xi, 89); ok = pair_ok(xi, lam, 89); print('pair xi=%s lambda=%s verified for all n>=90: %s' % (xi, lam, ok), flush=True)
    if ok: pairs.append((xi, lam))
assert pairs or not MAIN
def logkappa(n): return A_(Q(n, 2))*A_.pi().log() - (A_(Q(n, 2))+1).lgamma()
def L0low(C, n):
    m = n-1; Y = (logkappa(n)-logkappa(m)).exp()/2/A_(C)
    I0 = lambda k: (1-(1-A_(k))**(m+1))/(A_(k)*(m+1))
    lo_, hi = Q(0), Q(1)
    for _ in range(40):          # largest dyadic k with I0(k) > Y  (I0 decreasing)
        mid = (lo_+hi)/2
        if I0(mid) > Y: lo_ = mid
        else: hi = mid
    k = A_(lo_); q = 1-k
    I2 = ((1-q**n)/n - 2*(1-q**(n+1))/(n+1) + (1-q**(n+2))/(n+2))/k**3
    return (I0(lo_)/((n+2)*I2)).sqrt()
def run(n):
    m = n-1; L = lo(L0low(CTH, n)); an = A_(Q(n, 2))*(A_.pi()*(n+2)).log() - (A_(Q(n, 2))+1).lgamma() - A_(hent)*n
    Sn = up((an/m).exp()); half = A_(Q(1, 2)); P = Q(n+4, 5)
    gam = up((half.lgamma()+A_(Q(n-1, 2)).lgamma()-A_(Q(n, 2)).lgamma() - half.lgamma()-A_(Q(n-2, 2)).lgamma()+A_(Q(n-1, 2)).lgamma()).exp())
    lb = lambda a, b: A_(a).lgamma()+A_(b).lgamma()-A_(a+b).lgamma()
    H = up(((lb(Q(5, 2), (n-1-3*P)/2)-lb(Q(1, 2), Q(n-1, 2)))/A_(P)).exp())
    # L(q)<=L(1) on [0,1]: (1.5n-51/8)(1+q)^2-(n-4.5)(q^3+2q^2)-(n-4)(2q+1) = (1-q)*(...): check coefficients
    pq = fmpq_poly([Q(3*n, 2)-Q(51, 8)-(n-4), 2*(Q(3*n, 2)-Q(51, 8))-2*(n-4), Q(3*n, 2)-Q(51, 8)-2*(n-Q(9, 2)), -(n-Q(9, 2))]); qq, rr = divmod(pq, fmpq_poly([1, -1])); assert rr == 0 and all(qq[i] >= 0 for i in range(3))
    def G_V(Ah, sh):
        T = Ah*sh**4; D4 = 6*(n+1)*T/(n*(n+2)*(n+3)); av = min((up(A_(lam)*(Ah-1)+A_(1-xi)**2) for xi, lam in pairs), key=lambda z: float(z.mid()))
        d2 = up(8*(n+4)*T/(n*(n+2)**2)*av)
        G = up(gam*(-1+A_(n-Q(9, 2))*(A_(Q(1, n))+d2)+A_(Q(3*n, 2)-Q(51, 8))*D4**A_(1-1/P)*H))
        V2 = n*(n+2)*d2/(2*m*m); V = up(V2+G/(4*(n+2)))
        return G, V
    # s in [1,Sn], A in [1,s]
    ns = 24; hs = (Q(int(float(Sn.mid())*10**6)+2, 10**6)-1)/ns; worst = None; boxes = 0
    stack = [(1+i*hs, 1+(i+1)*hs, Q(1), 1+(i+1)*hs) for i in range(ns)]
    while stack:
        s1, s2, A1, A2 = stack.pop(); boxes += 1
        if A1 > s2: continue
        r = A_(s1)*L
        if r > 1: continue
        G, V = G_V(A_(A2), A_(s2)); c = A_(CTH*A1); z = (1/r**2-1)*(G+V); z = up(z) if up(z) > 0 else arb(0)
        rhs = up((1+V)/c + z.sqrt())
        if rhs < 1:
            if worst is None or rhs > worst: worst = rhs
            continue
        if boxes > 20000: return False, boxes, rhs, (s1, s2, A1, A2)
        if (s2-s1) > (A2-A1): md = (s1+s2)/2; stack += [(s1, md, A1, A2), (md, s2, A1, A2)]
        else: md = (A1+A2)/2; stack += [(s1, s2, A1, md), (s1, s2, md, A2)]
    return True, boxes, worst, None
if MAIN:
    n1, n2 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (90, 247)
    allok = True; W = None; tb = 0
    for n in range(n1, n2+1):
        ok, b, w, where = run(n); allok &= ok; tb += b
        if not ok or n in (n1, n2) or n % 20 == 0: print('n=%d: %s boxes %d  largest right side %s %s' % (n, ok, b, w.str(6), where or ''), flush=True)
        if W is None or w > W: W = w
    print('C<1.32 for all n in [%d,%d]: %s   boxes %d  largest right side %s   %.1f s' % (n1, n2, allok, tb, W.str(8), time.time()-t0)); assert allok
