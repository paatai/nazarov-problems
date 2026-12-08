"""Recheck of the numerical constants and elementary inequalities in constructor_A.md (evidence/arithmetics only)."""
import math
import numpy as np
import mpmath as mp

ok = lambda c: "OK" if c else "FAIL"

# Lemma 1.1: harmonic and weighted sums over x/2 < m < x (dense grid in x, avoiding integers)
xs = np.concatenate([np.linspace(0.01, 50, 400001), np.linspace(50, 5000, 200001)])
worst_h, worst_w = 0.0, 0.0
for x in xs[::7]:
    ms = np.arange(math.floor(x / 2) + 1, math.ceil(x))
    ms = ms[(ms > x / 2) & (ms < x)]
    if len(ms):
        worst_h = max(worst_h, (1.0 / ms).sum())
        worst_w = max(worst_w, x * (1.0 / ms ** 2).sum())
print(f"L1.1 weight bounds: max sum 1/m = {worst_h:.6f} (<=1 {ok(worst_h <= 1)}), "
      f"max x sum 1/m^2 = {worst_w:.6f} (<=2 {ok(worst_w <= 2)})")
print(f"L1.1(c): 2 + 3/8 = {2 + 3/8} < 2.4 {ok(2.375 < 2.4)}")

# Lemma 1.3 constants
c13 = math.exp(4 / (3 * math.e))
print(f"e^(4/(3e)) = {c13:.6f} < 1.634 {ok(c13 < 1.634)}; log x <= x^2/(2e): "
      f"max = {max(math.log(x) - x * x / (2 * math.e) for x in np.linspace(0.01, 10, 100001)):.2e}")

# Prop 3.0 constant
c30 = 2 * math.sqrt(9.6) * c13 * 2 ** (1 / 6) * (5 / 3) ** (1 / 12)
print(f"Prop 3.0: 2 sqrt(9.6) e^(4/3e) 2^(1/6) (5/3)^(1/12) = {c30:.4f} <= 12 {ok(c30 <= 12)}")

# Lemma 4.0(ii): mu_N = N (1 - r^2) r^(N-1), r^2 = (N-1)/(N+1)
mp.mp.dps = 40
gaps = [mp.mpf(N) * 2 / (N + 1) * (mp.mpf(N - 1) / (N + 1)) ** (mp.mpf(N - 1) / 2) - 2 / mp.e
        for N in list(range(1, 3001)) + [10 ** 4, 10 ** 5, 10 ** 6, 10 ** 8]]
print(f"L4.0(ii): min_N (mu_N - 2/e) over N<=3000 and N=1e4..1e8 = {mp.nstr(min(gaps), 5)} "
      f"(>0 {ok(min(gaps) > 0)}; mu_N decreases to 2/e)")
t = 0.3
lhs = math.log(1 - t / 2) + (1 / t - 1) * math.log(1 - t)
N = 2 / t - 1
mu = N * t * (1 - t) ** (1 / t - 1)
print(f"L4.0(ii) displayed identity at t=0.3: log(1-t/2)+(1/t-1)log(1-t) = {lhs:.6f}, log mu_N = {math.log(mu):.6f},"
      f" difference = {math.log(mu) - lhs:.6f} (= log 2 = {math.log(2):.6f})  -> typo: identity is for log(mu_N/2)")
print(f"L4.0(iii): 1 + 2/e = {1 + 2 / math.e:.4f} < 2 {ok(1 + 2 / math.e < 2)}")

# Prop 4.2 constants
g = math.sqrt(2) * (5 / 3) ** 0.25
c42 = 2 * math.sqrt(9.6) * c13 * g ** (1 / 3)
print(f"Prop 4.2: G_delta const sqrt2 (5/3)^(1/4) = {g:.5f} < 1.62 {ok(g < 1.62)}; delta<=1/20 => G<=1: "
      f"{ok(g * (1 / 20) ** 0.25 <= 1)}; prefactor {c42:.4f} < 12 {ok(c42 < 12)}")
print(f"Thm B / Cor B.1: 12*(4 kappa log2 + 16 eta/3) = 48 kappa log2 + 64 eta; Cor B.1: 12*16/3 = {12 * 16 / 3}")

