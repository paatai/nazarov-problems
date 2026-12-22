# Curated by Paata Ivanisvili
# Statement 7 (a), (b): certified evaluation with ball arithmetic.
import cmath, math
from flint import arb, acb
from cost_tools import *

def sh(a, n=12):
    return a.str(n, radius=True)

def certify(name, lhs, rhs):
    print(f"   {name}: {'certified TRUE' if lhs > rhs else ('certified FALSE' if lhs <= rhs else 'UNDECIDED')}")

print("(a) K = {6}, M = 11.934")
p, z = atoms(["0.167", "0.673", "0.16"], ["0.3556", "0.9791", "0.5985"])
M = arb("11.934")
es, al, v, res = family(p, z, M, [6])
print("   constraints (should contain 0):", max(float(abs(r).upper()) for r in res) if hasattr(res[0], 'real') else res)
G11 = sum((pj * abs2(ev(es[1], zj)) for pj, zj in zip(p, z)), arb(0))
J = sum((pj * abs2(ev(v, zj)) for pj, zj in zip(p, z)), arb(0))
c = inner(v, v).real
Psi = (1 + (c - 1).sqrt()) ** 2
D2 = 1 + 4 * M * M; L2 = (1 + 2 * M) ** 2
print("   G_11 = int|e_1|^2 =", sh(G11)); certify("G_11 > 1.12", G11, arb("1.12"))
print("   |alpha_1| =", sh(abs(al[1])), "  E_1(M) = 2M =", sh(2 * M))
print("   J = int|v|^2 =", sh(J), "  ||v||^2 =", sh(c), "  Psi_1(||v||^2) =", sh(Psi)); certify("J > Psi_1(||v||^2)", J, Psi)
print("   D(M,1)^2 =", sh(D2), "  Lambda(M,1)^2 =", sh(L2))
certify("hypothesis of Statement 6 holds here, Lambda^2 > J", L2, J)
certify("cost < D here", D2, c)

print("(b) K = {3,6,9,12}, M = 1.0275")
p, z = atoms(["0.3513", "0.2839", "0.0185", "0.0429", "0.0106", "0.2929"], ["0.62066", "0.95487", "0.96006", "0.96457", "0.75003", "0.2908"])
M = arb("1.0275")
K = [3, 6, 9, 12]
es, al, v, res = family(p, z, M, K)
print("   constraints (should contain 0):", max(float(abs(r).upper()) for r in res))
E = [w.real for w in E_coeffs(M, 4)]
Lam = sum(E, arb(0)); D2 = sum((w * w for w in E), arb(0))
vf = [complex(float(w.real.mid()), float(w.imag.mid())) for w in v]
N = 20000
best = max(range(N), key=lambda j: abs(sum(cq * cmath.exp(2j * math.pi * q * j / N) for q, cq in enumerate(vf))))
zb = acb(2 * arb(best) / N).exp_pi_i()
mv = abs(ev(v, zb))
print(f"   |v| at exp(2 pi i * {best}/{N}) =", sh(mv), "  Lambda(M,4) =", sh(Lam), "  ratio =", sh(mv / Lam))
certify("max|v| > 1.2 Lambda(M,4)", mv, arb("1.2") * Lam)
J = sum((pj * abs2(ev(v, zj)) for pj, zj in zip(p, z)), arb(0)); c = inner(v, v).real
print("   J =", sh(J), "  Lambda^2 =", sh(Lam * Lam), "  ||v||^2 =", sh(c), "  D^2 =", sh(D2))
certify("hypothesis of Statement 6 holds here, Lambda^2 > J", Lam * Lam, J)
certify("cost < D here", D2, c)
for i in range(1, 5):
    G = sum((pj * abs2(ev(es[i], zj)) for pj, zj in zip(p, z)), arb(0))
    print(f"   G_{i}{i} =", sh(G), f"  |alpha_{i}| =", sh(abs(al[i])), f"  E_{i} =", sh(E[i]))
