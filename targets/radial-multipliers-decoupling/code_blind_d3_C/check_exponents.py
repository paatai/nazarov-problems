# Curated by Paata Ivanisvili
# Exact check of all inequalities between exponents used in Sections 5-9 of blind_reconstruction_d3_C.md.
from fractions import Fraction as F
c = F(1, 200); eta = c / 100; gam = eta / 20; cp = eta / 8; e2 = cp / 100; e1 = e2 / 100
B = 10 / e1
cpp = 1 / (1 - cp) - 1            # L' >= L^{1/(1-c')} = L^{1+cpp}
T = []
def ck(name, ok): T.append((name, bool(ok)))
# Lemma 6.1
ck("6.1 Step 1: 9 eta < c", 9 * eta < c)
ck("6.1 Step 1: #B >= H^{1-2c}: c + 4 eta < 2c", c + 4 * eta < 2 * c)
ck("6.1 Step 2: exponent of w: max(-4c+eta, -1/2+2eta, 3eta-4c) = -4c+3eta", max(-4*c+eta, -F(1,2)+2*eta, 3*eta-4*c) == -4*c+3*eta)
ck("6.1 Step 2: 1-4c+3eta < 1-3c and band exponent 1/2 < 1-4c", 3 * eta < c and F(1, 2) < 1 - 4 * c)
ck("6.1 Step 3: bad partners 1-4c < 1-3c", 1 - 4 * c < 1 - 3 * c)
ck("6.1 Step 3: determinant 4-4eta-10c > 4-11c > 7/2+eta", 4 - 4*eta - 10*c > 4 - 11*c > F(7, 2) + eta)
ck("6.1 Step 3: 11c+2eta < 12c", 11 * c + 2 * eta < 12 * c)
ck("6.1 Step 3: 12c < 1-4c", 12 * c < 1 - 4 * c)
ck("6.1 Step 3: q-exponent (1-4c)-(-1+11c) = 2-15c", (1 - 4*c) - (-1 + 11*c) == 2 - 15 * c)
ck("6.1 Step 3: 24c-2+15c <= -1+23c < 0", 24*c - 2 + 15*c <= -1 + 23*c < 0)
ck("6.1 Step 3: radius (2-1+23c)+(-1+11c) = 34c, 34c+eta < 35c", (1 + 23*c) + (-1 + 11*c) == 34*c and 34*c + eta < 35*c)
ck("6.1 Step 3: count 4+35c-(4-12c) = 47c", 4 + 35*c - (4 - 12*c) == 47*c)
ck("6.1 Step 4: 47c+3c < 51c, 51c+2c = 53c < 1-c", 50*c < 51*c and 53*c < 1 - c)
# (5.2), ladder
ck("8.2: B gamma >= 2", B * gam >= 2)
ck("5.5: ratio of delta_j^{-1}: 2^{1/2-e1} >= 1.3", 2 ** (0.5 - float(e1)) >= 1.3)
# Lemma 8.1, 8.2
ck("8.1: 6+15.. : K^6 K^{-15} <= H^{-e1}", 6 - 15 <= -1)
ck("8.1: 7 e1 < 3 gamma", 7 * e1 < 3 * gam)
ck("8.2: 4 gamma < eta", 4 * gam < eta)
ck("8.2: 20 e1 < eta (plank tolerance)", 20 * e1 < eta)
ck("8.2: density: 1 + e1/10 < 1 + eta", e1 / 10 < eta)
ck("8.2: -c+2e1 <= -c/2", -c + 2 * e1 <= -c / 2)
# Section 7
ck("7.1: d/L': 1-1/(1-c') <= -2 e2", -cpp <= -2 * e2)
ck("7.1: K''/d: 2e2-4e2 <= -2e2; K''/L' <= -2e2", 2*e2 - 4*e2 <= -2*e2 and 2*e2 - 1 - cpp <= -2*e2)
ck("7.1: delta <= L^{-2 e2}", e1 - F(1, 2) <= -2 * e2)
ck("7.1: case 1: (1+4e2+e1/10)/2 < 1-e2/3 and 1-e2/2 < 1-e2/3", (1 + 4*e2 + e1/10) / 2 < 1 - e2/3 and e2/2 > e2/3)
ck("7.1: case 2: e1/10 - e2 < -e2/3", e1/10 - e2 < -e2/3)
ck("7.2(i): e2 < eta, 20e1 < eta, 2e2 < eta", e2 < eta and 20*e1 < eta and 2*e2 < eta)
ck("7.2(ii): 21 e1 <= e2, 40 e1 <= e2, e2 <= c''", 21*e1 <= e2 and 40*e1 <= e2 and e2 <= cpp)
ck("7.2(ii): 20 e1 - c' < e1", 20*e1 - cp < e1)
# Section 9
ck("9.1 (B2): 2c' + e1/10 < eta", 2*cp + e1/10 < eta)
ck("9.1 (B2): -c+2e1+2c' <= -c/2", -c + 2*e1 + 2*cp <= -c/2)
ck("9.1 (B3): -e2/3+2e1 <= -e2/4", -e2/3 + 2*e1 <= -e2/4)
ck("9.2 near: e1 <= (1-c') e2", e1 <= (1 - cp) * e2)
ck("9.2 far: 1/(2(1-c')) >= 1/2+c'/2 and e2 < c'/2", F(1, 2)/(1 - cp) >= F(1, 2) + cp/2 and e2 < cp/2)
ck("9.3: B c/2 >= 1, 2 B e2/8 >= 1", B*c/2 >= 1 and 2*B*e2/8 >= 1)
for n, ok in T: print("OK  " if ok else "FAIL", n)
print("all satisfied:", all(ok for _, ok in T), "| c, eta, gamma, c', eps2, eps1 =", c, eta, gam, cp, e2, e1, "| B >=", B)
