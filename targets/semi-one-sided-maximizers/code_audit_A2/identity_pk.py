# Curated by Paata Ivanisvili
# (1) int |D|(|p_k|^2) dmu = - sum_{i<k} i |delta^(i)|^2 for every positive measure mu (dilation argument for G_k = sum_{i<k} |delta^(i)|^2); (2) Remark 8: k = 2 and the example k = 3 in exact form; (3) v = 1-(delta^(k)/G) g.
import mpmath as mp, random
mp.mp.dps = 40; random.seed(2); e1 = e2 = 0
for _ in range(80):
    J = random.randint(1, 5); w = [mp.mpf(random.expovariate(1))*mp.mpf(10)**random.uniform(-1, .7) for _ in range(J)]; x = [mp.mpf(random.random()) for _ in range(J)]; k = random.randint(1, 10); c = [mp.fsum(a*mp.expjpi(-2*q*b) for a, b in zip(w, x)) for q in range(k+1)]; d = [mp.mpc(1)]
    for i in range(1, k+1): d.append(-mp.mpf(2)/i*mp.fsum(q*c[q]*d[i-q] for q in range(1, i+1)))
    r = [mp.fsum(d[q+i]*mp.conj(d[q]) for q in range(k-i)) for i in range(k)]; L = mp.fsum(a*2*mp.fsum(i*(r[i]*mp.expjpi(2*i*b)).real for i in range(1, k)) for a, b in zip(w, x)); R = -mp.fsum(i*abs(d[i])**2 for i in range(k)); e1 = max(e1, abs(L-R)/(1+abs(R)))
    G = mp.fsum(abs(t)**2 for t in d[:k]); v = [mp.mpc(1)]+[-d[k]/G*mp.conj(d[k-i]) for i in range(1, k+1)]; e2 = max(e2, abs(mp.fsum(d[k-i]*v[i] for i in range(k+1)))/(1+abs(d[k])), abs(mp.fsum(abs(t)**2 for t in v)-1-abs(d[k])**2/G)/(1+abs(d[k])**2/G))
print('(1) identity for p_k: rel. error', mp.nstr(e1, 3), ' (3) constraint and norm of v for K = {k}: rel. error', mp.nstr(e2, 3))
import sympy as sp
s = sp.sqrt(2); m1, m2 = 6+s, 6-s; c1, c2 = m1-m2, m1+m2; d1 = -2*c1; d2 = sp.expand(2*c1**2-2*c2); G = sp.expand(1+d1**2+d2**2); a, b = sp.expand((1+d1+d2)**2), sp.expand((1-d1+d2)**2); print('(2) k = 3, masses 6+-sqrt2: G =', G, ', |p_3|^2 at 1, -1 =', a, ',', b, ', average =', sp.simplify((m1*a+m2*b)/12))
