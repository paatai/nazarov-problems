# Curated by Paata Ivanisvili
# (S-min) is false for K = {2,3}: exact rational verification for mu = 190(delta_zeta + delta_conj(zeta)), zeta = (1 + i sqrt(399))/20.
# Everything is rational: mu^(q) = 380 cos(q psi), cos psi = 1/20, and |v(zeta)|^2 is a polynomial in cos psi with rational coefficients.
from fractions import Fraction as Fr
M, x = Fr(380), Fr(1, 20)
cos = [Fr(1), x, 2 * x * x - 1, 4 * x ** 3 - 3 * x]            # cos(q psi), q = 0..3
mom = [M * c for c in cos]                                      # mu^(q)
# delta = exp(-2 sum mu^(q) z^q):  k d_k = -2 sum_q q mu^(q) d_{k-q}
d = [Fr(1)]
for k in (1, 2, 3): d.append(-2 * sum(q * mom[q] * d[k - q] for q in range(1, k + 1)) / k)
# admissible: v = 1 + s z + v2 z^2 + v3 z^3 (higher coefficients 0), v2 = -d2 - d1 s, v3 = -d3 - d2 s - d1 v2; minimize over real s
A2, B2 = -d[2], -d[1]                                           # v2 = A2 + B2 s
A3, B3 = -d[3] - d[1] * A2, -d[2] - d[1] * B2                   # v3 = A3 + B3 s
s = -(A2 * B2 + A3 * B3) / (1 + B2 ** 2 + B3 ** 2)
v = [Fr(1), s, A2 + B2 * s, A3 + B3 * s]
assert d[2] + d[1] * v[1] + v[2] == 0 and d[3] + d[2] * v[1] + d[1] * v[2] + v[3] == 0
norm2 = sum(c * c for c in v)
val = sum(v[i] * v[j] * cos[abs(i - j)] for i in range(4) for j in range(4))      # |v(zeta)|^2 = |v(conj zeta)|^2
tau = Fr(1703, 20)                                              # 85.15
E = [Fr(1), 2 * tau, 2 * tau + 2 * tau ** 2]
D2, L2 = sum(e * e for e in E), sum(E) ** 2
print("d1, d2, d3 =", *map(str, d[1:]))
print("v =", [float(c) for c in v])
print("||v||^2 = %.6f   |v(zeta)|^2 = %.6f" % (norm2, val))
print("tau = 85.15:  D(tau,2)^2 = %.6f   Lambda(tau,2)^2 = %.6f" % (D2, L2))
print("||v||^2 < D(tau,2)^2 (exact):", norm2 < D2, "  |v(zeta)|^2 > Lambda(tau,2)^2 (exact):", val > L2)
print("so Psi_2(||v||^2) < Lambda(tau,2)^2 < |v|^2 at both atoms: (S-min) fails. Quotient |v(zeta)|^2/Lambda(tau,2)^2 = %.6f" % (val / L2))
print("cost^2 <= D(M,2)^2 for this measure:", norm2 <= 1 + (2 * M) ** 2 + (2 * M + 2 * M * M) ** 2)
# is it a maximizer? no: |v(1)| > |v(zeta)|
print("|v(1)|^2 = %.3f > |v(zeta)|^2, so mu is not a maximizer (F2):" % (sum(v) ** 2), sum(v) ** 2 > val)

# independent evaluation from the definition with ball arithmetic: the constraint functionals, their Gram matrix, all complex
try:
    from flint import acb, arb, acb_mat, ctx
    ctx.prec = 200
    z = acb(arb(1) / 20, (arb(399)).sqrt() / 20); at = [z, z.conjugate()]
    mo = [sum((190 * w.conjugate() ** q for w in at), acb(0)) for q in range(4)]
    dl = [acb(1)]
    for k in (1, 2, 3): dl.append(sum((q * mo[q] * dl[k - q] for q in range(1, k + 1)), acb(0)) * (-2) / k)
    C = [[dl[k - i].conjugate() if i <= k else acb(0) for i in range(4)] for k in (0, 2, 3)]
    G = acb_mat([[sum((C[c][i] * C[r][i].conjugate() for i in range(4)), acb(0)) for c in range(3)] for r in range(3)])
    co = G.solve(acb_mat([[1], [0], [0]]))                      # v = sum co_c C_c, <v, C_r> = 1_{r=0}
    vv = [sum((co[c, 0] * C[c][i] for c in range(3)), acb(0)) for i in range(4)]
    a2 = lambda w: w.real * w.real + w.imag * w.imag
    n2 = sum((a2(w) for w in vv), arb(0)); vals = [a2(sum((vv[i] * w ** i for i in range(4)), acb(0))) for w in at]
    print("ball arithmetic: ||v||^2 =", n2.str(15), " |v|^2 at the atoms =", [w.str(15) for w in vals])
except ImportError:
    print("python-flint not available: independent check skipped")
