"""Paper audit 1 (version 2): independent recomputation of the numbers in Section 6 of main.tex.

Written from the paper's formulas only (not from the scripts in code/). mpmath, 40 digits, single thread.
  (1) constants of Theorems B, C, D, A and the intermediate values quoted in their proofs;
  (2) the elementary constants used in Lemma 6.6 and Proposition 6.7 (E_1(1/2), the integral 0.955, (1+pi^2/6)/pi);
  (3) the double sum of the proof of Proposition 6.7(d) EXACTLY, via the closed form of the inner sums
      sum_{i>=1} 1/((l+i)(i+c)) = (H_l - H_c)/(l - c)  (0 <= c < l), so that
      S(l) = (1/pi) sum_{c=0}^{l-1} (H_l - H_c)/(l - c); compared with 0.5234 (Remark 6.11) and the bound;
  (4) the J-sum of the proof of Proposition 6.7(c) for eps = 0.12, l = 0 (Remark 6.11: <= 9.41 for the m tested),
      with J(K, d) = lerchphi(1/(1+d), 1, K+1)/(1+d) (exact series), and the quoted bound 76.16;
  (5) the other numbers quoted in Remarks 6.9-6.11 and in Section 1.3.
Usage: nice -n 10 timeout 600 python3 independent_checks.py > independent_checks.txt
"""
import mpmath as mp

mp.mp.dps = 40
pi = mp.pi
kappa = 1 / (1 - 1 / mp.sqrt(2))


def E(eta):
    return 1 / (1 - mp.exp(-eta))


def Lup(eps):
    return (1 / eps ** 2 + 2 * mp.log(1 / eps) + mp.mpf("2.47")) / pi


def Ldown(eta, eps):
    return mp.mpf("0.8420") + 2 * kappa * (kappa * eta + eps / mp.sqrt(2))


def s(x, n=8):
    return mp.nstr(x, n)


print("(1) constants")
print("  kappa =", s(kappa, 12), " 2+sqrt2 =", s(2 + mp.sqrt(2), 12))
eta, eps = mp.mpf("0.0171"), mp.mpf("0.122")
rho0 = 4 * kappa * eta + 2 * mp.sqrt(2) * eps
CB = (E(eta) + 2 * Lup(eps)) / (1 - rho0)
print(f"  Thm B: E={s(E(eta))} rho0={s(rho0)} Lup={s(Lup(eps))} C_B={s(CB, 10)}")
eta = mp.mpf("0.0335")
rho0 = 4 * kappa * eta
L = Ldown(eta, 0)
CC = (E(eta) + 2 * L) / (1 - rho0)
print(f"  Thm C: E={s(E(eta))} rho0={s(rho0)} L={s(L)} C_C={s(CC, 10)}")
# C_C with the exact Hilbert constant in place of 0.8420
CCex = (E(eta) + 2 * ((1 + pi ** 2 / 6) / pi + 2 * kappa ** 2 * eta)) / (1 - rho0)
print(f"         with (1+pi^2/6)/pi in place of 0.8420: {s(CCex, 10)}")
eta, eps = mp.mpf("0.0167"), mp.mpf("0.1201")
rho0 = 4 * kappa * eta + 2 * mp.sqrt(2) * eps
L = Lup(eps) + Ldown(eta, eps)
CD = (E(eta) + 2 * L) / (1 - rho0)
print(f"  Thm D: E={s(E(eta))} rho0={s(rho0)} Lup={s(Lup(eps))} Ldown={s(Ldown(eta, eps))} L={s(L)} C_D={s(CD, 10)}")
print(f"  Thm A: C_B + C_C = {s(CB + CC, 10)}  (<= 251.553 + 61.936 = {s(mp.mpf('251.553') + mp.mpf('61.936'), 10)} <= 313.5)")
print(f"  C_B <= 251.553: {CB <= mp.mpf('251.553')};  C_C <= 61.936: {CC <= mp.mpf('61.936')};  C_D <= 260.1: {CD <= mp.mpf('260.1')}")
print(f"  rounding: C_C rounds to {s(CC, 4)} (61.9 would be below the proved constant: {CC > mp.mpf('61.9')})")
# local optimality of the parameters (coarse grid around the stated values)
best = min(((E(a) + 2 * Lup(b)) / (1 - 4 * kappa * a - 2 * mp.sqrt(2) * b), a, b)
           for a in [mp.mpf(i) / 10 ** 5 for i in range(1650, 1760, 5)]
           for b in [mp.mpf(i) / 10 ** 4 for i in range(1190, 1250, 2)])
print(f"  grid min of C_B ~ {s(best[0], 10)} at eta={s(best[1], 5)}, eps={s(best[2], 5)}")
bestC = min(((E(a) + 2 * Ldown(a, 0)) / (1 - 4 * kappa * a), a) for a in [mp.mpf(i) / 10 ** 5 for i in range(3300, 3400, 1)])
print(f"  grid min of C_C ~ {s(bestC[0], 10)} at eta={s(bestC[1], 5)}")
bestD = min(((E(a) + 2 * (Lup(b) + Ldown(a, b))) / (1 - 4 * kappa * a - 2 * mp.sqrt(2) * b), a, b)
            for a in [mp.mpf(i) / 10 ** 5 for i in range(1630, 1710, 5)]
            for b in [mp.mpf(i) / 10 ** 4 for i in range(1180, 1230, 2)])
