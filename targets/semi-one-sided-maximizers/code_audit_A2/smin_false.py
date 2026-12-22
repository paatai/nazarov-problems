# Curated by Paata Ivanisvili
# (S-min) of constructor_A2.md, min over supp mu of |v|^2 <= Psi_n(|v|^2), for K = {2,3} and two atoms of equal mass M/2 at 1 and e(x) (example of targets/semi-one-sided-5/blind_reconstruction_A.md, Section 8.1).
# Own computation: v from the constraints; ball arithmetic (400 bits); x and M rational.  By the reflection that exchanges the atoms |v| has the same value at both.
from flint import arb, acb, acb_mat, ctx
import sys
ctx.prec = 400
def run(M, x, K, show=True):
    M = arb(M); N = max(K); n = len(K); w = [M/2, M/2]; e = lambda t: acb((2*arb.pi()*t).cos(), (2*arb.pi()*t).sin()); z = [acb(1), e(arb(x))]
    mu = [sum((w[j]*z[j].conjugate()**q for j in range(2)), acb(0)) for q in range(N+1)]; d = [acb(1)]
    for k in range(1, N+1): d.append(-2*sum((q*mu[q]*d[k-q] for q in range(1, k+1)), acb(0))/k)
    A = acb_mat(n, N, [d[k-i] if i <= k else acb(0) for k in K for i in range(1, N+1)]); b = acb_mat(n, 1, [-d[k] for k in K]); AH = acb_mat(N, n, [A[r, c].conjugate() for c in range(N) for r in range(n)])
    y = AH*(A*AH).solve(b); v = [acb(1)]+[y[i, 0] for i in range(N)]; n2 = lambda t: t.real**2+t.imag**2; c = sum((n2(t) for t in v), arb(0)); val = [n2(sum((v[i]*s**i for i in range(N+1)), acb(0))) for s in z]
    E = lambda t: [arb(1), 2*t, 2*t+2*t*t][:n+1]                                          # E_0, E_1, E_2 (n <= 2)
    lo, hi = arb(0), M                                                                   # t with sum E_q(t)^2 = c, bisection with certified signs
    for _ in range(300):
        m = ((lo+hi)/2).mid(); s = sum((q*q for q in E(m)), arb(0))
        if s < c: lo = m
        elif s > c: hi = m
        else: break
    up = sum(E(arb(hi)), arb(0))**2                                                      # Psi_n(c) <= up
    if show: print('K = %s, M = %s, x = %s: cost^2 = %s, |v|^2 at the atoms = %s, %s, Psi_n(cost^2) <= %s, quotient >= %s, (S-min) fails: %s, D^2 = %s' % (K, M.str(8), x, c.str(12), val[0].str(12), val[1].str(12), up.str(12), (val[0]/up).str(8), bool(val[0] > up and val[1] > up), sum((q*q for q in E(M)), arb(0)).str(8)))
    return float((val[0]/up).mid())
if __name__ == '__main__':
    run('403.4', '0.5155', [2, 3])
    best = max((run(str(M), str(x), [2, 3], False), M, x) for M in (200, 300, 400, 500, 700, 1000, 2000, 5000) for x in [round(.5+.0005*i, 4) for i in range(1, 100)]); print('largest quotient on a small grid:', best)
