# Curated by Paata Ivanisvili
# Remark 4.1: lower bounds for beta_d from the bodies K_eps of Section 4.2 with a general eta (ball arithmetic, python-flint).
# <b(K_eps),v> = (sin^{n-2}(eps) cos(eps) F(n-1) + S1 G(n)) / (sin^{n-2}(eps) F(n-2) + S0 G(n-1)),  n = d-1,
# F(k) = int_0^1 t^k f dt,  G(k) = int_0^1 t^k sqrt(1+f'^2) dt,  S0 = int_0^eps sin^{n-2},  S1 = int_0^eps cos sin^{n-2}.
from flint import arb, ctx
ctx.prec = 128
pi = arb.pi()
def S(p, a, b):                      # int_a^b sin^p
    if p == 0: return b-a
    if p == 1: return a.cos()-b.cos()
    H = lambda t: -t.cos()*t.sin()**(p-1)
    return (H(b)-H(a))/p + arb(p-1)/p*S(p-2, a, b)
def height(d, eta, eps):
    n = d-1; eta = arb(eta); eps = arb(eps); q = (1-eta*eta).sqrt(); a = eta.asin()
    sl = (1+((1-q)/eta)**2).sqrt()
    F = lambda k: eta**(k+1)/(k+1)-(1-q)*eta**(k+1)/(k+2)+S(k, a, pi/2)-S(k+2, a, pi/2)
    G = lambda k: sl*eta**(k+1)/(k+1)+S(k, a, pi/2)
    s = eps.sin(); S0 = S(n-2, arb(0), eps); S1 = s**(n-1)/(n-1)
    return (s**(n-2)*eps.cos()*F(n-1)+S1*G(n))/(s**(n-2)*F(n-2)+S0*G(n-1))
ok = True
for d, eta, eps, low in ((3, '0.72', '0.51', '0.525'), (4, '0.82', '0.32', '0.642'), (5, '0.87', '0.23', '0.715'), (6, '0.90', '0.19', '0.765')):
    h = height(d, eta, eps); r = bool(h > arb(low)); ok = ok and r
    print(f"d={d} eta={eta} eps={eps}: beta_d >= {h.str(12, radius=True)} > {low}  {r}")
print("ALL TRUE" if ok else "FAILED")
