# Curated by Paata Ivanisvili
# Independent check of the numerical facts in Sections 4-10 (ball arithmetic).
from flint import arb, ctx, fmpq
ctx.prec = 200
def A(p, q=1): return arb(fmpq(p, q))
e1 = A(1, 125); e2 = A(1, 124); q = A(61, 60); rho = A(30, 29); B = A(14000); d = A(1, 121); two = A(2)
ok = lambda name, c, *v: print(("OK  " if c else "FAIL"), name, *[x.str(8) for x in v])
ok("(T): log(64e/pi) < 5", (64 * A(1).exp() / arb.pi()).log() < 5, (64 * A(1).exp() / arb.pi()).log())
ok("q = (1+d)/(1-d)", ((1 + d) / (1 - d) - q).contains(0))
ok("(6.0)1", 2 + (1 + 8 / d).log() < 9, 2 + (1 + 8 / d).log())
ok("(6.0)2", two**e1 < rho, two**e1, rho)
ok("(6.0)3", q * (8 * rho)**e1 < rho, q * (8 * rho)**e1, rho)
ok("(6.0)4", 2 + 18 * 182 + (8 * B)**e1 < B / 4, 2 + 18 * 182 + (8 * B)**e1)
ok("(6.3)", two**(2 * e1) / (two**e1 - 1) < 182, two**(2 * e1) / (two**e1 - 1))
ok("eps_2 = eps_1/(1-eps_1)", (e1 / (1 - e1) - e2).contains(0))
eta = e2 / 64; c2 = eta * e2 / 8
ok("Lemma 6: eta_1 < 1/32", eta < A(1, 32), eta)
g = (1 - 8 * eta)**(1 + e2) * two**e2
ok("Lemma 6: growth factor >= 1 + eps_2/4", g > 1 + e2 / 4, g, 1 + e2 / 4)
ok("Lemma 6 (ii): 2^(1-eps_2) > 1", two**(1 - e2) > 1)
C1 = A(29, 4) * B
CA = 1 + (C1 + 4) * max(float((1 + 1 / (1 - two**(-e1))).mid()), float((1 / c2).mid()))
print("C_1 =", C1.str(10), " 1/c_2 =", (1 / c2).str(12), " 1+1/(1-2^-eps1) =", (1 + 1 / (1 - two**(-e1))).str(8), " C_A ~", CA)
ok("Prop. 7: 8 (3/2)^(1/4) < 9", 8 * A(3, 2)**A(1, 4) < 9, 8 * A(3, 2)**A(1, 4))
# weights of Prop. 7 (i), (ii): suprema over X on a fine grid (the functions are piecewise linear / piecewise constant in X between half-integers and integers)
import numpy as np
w1 = w2 = 0
for X in np.concatenate([np.linspace(1.0001, 60, 200001), np.arange(1, 200) + 1e-9, np.arange(1, 200) + 1 - 1e-9]):
    qs = np.arange(int(np.floor(X / 2)) + 1, int(np.ceil(X)))
    qs = qs[(qs > X / 2) & (qs < X)]
    if len(qs): w1 = max(w1, X * np.sum(1.0 / qs**2)); w2 = max(w2, np.sum(1.0 / qs))
print("sup of the weights: (i)", w1, "(text: 3)   (ii)", w2, "(text: 2)")
