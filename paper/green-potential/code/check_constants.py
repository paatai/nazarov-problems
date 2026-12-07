"""Numerical checks for paper/green-potential/main.tex.

Run:  python3 check_constants.py > check_constants.txt
Single-threaded; needs only the standard library and numpy; runs in a few seconds.

Part 1 checks the elementary numerical inequalities and constant arithmetic used in the proofs
(exact rational arithmetic where possible).  Part 2 checks the identities (3.1) and the one in the
proof of Lemma 5.1 on random trigonometric polynomials.  Part 3 locates the zeros of the Hilbert
transform of the Cantor measure in the gaps of generations 0-3 (Lemma 6.1) using a generation-17
approximation of the measure, and compares their distance to the ends of the gaps with c0|G|.
"""

import math
from fractions import Fraction as Fr

import numpy as np

ok_all = True


def check(label, cond, detail=""):
    global ok_all
    ok_all = ok_all and bool(cond)
    print(f"[{'OK ' if cond else 'FAIL'}] {label}" + (f"   ({detail})" if detail else ""))


print("Part 1. Elementary inequalities and constants")
print("-" * 60)

# Lemma 5.2(a)
check("Lemma 5.2(a): (sqrt5+sqrt6)/2 < 5/2", (math.sqrt(5) + math.sqrt(6)) / 2 < 2.5,
      f"{(math.sqrt(5) + math.sqrt(6)) / 2:.6f}")
m_half = (math.log(2 * math.e)) ** -0.5
check("Lemma 5.2(a): c1 = (1 - m(1/2))/3 > 0", (1 - m_half) / 3 > 0, f"c1 = {(1 - m_half) / 3:.6f}")

# Lemma 5.3(e) and Theorem 5.4
check("Lemma 5.3(e): 18*64*4*2 = 9216", 18 * 64 * 4 * 2 == 9216)
check("Lemma 5.3(e): area of A is (pi/3)*((2r)^2 - r^2)/2 = pi r^2/2",
      Fr(1, 3) * Fr(4 - 1, 2) == Fr(1, 2))
check("Thm 5.4(ii): (1/2)(1/256)(sqrt3/4) = sqrt3/2048", Fr(1, 2) * Fr(1, 256) * Fr(1, 4) == Fr(1, 2048))
check("Thm 5.4(iii): (1/2)(1/16)(1/4)*2 = 1/64 and (pi/3)/64 = pi/192",
      Fr(1, 2) * Fr(1, 16) * Fr(1, 4) * 2 == Fr(1, 64) and Fr(1, 3) * Fr(1, 64) == Fr(1, 192))
check("Thm 5.4(iv): (1/16)(1/20) = 1/320 and (pi/3)/320 = pi/960",
      Fr(1, 16) * Fr(1, 20) == Fr(1, 320) and Fr(1, 3) * Fr(1, 320) == Fr(1, 960))

# Proposition 4.3(a): min over u of (h+u)^2 + 2u^2 equals (2/3)h^2 (h = 1)
u = -Fr(1, 3)
check("Prop 4.3(a): min_u (1+u)^2+2u^2 = 2/3 at u = -1/3", (1 + u) ** 2 + 2 * u ** 2 == Fr(2, 3))
check("Prop 4.3(d): (pi/4)(1/2)(pi/8)(3Q^2+2Q)Q = (pi^2/64)Q^2(3Q+2)",
      Fr(1, 4) * Fr(1, 2) * Fr(1, 8) == Fr(1, 64))

# Lemma 6.1
val = Fr(3, 4) * Fr(3, 2) ** 6 - 6
check("Lemma 6.1: (3/4)(3/2)^6 - 6 > 0", val > 0, f"= {float(val):.4f}")
check("Lemma 6.1: 2^(-k-7)/(2*3^(-k-7)) = (3/4)(3/2)^(k+6), k = 0..5",
      all(Fr(1, 2 ** (k + 7)) / (2 * Fr(1, 3 ** (k + 7))) == Fr(3, 4) * Fr(3, 2) ** (k + 6) for k in range(6)))

# Section 6 constants
alpha = math.log(2) / math.log(3)
c0 = 3.0 ** -6
C_F = 4 / (1 - alpha)
C_sigma = 18 / 5 * (6 / c0) ** (2 - alpha)
C_3 = 99 / (5 * c0 ** 2)
C_prime = max(9 / 5, (2 / alpha + 8) * C_sigma)
A2 = 32 * C_prime / (2 - alpha)
C_Sigma = 81 / 20 * C_F ** 2 * c0 ** (-2 * (1 - alpha)) + 36 * C_F * c0 ** (alpha - 2)
T2 = max(81 * (1 + 1 / c0) ** 2, 4 * C_Sigma)
check("(G1): 3^alpha = 2", abs(3 ** alpha - 2) < 1e-12)
check("(G2): (2/9)^m = (3^-m)^(2-alpha), m = 0..6",
      all(abs((2 / 9) ** m - (3.0 ** -m) ** (2 - alpha)) < 1e-12 for m in range(7)))
