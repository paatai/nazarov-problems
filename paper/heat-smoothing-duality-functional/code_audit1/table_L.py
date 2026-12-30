# Curated by Paata Ivanisvili
# kappa_j of cosh^alpha in rational arithmetic; L_m; table of Section 3.5
from fractions import Fraction as F
from math import comb, sqrt, factorial
def kap(al, M):                       # derivatives of cosh^al at 0: g=cosh^al, g' cosh = al g sinh
    c = [F(1, factorial(j)) if j % 2 == 0 else F(0) for j in range(M+2)]; s = [F(1, factorial(j)) if j % 2 else F(0) for j in range(M+2)]
    g = [F(1)]
    for k in range(M):                # coefficient of y^k: sum (i+1) g_{i+1} c_{k-i} = al sum g_i s_{k-i}
        r = al*sum(g[i]*s[k-i] for i in range(k+1))-sum((i+1)*g[i+1]*c[k-i] for i in range(k)); g.append(r/(k+1))
    return [g[j]*factorial(j) for j in range(M+1)]
out = []; L8 = []
for p in (F(5, 2), F(3), F(4), F(6), F(8), F(10), F(20)):
    al = 1-2/p; k = kap(al, 24); L = lambda m: sqrt(2**(-float(al)*(m-1))*float(sum(comb(m, j)*k[j]**2 for j in range(m+1))))
    out.append(next(m for m in range(1, 24) if L(m) > 1+1e-12)); L8.append(round(L(8), 1))
    if p == 4: print("kappa", [str(k[j]) for j in (0, 2, 4, 6)], "L_6^2 =", L(6)**2, [round(L(m), 4) for m in range(1, 8)])
print("smallest m:", out, " L_8:", L8)
