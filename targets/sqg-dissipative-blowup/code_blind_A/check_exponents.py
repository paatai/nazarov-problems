"""Exact check of all exponents used in blind_reconstruction_A.md (powers of N_j; N_{j-1}=N_j^{1/2}, N_{j+1}=N_j^2).
Every line lists an exponent (upper bound of the actual one) and the exponent claimed in the text; claim: value < target."""
from fractions import Fraction as F
b = F(1, 10**4); y = e = b/40; q = b/4; A = 25*b; al = y/8          # alpha < al
H, Hp = b, b/2                                                       # H_j, H_{j-1}
L = F(-3, 4)+F(67, 2)*b                                              # log_N max|B_j|
lp = F(-3, 4)-F(67, 2)*b                                             # log_N min 1/|B_j^{-1}|
P = 1-F(101, 2)*b                                                    # log_N of the lower bound of P_j
cbar = 2*y-2*b
rows = []
def chk(name, val, target): rows.append((name, val, target, val < target))
chk("L_j <= N^-0.74", L, F(-74, 100)); chk("1/l'_j <= N^0.76", -lp, F(76, 100)); chk("(|xi| l')^-1 <= N^-0.2", -(P+lp), F(-1, 5))
chk("growth 0.35A-b >= 7.75b (strict 7.7)", -(F(35, 100)*A-b), -F(77, 10)*b)
chk("p growth 4A <= 101b", 4*A, 101*b); chk("Phi: b+2.6A <= 67b", b+F(26, 10)*A, 67*b)
chk("dissipation 4al-y <= -y/2 (<=)", 4*al-y, -y/2+F(1, 10**30))
chk("gamma_{j-1}/gamma_j -> 0", y/2-y, F(0)); chk("|g| tau_j -> 0", y/2-y, F(0)); chk("H_{j-1}/H_j -> 0", Hp-H, F(0))
chk("cbar H >= N^-b (exponent of 1/(hc))", -(H+cbar), b)
chk("(1) insertion (in N_{j-1})", 2*b+2*e+y-7*b, -4*b); chk("(1) insertion", (2*b+2*e+y-7*b)/2, -2*b)
chk("(1) dissipation commutator", H-1+1+e+2*al-F(1, 5), F(-1, 10))
chk("(1) Taylor, first", Hp+1+3*L+H+1+e, F(-1, 10)); chk("(1) Taylor, second", Hp+1+(2-e)*L+H, F(-1, 10))
chk("(2) self-interaction", 2*H-2+2+e-F(1, 5), F(-1, 10))
lin = H+e+cbar+max(2*al, y, Hp+q)
chk("(3) linear terms of theta''", lin, -F(7, 40)*b+F(1, 10**30))
chk("(4) interaction", 2*H+e+cbar-q, -F(7, 40)*b+F(1, 10**30)); chk("(4) theta'' theta''", 2*H+e+2*cbar, -b)
chk("(5) main", H+e+Hp+F(1, 2)+L, F(-1, 10)); chk("(5) remainder", H+e-F(1, 5)+Hp, F(-1, 10)); chk("(5) theta''", H+e+cbar+Hp, lin)
chk("j=1", H+e+cbar+y, -b/10)
chk("final: -7b/40 < -b/10", -F(7, 40)*b, -b/10)
chk("support: L_{j+1} N_j -> 0", 2*L+1, F(0)); chk("lambda_{j+1} N_j -> 0", 2*(-1+q)+1, F(0)); chk("1/N_j < l'_j", -1-lp, F(0))
chk("L_j N_{j-1} <= 1", L+F(1, 2), F(0)); chk("lambda_j N_{j-1} <= 1", -1+q+F(1, 2), F(0)); chk("lambda_j < l'_j", -1+q-lp, F(0))
chk("blow-up: H_j tau_j -> infinity", -(b-y), F(0))
for n, v, t, ok in rows: print("%-46s %13.6e  < %13.6e  %s" % (n, float(v), float(t), "ok" if ok else "FAIL"))
print("ALL OK" if all(r[3] for r in rows) else "SOME FAIL")