# Lemma 5.1
gam = 1 / (2 * math.e)
print(f"L5.1: 1 + 4(1 + 1/(2e)) = {1 + 4 * (1 + gam):.5f} <= 5.74 {ok(1 + 4 * (1 + gam) <= 5.74)}; "
      f"16/e = {16 / math.e:.4f} > 5.74 {ok(16 / math.e > 5.74)}")
c51 = 6 * c13 * 3 ** (1 / 6)
print(f"L5.1(ii): 6 e^(4/3e) 3^(1/6) = {c51:.4f} < 11.8 {ok(c51 < 11.8)}; (i): 2 sqrt3 * 2 = {4 * math.sqrt(3):.4f} < 7 "
      f"{ok(4 * math.sqrt(3) < 7)}")
# absorption: max_lambda d log(4 lambda/d) - th lambda = d log(4/(e th))
for d in [1, 3, 10]:
    for th in [0.25, 1 / 12]:
        lam = np.linspace(1e-6, 2000, 400001)
        m = (d * np.log(4 * lam / d) - th * lam).max()
        assert m <= d * math.log(4 / (math.e * th)) + 1e-6
print("L5.1 absorption (4 lam/d)^d <= (4/(e th))^d rho^-th: OK on grid")
# full absorbed inequality (5.74 + 4 lam/d)^d <= 2 (8/(e th))^d e^{th lam}, th <= 1/4
worst = -1e9
for d in [1, 2, 3, 5, 10, 30]:
    for th in [0.25, 1 / 12, 1 / 24]:
        lam = np.linspace(0, 3000, 300001)
        val = d * np.log(5.74 + 4 * lam / d) - (math.log(2) + d * math.log(8 / (math.e * th)) + th * lam)
        worst = max(worst, val.max())
print(f"L5.1 absorbed form: max of log LHS - log RHS = {worst:.4f} (<=0 {ok(worst <= 0)})")
c52 = 2 * math.sqrt(9.6) * 23.6 * (5 / 3) ** (1 / 24)
print(f"Prop 5.2: 2 sqrt(9.6) 23.6 (5/3)^(1/24) = {c52:.3f} < 150 {ok(c52 < 150)}")
print(f"Thm C: 24*(4 kappa log2 + 16 log(192/eta)) = 96 kappa log2 + 384 log(192/eta)")

# Prop 6.2 bookkeeping
for q in [1, 2, 5, 20, 100, 1000]:
    th = 1 / (100 * q)
    assert (1 + th) ** q <= math.exp(0.01) + 1e-12
    assert (2 + 4 * q) * th / 4 <= 1
print(f"P6.2: (1+1/(100q))^q <= e^0.01 OK; 3 e^0.01/100 = {3 * math.exp(0.01) / 100:.5f} <= 0.031 "
      f"{ok(3 * math.exp(0.01) / 100 <= 0.031)}; 3 + 0.0303 <= 3.05 OK; 1800e = {1800 * math.e:.1f} < 4900 "
      f"{ok(1800 * math.e < 4900)}; 1/6 - 0.031 = {1 / 6 - 0.031:.4f} > 1/8 OK; e^(4/3e) 3^(1/6) = "
      f"{c13 * 3 ** (1 / 6):.4f} < 2 {ok(c13 * 3 ** (1 / 6) < 2)}")
# check log(1+R_i) <= c_i + th lambda_i on a grid, R_i = 2 (e(2+4i+4 lam/d)/eta)^d
worst = -1e9
for q in [1, 3, 10, 50]:
    th = 1 / (100 * q)
    for i in range(1, q + 1):
        for d in [1, 2, 5, 20]:
            for eta in [1.0, 0.5, 0.1]:
                lam = np.linspace(0, 1e5, 20001)
                logR = math.log(2) + d * np.log(math.e * (2 + 4 * i + 4 * lam / d) / eta)
                lhs = np.logaddexp(0, logR)
                rhs = math.log(3) + d * math.log(math.e * (2 + 4 * i) / (eta * th)) + th * lam
                worst = max(worst, (lhs - rhs).max())
print(f"P6.2: max log(1+R_i) - (c_i + th lam_i) on grid = {worst:.3f} (<=0 {ok(worst <= 0)})")
cD = 2 * math.sqrt(9.6) * 2 * (5 / 3) ** (1 / 16)
print(f"Thm D: 2 sqrt(9.6) * 2 * (5/3)^(1/16) = {cD:.3f} < 13 {ok(cD < 13)}; 3.05*16 = {3.05 * 16} < 49")
print(f"Cor D.1: loss 3.05*16*2 = {3.05 * 16 * 2:.1f} loglog; gain C0/16 => C0 > {16 * 3.05 * 16 * 2:.1f} (<1600 OK); "
      f"with 49: {16 * 49 * 2}")