check("(G3): sum_{m<k} 2^(k-m-1) 3^(m+1) <= 3*3^k, k = 0..12",
      all(sum(2 ** (k - m - 1) * 3 ** (m + 1) for m in range(k)) <= 3 * 3 ** k for k in range(13)))
check("(G4): 36/5 + 63/5 = 99/5 and (7/5)*9 = 63/5", Fr(36, 5) + Fr(63, 5) == Fr(99, 5) and Fr(7, 5) * 9 == Fr(63, 5))
A_ = 9 / 4 * C_F ** 2 * c0 ** (-2 * (1 - alpha))
B_ = 9 / c0 ** 2
check("Prop 6.4: 8 sqrt(A B') = 36 C_F c0^(alpha-2)",
      abs(8 * math.sqrt(A_ * B_) / (36 * C_F * c0 ** (alpha - 2)) - 1) < 1e-12)
check("Prop 6.4: s_k (c0 3^(-k-1))^(2(alpha-1)) = (9/4) c0^(-2(1-alpha)) 2^-k, k = 0..8",
      all(abs((2 / 9) ** k * (c0 * 3.0 ** (-k - 1)) ** (2 * (alpha - 1))
              / (9 / 4 * c0 ** (-2 * (1 - alpha)) * 2.0 ** -k) - 1) < 1e-9 for k in range(9)))
check("Prop 6.4: 2 sum_{k>=0} min(A 2^-k, B Om^2 2^k) <= 8 sqrt(AB) Om (Om on a grid)",
      all(2 * sum(min(A_ * 2.0 ** -k, B_ * Om ** 2 * 2.0 ** k) for k in range(200)) <= 8 * math.sqrt(A_ * B_) * Om
          for Om in np.logspace(-30, 0, 301)))
print(f"      alpha = {alpha:.6f}, c0 = 3^-6 = {c0:.6e}")
print(f"      C_F = {C_F:.4f}, C_sigma = {C_sigma:.4e}, C_3 = {C_3:.4e}")
print(f"      C' = {C_prime:.4e}, A_2 bound 32C'/(2-alpha) = {A2:.4e}")
print(f"      C_Sigma = {C_Sigma:.4e}, T^2 bound = {T2:.4e}")

# Lemma 7.1
check("Lemma 7.1(b): (3/8) sqrt(9/5) < 1", 3 / 8 * math.sqrt(9 / 5) < 1, f"{3 / 8 * math.sqrt(9 / 5):.4f}")
check("Lemma 7.1: eps_N (d_N/2)^-2 = 1/4 and 2 eps_N/d_N^2 = 1/8", Fr(1, 16) * 4 == Fr(1, 4) and 2 * Fr(1, 16) == Fr(1, 8))

# (7.1) and Proposition 7.3
check("(7.1): 2^(-n-1) - (25/128) 8^-n >= 2^(-n-2), n = 1..40",
      all(Fr(1, 2 ** (n + 1)) - Fr(25, 128) * Fr(1, 8 ** n) >= Fr(1, 2 ** (n + 2)) for n in range(1, 41)))
check("(7.1): 1/16 + 17/128 = 25/128", Fr(1, 16) + Fr(17, 128) == Fr(25, 128))
S = sum(Fr(9, 5) * Fr(1, 8 ** (n + m)) * 4 ** (min(n, m) + 2) for n in range(1, 41) for m in range(1, 41) if n != m)
check("Prop 7.3: Sigma bound (partial sums, n,m <= 40) <= 288/525 < 1", S <= Fr(288, 525) < 1, f"{float(S):.6f}")
check("Prop 7.3: ||W||_1 <= (9/5)/7 = 9/35", Fr(9, 5) * Fr(1, 7) == Fr(9, 35))

# Lemma 7.4
rho = c0 / 8
check("Lemma 7.4: rho = c0/8 < 1e-3", rho < 1e-3, f"rho = {rho:.4e}")
check("Lemma 7.4(a): 4 C_3 rho^2 / 9 = 11/80", abs(4 * C_3 * rho ** 2 / 9 - 11 / 80) < 1e-12)
other = 576 / (5 * math.pi) * (1 + 1 / 7)
check("Lemma 7.4(a): (576/(5 pi))(1 + 1/7) = 4608/(35 pi) < 42", abs(other - 4608 / (35 * math.pi)) < 1e-9 and other < 42,
      f"{other:.4f}")
