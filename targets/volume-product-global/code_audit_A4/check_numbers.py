# Curated by Paata Ivanisvili
"""Independent check of the numbers in constructor_A4.md (Theorem 6), exact rational arithmetic only (no ball arithmetic, no code of the constructor).
Irrational quantities are replaced by rational bounds on the safe side, and each bound is verified by an exact comparison of powers:
  Ru^(n-1) >= 1+n^2/140 >= Rl^(n-1),  sq^2 >= R,  pi > 3.14159265358979.
Checked: eta > 0, (E1), (E2) for n = 3,...,300; (5.5) for n = 3,...,300; monotonicity of |lam_k| and of E_k|lam_k|; 1/(90 n^2) <= eps_n.
usage: python3 check_numbers.py"""
from fractions import Fraction as F
import math
PI = F(314159265358979, 10**14)
def lam(n, k):                       # |lambda_k| for even k, from the definition: product of (2i-1)/(n+2i-3)
    p = F(1)
    for i in range(1, k//2+1): p *= F(2*i-1, n+2*i-3)
    return p
def E(n, k): return k*(k+n-2)
def up_root(x, q, den=10**9):        # rational y with y^q >= x, y close to x^(1/q)
    y = F(math.ceil(float(x)**(1/q)*den)+2, den); assert y**q >= x; return y
def lo_root(x, q, den=10**9):
    y = F(math.floor(float(x)**(1/q)*den)-2, den); assert y**q <= x; return y
def crit(n, R, P, t, kmax=None):
    """R >= max rho/min rho, P >= R^(n-1); returns (eta, left side of (E1), max of (E2), the k where it is attained)"""
    sq = up_root(R, 2)
    eta = 1-(n-1)*t*P*(1+sq*(n*R*R-1))
    if eta <= 0: return eta, None, None, None
    e1 = (n-1)*lam(n, 6)*P*R
    best, kb, k = F(0), None, 6
    while True:
        l = lam(n, k); v = R*((n-1)*l+(P-1)*R*E(n, k)*max(l-t, 0)/eta)
        if v > best: best, kb = v, k
        k += 4
        if (t > 0 and lam(n, k) <= t) or (kmax and k > kmax): break
    if t > 0: best = max(best, R*(n-1)*lam(n, k))      # all degrees with |lam_k| <= t
    return eta, e1, best, kb
def pos(n, Rl, eps):                 # (5.5); its left side increases with R, so a lower bound of R is used; returns left minus right
    return 1-((1+eps)/Rl)**2-F(2*(n+2), n-1)/PI*((1+eps)**(n-1)-1)
small = {3: (F(10036, 10000), F(1154, 10000), F(13, 10000)), 4: (F(10185, 10000), F(317, 10000), F(62, 10000)),
         5: (F(10335, 10000), F(41, 10000), F(99, 10000)), 6: (F(1044, 1000), F(0), F(116, 10000))}
for n, (R, t, eps) in small.items():
    eta, e1, e2, k = crit(n, R, R**(n-1), t, kmax=None if t > 0 else 4000)
    g = pos(n, R, eps)
    print("n=%d: eta=%.5f (E1)=%.5f max(E2)=%.6f at k=%s; (5.5) margin=%.6f; 1/(90n^2)<=eps: %s" % (n, eta, e1, e2, k, g, F(1, 90*n*n) <= eps))
    assert eta > 0 and e1 < 1 and e2 < 1 and g > 0 and F(1, 90*n*n) <= eps
# n = 6: closed forms used in the text for all k
for k in range(6, 400, 4):
    y = F(1, (k+1)*(k+3)); assert lam(6, k) == 3*y and E(6, k)*lam(6, k) == 3*(1-3*y)
R = F(1044, 1000); Q = (R**5-1)*R; assert Q < F(26, 100) and R*(3*Q+(15-9*Q)*F(1, 63)) < 1 and 15-9*Q > 0
worst = []
for n in range(7, 301):
    X = F(n*n, 140); Ru, Rl = up_root(1+X, n-1), lo_root(1+X, n-1); eps = F(3, 5*n*n)
    eta, e1, e2, k = crit(n, Ru, 1+X, F(0), kmax=60); assert k == 6
    direct = Ru*(F(15, (n+1)*(n+3))+X*Ru*F(90*(n+4), (n-1)*(n+1)*(n+3))); assert direct == e2          # formula (4.1)
    g = pos(n, Rl, eps); assert e1 < 1 and e2 < 1 and g > 0
    for k in range(2, 60, 2): assert E(n, k+2)*lam(n, k+2) < E(n, k)*lam(n, k) and lam(n, k+2) < lam(n, k)
    worst.append((float(e2), float(e1), float(g*n), n))
print("7<=n<=300: all conditions hold; largest (4.1): %.6f at n=%d; largest (E1): %.4f at n=%d; smallest n*(margin in (5.5)): %.4f at n=%d"
      % (max(worst)[0], max(worst)[3], max((w[1], w[3]) for w in worst)[0], max((w[1], w[3]) for w in worst)[1], min((w[2], w[3]) for w in worst)[0], min((w[2], w[3]) for w in worst)[1]))
# n > 300, the inequalities of the text, evaluated at n = 301 (every quantity below is monotone in n) and spot checks far out
for n in (301, 302, 500, 1000, 10**4, 10**6):
    x = n*n/140.; R = (1+x)**(1/(n-1.)); q = n*n*(n+4.)/((n-1.)*(n+1.)*(n+3.))
    lhs = R*(15./((n+1.)*(n+3.))+x*R*90*(n+4.)/((n-1.)*(n+1.)*(n+3.))); e1 = 15*(1+x)*R/((n+1.)*(n+3.)); eps = .6/n/n
    L = -math.expm1(2*(math.log1p(eps)-math.log(R))); Rr = 2*(n+2.)/(math.pi*(n-1.))*math.expm1((n-1)*math.log1p(eps))
    print("n=%8d: R=%.5f (text <=1.022), factor %.5f (text <=1.004), (4.1)=%.4f (text <0.68), (E1)=%.4f (text <0.12), n*left(5.5)=%.3f (text >=12), n*right=%.4f (text <=0.4)" % (n, R, q, lhs, e1, n*L, n*Rr))
