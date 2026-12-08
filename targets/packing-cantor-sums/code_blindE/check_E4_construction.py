"""Trace the E4 construction (Steps 2-4) in high precision for a concrete alpha (evidence only).

alpha = 1 + eta0 with eta0 = sqrt(2)*1e-6, a = 0.2, b = a^(1/alpha). For M = 3 and q = 1, inequality (4.1),
||q alpha|| <= (c/(2M)) a^(L+Mq), holds directly. Build j_b, k_b, n as in Steps 3-4 and check that the M indices
j_b + i q satisfy the three conditions of N(a^n), computing N(a^n) near the top of the range in log space.
"""
import mpmath as mp

mp.mp.dps = 60
a = mp.mpf("0.2")
eta0 = mp.sqrt(2) * mp.mpf("1e-6")
alpha = 1 + eta0
la = mp.log(1 / a)
lb = la / alpha
b = mp.e ** (-lb)
da, db = mp.log(2) / la, mp.log(2) / lb
s = da + db
lam_star = (1 - a) / (1 - b)
rho_star = min(4 * a, b, mp.mpf(1) / 4)
L = next(l for l in range(0, 100) if a ** l <= rho_star)
c = 1 / (8 * lb)
x_star = mp.log(lam_star) / lb
j0 = int(mp.ceil((abs(x_star) + 2) / alpha))
M, q = 3, 1
p = int(mp.nint(q * alpha))
eta = q * alpha - p
print(f"s={mp.nstr(s, 6)} L={L} c={mp.nstr(c, 6)} x*={mp.nstr(x_star, 6)} j0={j0} p={p} eta={mp.nstr(eta, 6)}")
print("(4.1):", abs(eta) <= c / (2 * M) * a ** (L + M * q))
tau = c / 2 * a ** (L + (M - 1) * q)
# Step 3: y_t = j0*alpha + t*eta; find t, m with |y_t - x* - m| <= |eta|/2
y0 = j0 * alpha
m = int(mp.ceil(y0 - x_star))  # smallest integer shift with x*+m >= y0 (eta > 0)
t = int(mp.nint((x_star + m - y0) / eta))
jb, kb = j0 + t * q, t * p + m
err_b = jb * alpha - kb - x_star
print(f"j_b={jb} k_b={kb} |err_b|={mp.nstr(abs(err_b), 6)} <= tau={mp.nstr(tau, 6)}: {abs(err_b) <= tau}")
n = jb + (M - 1) * q + L
print(f"n={n}")


def counts(j, n):
    """Return (k, ok) for index j at scale r = a^n, using k = nearest integer to j*alpha - x*."""
    k = int(mp.nint(j * alpha - x_star))
    if k < 0:
        return k, False
    # |lam_jk - lam*| <= r/(2(1-b)a^j)  <=>  lam* |e^Delta - 1| <= a^(n-j)/(2(1-b))
    Delta = lb * (j * alpha - k - x_star)
    ok = (a ** (n - j) <= rho_star) and (lam_star * abs(mp.e ** Delta - 1) <= a ** (n - j) / (2 * (1 - b)))
    return k, ok


for i in range(M):
    ji, ki = jb + i * q, kb + i * p
    Delta = lb * (ji * alpha - ki - x_star)
    ok = (a ** (n - ji) <= rho_star) and (lam_star * abs(mp.e ** Delta - 1) <= a ** (n - ji) / (2 * (1 - b)))
    print(f"i={i}: j={ji} k={ki} n-j={n - ji} condition holds: {ok}")
# N(a^n): only j with n - j >= L can count; tolerances shrink like a^(n-j), so scan n-j in [L, L+40]
N = sum(1 for d in range(L, L + 41) if counts(n - d, n)[1])
print(f"N(a^n) (scanning n-j <= L+40) = {N} >= M={M}: {N >= M}")
