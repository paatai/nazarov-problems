# Curated by Paata Ivanisvili
# (1) Proposition 3 of constructor_A2.md with ball arithmetic: f_d(beta_d) < 0, concavity data, D_d.
#     The root x_d of f_d is enclosed by a sign change, so the table can be compared with the true value.
# (2) The same average degree with the published upper bounds for the independence ratio of random d-regular graphs
#     (Harangi, arXiv:2204.01353, appendix; McKay 1987 for d = 5, 7 as quoted in arXiv:1308.0266, Table 8.1).
#     These bounds hold for FIID independent sets too, since such a set can be copied to random regular graphs.
# (3) Do the laws nu_s of Proposition 2 satisfy the correlation bound |cov at distance 1| <= (2 sqrt(d-1)/d) var
#     for coupled copies (Backhausz, Szegedy and Virag)? Floating point, only a comment on the meaning of Proposition 2.
from flint import arb, ctx
import itertools, math
ctx.prec = 160
def D(s): return arb(s)          # decimal string -> ball that contains it
def f(d, x):
    return arb(d) / 2 * (-2 * x * x.log() - (1 - 2 * x) * (1 - 2 * x).log()) + (d - 1) * (x * x.log() + (1 - x) * (1 - x).log())
g = lambda d, x: d * (1 - 2 * x) / (1 - x)
BETA = {5: ("0.38869", "1.820"), 7: ("0.33944", "3.402"), 8: ("0.32002", "4.234"), 9: ("0.30310", "5.085"), 10: ("0.28821", "5.950"),
        11: ("0.27497", "6.828"), 12: ("0.26311", "7.715"), 13: ("0.25241", "8.610")}
HAR = {5: "0.379170311", 7: "0.330817015", 8: "0.311922228", 9: "0.295519498", 10: "0.281104954", 11: "0.268310125", 12: "0.256855206", 13: "0.246524237"}
MCK = {5: "0.38443", 7: "0.33567"}
print("(1)")
for d, (b, dd) in BETA.items():
    x = D(b); ok = f(d, x) < 0 and (1 - arb(d) / 2) * arb(2).log() < 0
    y = x - arb(2) / 10 ** 5                 # is the value rounded up from the root, not wasteful?
    print(f"d={d:2d}: f({b})<0 {bool(ok)}; f({b}-0.00002)>0 {bool(f(d, y) > 0)}; average degree at beta {float(g(d, x)):.4f} > {dd}: {bool(g(d, x) > D(dd))}")
print("(2)")
for d in BETA:
    x = D(HAR[d]); s = f"d={d:2d}: published bound {HAR[d]} -> average degree > {float(g(d, x)) - 5e-4:.3f}  (report: {BETA[d][1]})"
    assert x < D(BETA[d][0])
    if d in MCK: s += f";  McKay {MCK[d]} -> {float(g(d, D(MCK[d]))):.3f}"
    print(s)
print("(3)")
for d, k in [(5, 3), (8, 4), (9, 4), (11, 5), (12, 5), (13, 5)]:
    X = list(itertools.product(range(k), repeat=2)); rho = 2 * math.sqrt(d - 1) / d; r1 = r2 = 0; at = None
    for i in range(1, 400):
        s = math.exp(-i / 40); Z = same0 = same1 = 0.0
        for x in X:
            wx = s if x[0] != x[1] else 1.0
            for y in X:
                if x[0] == y[0] or x[1] == y[1]: continue
                w = wx * (s if y[0] != y[1] else 1.0); Z += w
                same0 += w * (x[0] == x[1]); same1 += w * (x[0] == y[1])
        k0 = (k * same0 / Z - 1) / (k - 1); k1 = (k * same1 / Z - 1) / (k - 1)
        a, b = abs(k1) / k0, abs(k1 + 1 / (k - 1)) / (1 - k0)
        if a > r1: r1, at = a, s
        r2 = max(r2, b)
    print(f"(d,k)=({d},{k}): largest |c1|/c0 = {r1:.4f} (at s={at:.3f}), largest ratio for the difference = {r2:.4f}, bound 2sqrt(d-1)/d = {rho:.4f}")
