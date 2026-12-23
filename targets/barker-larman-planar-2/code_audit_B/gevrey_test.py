# Curated by Paata Ivanisvili
# Audit B: (G3), composition in the norm sum rho^{2k} sup|f^(k)|/k!^2, in the extremal case where all derivatives are positive:
# f(x)=e^{ax} on (-inf,eps], u(x)=x+eps e^{bx} on (-inf,0].  Then every term of Faa di Bruno is positive and all suprema are at the right end.
# Claim: ||f o u||_{rho'} <= ||f||_{rho} with rho^2 = sum_{k>=1} rho'^{2k} sup|u^(k)|/k!^2.  Printed: the ratio (must be <= 1).
# Also (G2): ||f'||_{rho'} (rho-rho')^2/||f||_rho <= 1 for f=e^{ax} and for random positive derivative sequences.
import random
from flint import arb, arb_series, ctx
ctx.prec = 200; N = 160; ctx.cap = N
random.seed(1); fac = [arb(1)]
for k in range(1, N): fac.append(fac[-1]*k)
worst = 0; lines = []
for tr in range(2000):
    a = arb(10**random.uniform(-2, 3)); b = arb(10**random.uniform(-2, 2.5)); eps = arb(10**random.uniform(-4, 0.5)); r1 = arb(random.uniform(0.02, 0.5))
    # Taylor coefficients at x=0 of exp(a x + a eps e^{b x})
    e = arb_series([a*eps*b**k/fac[k] + (a if k == 1 else 0) for k in range(N)], N); g = e.exp()
    lhs = sum((r1**(2*k)*g[k]/fac[k] for k in range(N)), arb(0))
    r2 = r1**2 + sum((r1**(2*k)*eps*b**k/fac[k]**2 for k in range(1, N)), arb(0))
    rhs = (a*eps).exp()*sum(((r2*a)**k/fac[k]**2 for k in range(N)), arb(0))
    tail = float((r1**(2*N - 2)*g[N - 1]/fac[N - 1]/lhs).mid())
    if tail > 1e-10 or float(((r2*a)**(N - 1)/fac[N - 1]**2/rhs).mid()) > 1e-10: continue
    q = float((lhs/rhs).mid()); lines.append(q); worst = max(worst, q)
print('(G3): %d admissible random cases, largest ratio - 1 = %.2e, ratio < 0.9 in %d cases, smallest %.2e' % (len(lines), worst - 1, sum(q < .9 for q in lines), min(lines)))
worst = 0
for tr in range(2000):
    r = random.uniform(0.05, 1); rp = r*random.uniform(0.02, 0.999); d = [10**random.uniform(-6, 3)*random.random()**(-1) for _ in range(60)]
    F = fac; n = sum((arb(r)**(2*k)*arb(d[k]) for k in range(60)), arb(0))          # sup|f^(k)| = d_k k!^2
    n1 = sum((arb(rp)**(2*k)*arb(d[k + 1])*(k + 1)**2 for k in range(59)), arb(0))
    worst = max(worst, float((n1*arb(r - rp)**2/n).mid()))
print('(G2): 2000 random derivative sequences, largest ratio %.4f' % worst)