print(f"  grid min of C_D ~ {s(bestD[0], 10)} at eta={s(bestD[1], 5)}, eps={s(bestD[2], 5)}")

print("\n(2) elementary constants")
print("  E_1(1/2) =", s(mp.e1(mp.mpf(1) / 2), 12), "(Lemma 6.6 uses <= 0.56)")
I = mp.log(mp.mpf(3) / 2) + mp.log(3) / 2
print("  int_0^{1/2} log(1+1/y) dy = log(3/2) + log(3)/2 =", s(I, 12), " quad:",
      s(mp.quad(lambda y: mp.log(1 + 1 / y), [0, mp.mpf(1) / 2]), 12), "(< 0.955)")
print("  0.56 + 2*0.955 =", s(mp.mpf("0.56") + 2 * mp.mpf("0.955")), "(= 2.47)")
print("  (1 + pi^2/6)/pi =", s((1 + pi ** 2 / 6) / pi, 12), "(< 0.8420)")
print("  int_0^1 -log(1-v)/v dv =", s(mp.quad(lambda v: -mp.log(1 - v) / v, [0, 1]), 12), " pi^2/6 =", s(pi ** 2 / 6, 12))
print("  int_0^inf log(1+1/u)/(1+u) du =", s(mp.quad(lambda u: mp.log(1 + 1 / u) / (1 + u), [0, 1, mp.inf]), 12))

print("\n(3) the double sum of Proposition 6.7(d), exactly")


def double_sum(l):
    H = [mp.mpf(0)]
    for c in range(1, l + 1):
        H.append(H[-1] + mp.mpf(1) / c)
    tot = mp.fsum((H[l] - H[c]) / (l - c) for c in range(l))
    return tot / pi, (H[l] / l + pi ** 2 / 6) / pi


for l in (1, 2, 10, 100, 1000, 10 ** 4):
    v, b = double_sum(l)
    print(f"  l={l:6d}: S(l) = {s(v, 10)}   bound (H_l/l + pi^2/6)/pi = {s(b, 10)}   ratio = {s(v / b, 6)}")
# brute-force check of the closed form for small l
for l in (1, 3, 7):
    brute = mp.nsum(lambda i: mp.fsum(1 / ((l + i) * (i + k - 1)) for k in range(1, l + 1)), [1, mp.inf]) / pi
    print(f"  brute force l={l}: {s(brute, 12)} vs closed form {s(double_sum(l)[0], 12)}")
print("  pi/6 (limit) =", s(pi / 6, 10))

print("\n(4) J-sum of Proposition 6.7(c), eps = 0.12, l = 0")


def J(K, d):
    # r^K/(x-r) = x^K/(x-r) - sum_{k<K} r^k x^(K-1-k) with x = 1+d; exact, needs extra digits for large K
    x = 1 + d
    return x ** K * mp.log(1 + 1 / d) - mp.fsum(x ** (K - 1 - k) / (k + 1) for k in range(K))


for K, d in ((0, mp.mpf("0.5")), (3, mp.mpf("0.01")), (50, mp.mpf("0.001"))):
    q = mp.quad(lambda r: r ** K / (1 - r + d), [0, 1 - d, 1])
    print(f"  J({K},{s(d)}) closed form {s(J(K, d), 12)} quad {s(q, 12)}")
eps = mp.mpf("0.12")
bnd = 1 / eps ** 2 + 2 * mp.log(1 / eps) + mp.mpf("2.47")
print("  bound eps^-2 + 2 log(1/eps) + 2.47 at eps = 0.12:", s(bnd, 10), "(paper: 76.16)")
mp.mp.dps = 80
for m in (1, 2, 5, 10, 100, 1000):
    S = mp.fsum(J(m - i, eps ** 2 / mp.mpf(2) ** (i.bit_length() - 1)) / i for i in range(1, m + 1))
    print(f"  m={m:5d}: sum_i J(m-i, delta_j(i))/i = {s(S, 6)}")
mp.mp.dps = 40

print("\n(5) other quoted numbers")
print("  E_0.03 =", s(E(mp.mpf("0.03")), 6), " 4kappa*0.03+2sqrt2*0.25 =", s(4 * kappa * mp.mpf("0.03") + 2 * mp.sqrt(2) / 4, 6),
      " Lup(0.25) =", s(Lup(mp.mpf("0.25")), 6))
print("  E_0.0171 =", s(E(mp.mpf("0.0171")), 6), " Lup(0.122) =", s(Lup(mp.mpf("0.122")), 6),
      " Ldown(0.0335,0) =", s(Ldown(mp.mpf("0.0335"), 0), 6))
H500 = mp.fsum(mp.mpf(1) / k for k in range(1, 501))
print("  (H_500/500 + pi^2/6)/pi =", s((H500 / 500 + pi ** 2 / 6) / pi, 6), "; 0.5115/that =", s(mp.mpf("0.5115") / ((H500 / 500 + pi ** 2 / 6) / pi), 6))
print("  (1/pi)*1.1569*log 8 =", s(mp.mpf("1.1569") * mp.log(8) / pi, 6), "; (1/pi)*1.1569*log 4 =", s(mp.mpf("1.1569") * mp.log(4) / pi, 6))
print("  130.05 = 260.1/2:", mp.mpf("260.1") / 2)
print("  blind: 916.8006 + 90.4606 =", mp.mpf("916.8006") + mp.mpf("90.4606"), "; 2*958 =", 2 * 958)
