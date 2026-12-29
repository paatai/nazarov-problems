# Curated by Paata Ivanisvili
"""External input (P) of arXiv:2612.41857v1: Theorem 3.2 of arXiv:2610.07728v3, only for the degrees 3, 4, 5.
Their Proposition 3.1 reduces the step k -> j=k+1 to the scalar inequality (3.28)
  q(u)[alpha h_j/h_k phi(u) - (A k^2+(A-3)k+2)u - 2 d_k sqrt(u)/sqrt(h_k)] > 2j^2-j+2 + 2 d_j/sqrt(h_j phi(u)),  0<=u<=1,
with phi the inverse of U on [v0,1], q=-phi'/phi.  Here it is checked directly with Arb balls (v=phi(u))."""
from common_bp8 import *
B, K = Q(121, 4), Q(223, 10); h = {1: Q(1), 2: Q(8)}
for d in (3, 4, 5): h[d] = B * K ** (d - 3) * factorial(d) ** 2
assert h[3] == 33**2
dl = lambda l: sum((comb(l, m) * (A(h[m]) * A(h[l - m + 1])).sqrt() for m in range(2, l)), A(0))
P3 = (Q(7, 13), scal(Q(7, 117), pmul([Q(1), Q(-1)], [Q(1), Q(65)])), Q(1, 2))
P_, Q_ = Q(446, 165), Q(281, 8415); w = [Q(1, 18), Q(17, 18)]
P4 = (Q(17, 33), padd([Q_, P_], scal(-(P_ + Q_), pmul(w, pmul(w, w)))), Q(4, 7))
ev = lambda p, x: sum((A(c) * x**i for i, c in enumerate(p)), A(0))
for k, (al, U, v0) in ((2, P3), (3, P4), (4, P4)):
    j = k + 1; AA = 4 / (1 - al) - 2; dU = der(U); d2 = der(dU); val = lambda x: sum(c * x**i for i, c in enumerate(U))
    assert val(Q(1)) == 0 and val(v0) > 1 and sum(c * v0**i for i, c in enumerate(dU)) < 0 and max(sum(c * x**i for i, c in enumerate(d2)) for x in (v0, Q(1))) < 0   # U decreasing, concave on [v0,1]
    dk, dj = dl(k), dl(j); st = [(v0, Q(1), 0)]; cnt = 0; low = None
    while st:
        a, b, dep = st.pop(); X = ball(a, b); u = ev(U, X); q = -1 / (X * ev(dU, X)); 
        um = val(a)                      # largest value of u on [a,b]
        if val(b) > 1: cnt += 1; continue # u>1: not needed
        s = A(um if um < 1 else 1).sqrt()
        g = q * (A(al * h[j] / h[k]) * X - A(AA * k * k + (AA - 3) * k + 2) * u - 2 * dk * s / A(h[k]).sqrt()) - (2 * j * j - j + 2) - 2 * dj / (A(h[j]) * X).sqrt()
        if q > 0 and g > 0: cnt += 1; low = min(low, float(g.lower())) if low is not None else float(g.lower()); continue
        if dep > 40: raise SystemExit(f"FAIL k={k} v={float(a)}")
        m = (a + b) / 2; st += [(a, m, dep + 1), (m, b, dep + 1)]
    print(f"PASS degree {j}: c_{j}^2 <= {B} * {K}^{j-3}; {cnt} intervals, smallest certified margin {low:.4f}; L_{j} = {float((A(h[j])).sqrt()):.4f}")
for j in (3, 4, 5): assert h[j] == (33 * Q(factorial(j), 6)) ** 2 * K ** (j - 3)
print("PASS L_j = 33 (j!/6) 22.3^((j-3)/2) agrees with j! sqrt(B K^(j-3))")