for N in range(3, 30):
    tail = 576 / (5 * math.pi) * sum(2.0 ** -M for M in range(1, N)) + 576 / (5 * math.pi) * 4.0 ** N * 8.0 ** -N / 7
    exact = sum(9 / 5 * 8.0 ** -M * 4.0 ** (min(N, M) + 3) for M in range(1, 200) if M != N) / math.pi
    if not (exact <= tail + 1e-9 and tail < 42):
        check(f"Lemma 7.4(a): other copies, N = {N}", False)
        break
else:
    check("Lemma 7.4(a): other copies contribute < 42 for N = 3..29", True)
check("Lemma 7.4(a): 42 <= (1/20) 9/(pi rho^2)", 42 <= 9 / (20 * math.pi * rho ** 2), f"{9 / (20 * math.pi * rho ** 2):.4e}")
check("Lemma 7.4(a): 4/5 - 11/80 - 1/20 >= 1/2", Fr(4, 5) - Fr(11, 80) - Fr(1, 20) >= Fr(1, 2))
check("Lemma 7.4(a): 16/9 + 11/80 + 1/20 <= 3", Fr(16, 9) + Fr(11, 80) + Fr(1, 20) <= 3)
check("Lemma 7.4(b): (1/2)(12/25)(16/25) = 96/625", Fr(1, 2) * Fr(12, 25) * Fr(16, 25) == Fr(96, 625))
check("Lemma 7.4(d): (17/16)^2 + rho^2/9 <= 25/16", (17 / 16) ** 2 + rho ** 2 / 9 <= 25 / 16)
check("Lemma 7.4(d): 64(1 + 1/7) = 512/7 < (16/25) 512", Fr(64) * Fr(8, 7) == Fr(512, 7) and Fr(512, 7) < Fr(16, 25) * 512)
check("Lemma 7.4: rho|G_z| + eps <= (3/16) c0 |G_z|", Fr(1, 8) + Fr(1, 16) == Fr(3, 16))
check("Lemma 7.4(ii): 1 - 3/16 = 13/16 and 2 rho = c0/4 <= (13/16) c0", Fr(13, 16) >= Fr(1, 4))
check("Lemma 7.4: 8 eps_N = c0^2 9^-N/2 <= rho 3^-N for N >= 1",
      all(c0 ** 2 * 9.0 ** -N / 2 <= rho * 3.0 ** -N for N in range(1, 40)))
check("(7.4): 1/(1 + 1/16) = 16/17 >= 4/5", Fr(16, 17) >= Fr(4, 5))
check("(7.5): (a^2 - eta^2)/(a^2+eta^2)^2 >= 12/(25 a^2) for a >= 2 eta (grid)",
      all((a * a - 1) / (a * a + 1) ** 2 >= 12 / (25 * a * a) - 1e-15 for a in np.linspace(2, 200, 2000)))

# Proposition 7.5
c4 = 128 / (15625 * math.pi ** 2)
lhs = Fr(2, 9) * Fr(16, 25) * Fr(1, 2) * Fr(1, 12) * Fr(96, 625)
check("Prop 7.5: (2/9)(16/25)(1/2)(1/12)(96/625) = (c4 pi^2)/9 with c4 pi^2 = 128/15625", lhs == Fr(128, 15625) / 9)
c_star = math.pi * c4 * rho / (27 * math.sqrt(2))
print(f"      c4 = {c4:.6e}, c_star = pi c4 rho/(27 sqrt2) = {c_star:.6e}")

# Section 8
check("Lemma 8.1: cot(1) > 1/2", 1 / math.tan(1) > 0.5, f"cot 1 = {1 / math.tan(1):.4f}")
check("Lemma 8.1: x cot x decreasing on (0,1] (grid)",
      all(np.diff([x / math.tan(x) for x in np.linspace(1e-4, 1, 5000)]) < 0))
check("Cor 8.2: log2/(16 sqrt2) >= 1/36", math.log(2) / (16 * math.sqrt(2)) >= 1 / 36,
      f"{math.log(2) / (16 * math.sqrt(2)):.5f} vs {1 / 36:.5f}")
check("Cor 8.2: (1-rho)^2 + 2 rho (1-cos t) <= 2 delta^2 for 1-delta <= rho < 1, |t| <= delta (grid)",
      all((d * s) ** 2 + 2 * (1 - d * s) * (1 - math.cos(d * q)) <= 2 * d * d + 1e-15
          for d in np.linspace(1e-3, 0.25, 40) for s in np.linspace(0.5, 1, 11) for q in np.linspace(-1, 1, 11)))

print()
print("Part 2. Commutator identities on random trigonometric polynomials")
print("-" * 60)
rng = np.random.default_rng(20261207)
Kmax = 12
ks = np.arange(-Kmax, Kmax + 1)


def H_coeffs(c, k):
    """H = i(I - 2P_+): multiplies the coefficient of t^k by -i (k >= 0) and by +i (k < 0)."""
    return np.where(k >= 0, -1j, 1j) * c


