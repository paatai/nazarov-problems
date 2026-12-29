# Curated by Paata Ivanisvili
"""Section 12 of arXiv:2612.41857v1 (n >= 475): the end point n=475 with Arb balls, and the elementary
conditions which make every bound continue to n > 475 (s=n/475)."""
from common_bp8 import *
n = 475; E = lambda q: A(q).exp()
def c(cond, name, *v): certainly(cond, name); print("PASS", name, *[x if isinstance(x, str) else f"{float(x):.6g}" for x in v])
sm, sp = Q(".548"), Q("1.40"); al = Q("1.40"); a0 = Q(".18934")
ch = -(A(1 - sm) * A(sp).log() + A(sp - 1) * A(sm).log()) / (2 * A(sp - sm)); c(ch < A(Q(".060")), "chord bound Delta/n < .060", ch)
Cc = 8 * (1 + (1 - sm) * (sp - 1)); assert Cc - 4 >= 1 and Cc - 4 <= Q("5.46"); print("PASS n v <= C-4 <= 5.46  ((n+1) xi = 4+2/(n+2) > 4)", float(Cc - 4))
assert a0 + Q(".060") <= Q(".25"); cn = lambda n: A(Q(n, n + 2)) ** A(Q(n, 2)); u = Q(".7")
q = A(u) * E(Q(".25"))
ex = n * cn(n) / A((n - 1) * u) * q**n
b1 = (u + 2) / (2 * u * (1 + u) ** 2) * Q("5.46"); c(A(b1) + ex < A(Q("3.66")), "n(b_*-1) <= 3.66", A(b1) + ex); c(-q.log() > A(Q(1, n)), "  the exponential error times n decreases")
L = A(Q(".821")); c((-A(a0) - A(Q("3.66") / n)).exp() >= L, "L=.821 admissible", (-A(a0) - A(Q("3.66") / n)).exp())
t = A(5 * Q("5.46") / n).sqrt(); alph = A(1 + Q("3.66") / n) * (1 + t) ** A(Q(3, 2)); c(alph < A(sp), "(8.4) alpha < 1.40", alph); c(A(sm) < L ** A(Q(3 * n, n - 1)), "(8.4) .548 < L^(3n/(n-1))", L ** A(Q(3 * n, n - 1)))
zp = (arb.pi() * A(1 + Q(2, n))).sqrt() * (A(Q("1.5") * a0 * Q(n, n - 1))).exp(); c(zp <= A(Q("2.37")), "z_+ <= 2.37", zp)
D = 2 * A(al) * A(Q("3.66")).sqrt(); H2 = 8 * A(al * al) + D * D; H3 = (33 * A(al) ** A(Q(3, 2)) + 3 * D * A(al).sqrt()) ** 2; B1 = Q("1.000001")
c(2 * n * (A(Q(".61")) / L) ** n / A(Q(".61") * (n - 1)) < A(Q(1, 10**6)), "tilted covariance error < 1e-6"); c(20 * A(n) ** 5 / (A(3) ** (n - 3) * L**n) < A(Q(1, 10**6)), "small balls error < 1e-6"); c((3 * L).log() > A(Q(5, n)), "  and it decreases")
v = Q("5.46") / n; x8 = (A(Q(".8")) / L) ** n; Zp = 1 + A(Q("2.4") * v) + E(3) * x8; e0 = n * x8 / A((n - 6) * Q(".8") ** 6) + A(v / 10); d1 = e0 * (8 * Zp * A(B1**2) + A(Q(".002")) * H2) / (1 - e0)
A2 = L**-5 * (3 * (L - 1)).exp() * (A(B1) * (8 * A(B1**2) + d1) + A(Q(".002")) * H2) + 10 * E(-1 + Q(1, n)) / ((n - 1) * L); c(A2 <= 13, "A_2 <= 13", A2)
Ke = Q("5.6"); assert Q(3, n) * Ke**3 / (1 + 3 * Ke / n) ** 2 > B1**2 and Ke + B1 <= Q("6.61"); print("PASS K_e=5.6 s^(1/3), K_o <= 6.61 s^(1/3)", float(Q(3, n) * Ke**3 / (1 + 3 * Ke / n) ** 2))
Kp = Q("6.61"); dp3 = 4 * n / ((n - 1) * (n - 3) * L); B3 = Q(9, 5) * Q(5, 28) ** 3; be = 1 - Q("2.75") ** 2 * Kp / n; assert be > 0
A3 = (9 * A(Kp) * (13 + dp3) / L**2 + A(Q(1, 10**6)) + A(Kp / n * B3) * H3) / A(be); c(A3 <= 1500, "A_3 <= 1500 s^(1/3)", A3)
N4 = (1 + Q(2, n)) * (1 + Q(4, n)) * (1 + Q(6, n)); C4 = 6 * (1 + Q(2, n)) ** 2 * N4 / (1 - Q(1, n * n)) ** 2; CC = 1500 + 9 * 13 + 18 + 6
lam4 = 4 * (n + 2); eta4 = Q(3, (n - 1) * (n + 1)); assert C4 == lam4**2 * eta4**2 * n * n / 24 * N4 and Q(n * (1 + lam4), lam4**2) <= Q(1, 4)
u4 = 2 * C4 * CC / n**2 * (4 + Q(8, n)) / (4 * (1 + Q(2, n)) ** 2); d3 = 3 * (1 + Q(2, n)) * (1 + Q(4, n)) / (2 * (n - 1) ** 2) * 1500
assert u4 <= Q(".092") and d3 <= Q(".0103"); print("PASS (12.2) u_4, d_3 =", float(2 * C4 * CC / n**2), float(d3))
xx = Q(".765"); assert Q(".7") * (1 + Q(2, n)) * (n + 1) <= n; c(2 * kappa(n - 1) / kappa(n) * cn(n) * A(n).sqrt() <= 3 * n, "cylinder constant <= 3n (sharp: about .3 n)", 2 * kappa(n - 1) / kappa(n) * cn(n) * A(n).sqrt() / n)
def T(j): return factorial(j) * A(Q(".7") / n) ** A(Q(j, 2)) / A(xx) ** (j + 1) + 3 * n * n * (n - 1) / (A(n - 4) * A(xx) ** 4) * (A(xx) / L) ** n
TT = E(14); mm = (1 + TT) * (1 + TT).log() - TT; uu = mm / TT**2; pp = 2 * mm / TT**3 - (1 + TT).log() / TT**2
d5 = A(Q("1.875") * n) * T(5); lam6 = 6 * (n + 4); R6 = (pp * n * A(Q("1.875") * n) * T(6) + (uu - (1 + TT) * pp) * A(Q(225 * n * (1 + lam6), (n - 1) ** 6))) / uu**2
c(d5 <= A(Q(".0455")), "(12.3) d_5 <= .0455 s^(-3/2)", d5); c(R6 <= A(Q(".49")), "(12.3) R_{>=6} <= .49/s", R6); c(5 + n * (A(xx) / L).log() < 0, "  powers: 5+475 log(x/L) < 0", 5 + n * (A(xx) / L).log())
c(A(Q("2.37")) * A(Q(n + 2, 3)).sqrt() <= 30, "s_1 <= 30 sqrt(s)", A(Q("2.37")) * A(Q(n + 2, 3)).sqrt())
la = Q(".30"); c3 = Q(".8") / (3 * (1 - la) - Q("1.6") * la); c5 = Q(".8") / (5 * (1 - la) - Q("1.6") * la); ds = c3 * Q(".0103") + c5 * Q(".0455"); assert ds <= Q(".025"); print("PASS d_* <= .025:", float(ds))
F = lambda x: x * x - ell(x) / A(Q(".025")); x0 = 2 / (1 + A(1 - 8 * Q(".025")).sqrt()); c(F(x0) <= A(Q("1.08")) and F(A(30)) <= A(Q("1.08")), "F(30 sqrt s) <= 1.08", F(x0), F(A(30))); c(1 - (1 + A(30).log()) / 30 > A(Q(".025") * 30), "  30 <= x <= 30 sqrt s")
P = (Q("2.37") ** 2 + 2 * Q("2.37") + 3) / (2 * (1 + 4 * 477)); r = ((P + Q("1.08") * c3) * Q(".092") + (P + Q("1.08") * c5) * Q(".49")) / la; assert r < Q(".70"); print("PASS Theorem 1.2: b/a <= (.70)(475/n); value at 475:", float(r))
c(A(Q(".70") * Q("4.1")) < 5 and Q(".70") * Q(".58") < 5, ".70(4.1+.58 log s) < 5 s for s>=1")