print(f"Cor D.2: 16*(4 kappa log2 + 49 log(4900 (2q0)^2/eta)) -> 64 kappa log2 + 784 log(19600 q0^2/eta)")
# Lemma 6.1 concavity of (log(e^k + x))^k
for k in [1, 2, 5, 20]:
    x = np.linspace(0, 1e6, 200001)
    y = np.log(np.exp(k) + x) ** k
    sec = y[2:] - 2 * y[1:-1] + y[:-2]
    assert sec.max() <= 1e-9 * abs(y).max()
print("L6.1: (log(e^k+x))^k concave on grid: OK")

# Prop 2.3 example: |h'(0)| = 4/pi G (log 1/G + K)
mp.mp.dps = 30
for L in [0.5, 3, 10]:
    K = mp.log(2 - mp.e ** (-2 * L)) / 2
    G = mp.e ** ((K - L) / 2)
    # outer h with |h| = e^{-L} on A, e^{K} off A: h'(0) = 2 h(0) int conj(zeta) log|h| dm
    integ = mp.quad(lambda s: mp.cos(2 * mp.pi * s) * (-L if abs(s) < 0.25 else K), [-0.5, -0.25, 0.25, 0.5])
    print(f"P2.3 L={L}: |h'(0)| = {float(abs(2 * G * integ)):.8f}, formula 4/pi G(log1/G+K) = "
          f"{float(4 / mp.pi * G * (mp.log(1 / G) + K)):.8f}, norm^2 = {float((mp.e ** (-2 * L) + mp.e ** (2 * K)) / 2)}")

# flat polynomial: G(N^{-1/2} sum_{k<N} z^k) = N^{-1/2}
for Nn in [5, 17, 64]:
    f = lambda s: mp.log(abs(sum(mp.expjpi(2 * k * s) for k in range(Nn))) / mp.sqrt(Nn))
    pts = [mp.mpf(j) / Nn for j in range(Nn + 1)]
    val = mp.quad(f, pts)
    print(f"flat N={Nn}: log G = {float(val):.8f}, -0.5 log N = {float(-0.5 * mp.log(Nn)):.8f}")
    Cc = 3.0
    print(f"   (C(1+0.5 log N))^(N-1)/(N-1)! with C=3: {float((Cc * (1 + 0.5 * mp.log(Nn))) ** (Nn - 1) / mp.factorial(Nn - 1)):.3e}")

# Gaussian (Prop 2.1): alpha(a) = int_a^inf e^{-pi t^2/2}, beta(b) = int_b^inf e^{-2 pi t^2}, a = 2b
for b in [1, 2, 4, 8]:
    a = 2 * b
    al = mp.quad(lambda x: mp.e ** (-mp.pi * x * x / 2), [a, mp.inf])
    be = mp.quad(lambda x: mp.e ** (-2 * mp.pi * x * x), [b, mp.inf])
    print(f"P2.1 b={b}: e^(pi ab)(alpha+beta) = {float(mp.e ** (mp.pi * a * b) * (al + be)):.5f}, "
          f"bound 1/(2pi b)+1/(4pi b) = {float(1 / (2 * mp.pi * b) + 1 / (4 * mp.pi * b)):.5f}")
# rearrangement of e^{-pi x^2}: |{|f|>y}| = 2 sqrt(log(1/y)/pi) -> f*(t) = e^{-pi t^2/4}
y = 0.3
tt = 2 * math.sqrt(math.log(1 / y) / math.pi)
print(f"P2.1 rearrangement check: f*(t) at t={tt:.4f} = {math.exp(-math.pi * tt * tt / 4):.4f} (y = {y})")

# K_emptyset(1/sqrt2) = 1 > rho^theta: (L*) false for n = 0 as literally stated
r = 1 / math.sqrt(2)
print(f"(L*) n=0: K_empty(rho=1/sqrt2) = {(2 * r) ** 0.5 * (1 - r * r) ** 0.25:.6f} > rho^(1/8) = {r ** 0.125:.6f}")