def mult(c1, k1, c2, k2):
    """Coefficients of the product of two Laurent polynomials."""
    out = {}
    for a, i in zip(c1, k1):
        for b, j in zip(c2, k2):
            out[i + j] = out.get(i + j, 0) + a * b
    kk = np.array(sorted(out))
    return np.array([out[i] for i in kk]), kk


# Lemma 5.1: H(tf) - tHf = -2i fhat(-1)
err = 0.0
for _ in range(20):
    c = rng.normal(size=ks.size) + 1j * rng.normal(size=ks.size)
    lhs = dict(zip(ks + 1, H_coeffs(c, ks + 1)))
    rhs_t = dict(zip(ks + 1, H_coeffs(c, ks)))
    diff = {k: lhs.get(k, 0) - rhs_t.get(k, 0) for k in set(lhs) | set(rhs_t)}
    fhat_m1 = c[ks == -1][0]
    target = {0: -2j * fhat_m1}
    err = max(err, max(abs(diff.get(k, 0) - target.get(k, 0)) for k in set(diff) | set(target)))
check("Lemma 5.1: H(tf) - tHf = -2i fhat(-1)", err < 1e-12, f"max error {err:.2e}")

# (3.1): H(bf) - bHf = -2i(1-|z|^2) (int f k dm) K, on a grid of points t (truncated series for b, K, k)
err = 0.0
theta = np.linspace(0, 2 * np.pi, 257)[:-1]
t = np.exp(1j * theta)
for _ in range(10):
    z = 0.6 * rng.random() * np.exp(2j * np.pi * rng.random())
    c = rng.normal(size=ks.size) + 1j * rng.normal(size=ks.size)
    J = 120  # truncation of the power series of b; |z|^J is negligible
    bc = np.array([-z] + [(1 - abs(z) ** 2) * np.conj(z) ** (j - 1) for j in range(1, J)])
    bk = np.arange(J)
    pc, pk = mult(bc, bk, c, ks)
    H_bf = np.sum(H_coeffs(pc, pk)[:, None] * t[None, :] ** pk[:, None], axis=0)
    Hf = np.sum(H_coeffs(c, ks)[:, None] * t[None, :] ** ks[:, None], axis=0)
    b = (t - z) / (1 - np.conj(z) * t)
    K = 1 / (1 - np.conj(z) * t)
    # int f k dm with k(t) = t K(t) = sum_{j>=0} conj(z)^j t^{j+1}:  sum_{n>=1} c_{-n} conj(z)^{n-1}
    fk = sum(c[ks == -n][0] * np.conj(z) ** (n - 1) for n in range(1, Kmax + 1))
    lhs = H_bf - b * Hf
    rhs = -2j * (1 - abs(z) ** 2) * fk * K
    err = max(err, np.max(np.abs(lhs - rhs)))
check("(3.1): H(bf) - bHf = -2i(1-|z|^2)(int f k dm) K", err < 1e-9, f"max error {err:.2e}")

print()
print("Part 3. Zeros of the Hilbert transform of the Cantor measure (Lemma 6.1)")
print("-" * 60)
Kgen = 17
left = np.array([0.0])
for i in range(1, Kgen + 1):
    left = np.concatenate([left, left + 2 * 3.0 ** -i])
h = 3.0 ** -Kgen
mass = 2.0 ** -Kgen


def H_omega(x):
    """Hilbert transform int d omega(y)/(x-y) of the generation-Kgen approximation of the Cantor measure
    by uniform measures on the generation-Kgen intervals (x outside these intervals)."""
    return mass / h * np.sum(np.log(np.abs((x - left) / (x - left - h))))


worst = 1.0
signs_ok = True
ngaps = 0
for k in range(0, 4):
    # the first 2^k entries of `left` are the left ends of the Cantor intervals of generation k
    for a0 in sorted(left[: 2 ** k]):
        ngaps += 1
        a, b = a0 + 3.0 ** (-k - 1), a0 + 2 * 3.0 ** (-k - 1)
        G = b - a
        xl, xr = a + c0 * G, b - c0 * G
        signs_ok = signs_ok and H_omega(xl) > 0 > H_omega(xr)
        lo, hi = xl, xr
        for _ in range(60):
            mid = (lo + hi) / 2
            if H_omega(mid) > 0:
                lo = mid
            else:
                hi = mid
        zpos = (lo + hi) / 2
        worst = min(worst, min(zpos - a, b - zpos) / G)
check(f"Lemma 6.1: H omega(a + c0|G|) > 0 > H omega(b - c0|G|) in all {ngaps} gaps of generations 0-3", signs_ok)
print(f"      min over these gaps of dist(z, R minus G)/|G| = {worst:.4f}   (Lemma 6.1 guarantees >= c0 = {c0:.2e})")

print()
print("ALL CHECKS PASSED" if ok_all else "SOME CHECK FAILED")
