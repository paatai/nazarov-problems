# Curated by Paata Ivanisvili
# Deep check N112 (reader A), arXiv:2612.41854, l. 2203-2252: rigorous proof (ball arithmetic) that for every solution in covariance position
#    C = c/A < 1.39 for 27<=n<=40  and  C < 1.35 for 41<=n<=89.
# (gradbase) 1 <= (1+V_z)/c + sqrt((r^-2-1)(G+V_z)), r = s L_0(C), c = C A, 1<=A<=s<=S_n; the refinement "L(q)^P inside the integral" is used.
# Usage: python3 part3_largeC_27_89.py [n1 n2 [threshold in hundredths]]
from flint import arb, fmpq, fmpq_poly, ctx
import sys, time
import numpy as np
from part3_largeC_90_247 import pair_ok, propose, L0low, up, lo
ctx.prec = 96
Q = fmpq; A_ = arb
def lb(a, b): return A_(a).lgamma()+A_(b).lgamma()-A_(a+b).lgamma()
def HP(n):
    """upper bound of ( int_0^1 t^4 q^(-3P) L(q)^P (1-t^2)^((n-3)/2) dt / int_0^1 (1-t^2)^((n-3)/2) dt )^(1/P), q=sqrt(1-t^2), P=(n+4)/5"""
    P = Q(n+4, 5); e = (Q(n-3)-3*P)/2; assert e > 0
    N = 1500; s = arb(0); a1, a2 = A_(n-Q(9, 2)), A_(n-4)
    def L(q): return (a1*(q**3+2*q*q)+a2*(2*q+1))/(1+q)**2
    # L increasing in q on [0,1]: checked through the derivative numerator with nonnegative coefficients below
    for i in range(N):
        l, r = A_(Q(i, N)), A_(Q(i+1, N)); w = 1-l*l
        if i == 0: w = arb(1)
        s += r**4*w**A_(e)*L(w.sqrt())**A_(P)
    s = s/N; den = (lb(Q(1, 2), Q(n-1, 2))).exp()/2
    return up(((s/den).log()/A_(P)).exp())
def Linc(n):
    # d/dq of L: numerator (1+q)(a1(3q^2+4q)+2a2) - 2(a1(q^3+2q^2)+a2(2q+1)) = a1(q^3+3q^2+4q) + a2(-2q) : = q( a1(q^2+3q+4) - 2 a2 ) >= 0
    return 4*(n-Q(9, 2)) >= 2*(n-4)
def run(n, C, pairs):
    m = n-1; L0 = lo(L0low(C, n)); an = A_(Q(n, 2))*(A_.pi()*(n+2)).log() - (A_(Q(n, 2))+1).lgamma() - A_(Q(12296, 10000))*n
    Sn = up((an/m).exp()); P = Q(n+4, 5); assert Linc(n)
    gam = up((lb(Q(1, 2), Q(n-1, 2))-lb(Q(1, 2), Q(n-2, 2))).exp()); H = HP(n)
    def G_V(Ah, sh):
        T = Ah*sh**4; D4 = 6*(n+1)*T/(n*(n+2)*(n+3)); av = min((up(A_(lam)*(Ah-1)+A_(1-xi)**2) for xi, lam in pairs), key=lambda z: float(z.mid()))
        d2 = up(8*(n+4)*T/(n*(n+2)**2)*av); G = up(gam*(-1+A_(n-Q(9, 2))*(A_(Q(1, n))+d2)+D4**A_(1-1/P)*H))
        V2 = n*(n+2)*d2/(2*m*m); return G, up(V2+G/(4*(n+2)))
    ns = 24; hs = (Q(int(float(Sn.mid())*10**6)+2, 10**6)-1)/ns; worst = None; boxes = 0
    stack = [(1+i*hs, 1+(i+1)*hs, Q(1), 1+(i+1)*hs) for i in range(ns)]
    while stack:
        s1, s2, A1, A2 = stack.pop(); boxes += 1
        if A1 > s2: continue
        r = A_(s1)*L0
        if r > 1: continue
        G, V = G_V(A_(A2), A_(s2)); c = A_(C*A1); z = up((1/r**2-1)*(G+V)); z = z if z > 0 else arb(0)
        rhs = up((1+V)/c + z.sqrt())
        if rhs < 1:
            if worst is None or rhs > worst: worst = rhs
            continue
        if boxes > 30000: return False, boxes, rhs, (s1, s2, A1, A2)
        if (s2-s1) > (A2-A1): md = (s1+s2)/2; stack += [(s1, md, A1, A2), (md, s2, A1, A2)]
        else: md = (A1+A2)/2; stack += [(s1, s2, A1, md), (s1, s2, md, A2)]
    return True, boxes, worst, None
if __name__ == '__main__':
    n1, n2 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (27, 89)
    allok = True; t0 = time.time()
    for n in range(n1, n2+1):
        C = Q(int(sys.argv[3]), 100) if len(sys.argv) > 3 else (Q(139, 100) if n <= 40 else Q(135, 100))
        pairs = []
        for xi in (Q(6, 10), Q(7, 10), Q(8, 10), Q(9, 10), Q(1)):
            lam = propose(xi, n-1)
            if pair_ok(xi, lam, n-1): pairs.append((xi, lam))
        ok, b, w, where = run(n, C, pairs); allok &= ok
        print('n=%d C>=%s excluded: %s  boxes %d  largest right side %s %s pairs %d' % (n, C, ok, b, w.str(6), [float(z.p)/float(z.q) for z in where] if where else '', len(pairs)), flush=True)
    print('all:', allok, '%.1f s' % (time.time()-t0))
