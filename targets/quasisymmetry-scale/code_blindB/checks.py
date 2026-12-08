"""Elementary one-variable inequalities used in Lemma J (evidence; each also has a hand proof in the md file)."""
import numpy as np
from scipy.special import erfc, erf

ok = True

# 1. cosh(x/2) >= (1+|x|)/2
x = np.linspace(0, 60, 2_000_001)
m = np.min(np.cosh(x / 2) - (1 + x) / 2)
print("min cosh(x/2)-(1+x)/2 on [0,60] =", m)
ok &= m > 0

# 2. e^{-a}(2+sqrt(2 pi/a)) at a=sqrt 2, and monotone decreasing in a
a = np.linspace(np.sqrt(2), 50, 100001)
val = np.exp(-a) * (2 + np.sqrt(2 * np.pi / a))
print("e^{-a}(2+sqrt(2pi/a)) at a=sqrt2:", val[0], " decreasing:", bool(np.all(np.diff(val) < 0)))
ok &= val[0] <= 1 and np.all(np.diff(val) < 0)
print("2 e^{-a} sqrt(2pi/a) at a=sqrt2:", 2 * np.exp(-np.sqrt(2)) * np.sqrt(2 * np.pi / np.sqrt(2)))

# 3. (1+s) * min(1, 1.025/s + s e^{-sqrt2 cosh(s/2-5pi/4)}) <= 12  (second branch only for s >= 5pi/2)
s = np.linspace(1e-6, 200, 2_000_001)
glob = (1 + s) * 1.0
R = s / 2 - 5 * np.pi / 4
dec = np.where(s >= 5 * np.pi / 2, (1 + s) * (1.025 / s + s * np.exp(-np.sqrt(2) * np.cosh(np.maximum(R, 0)))), np.inf)
best = np.minimum(glob, dec)
print("sup_s (1+s)|v|/beta bound =", best.max(), " at s =", s[best.argmax()])
ok &= best.max() <= 12
s11 = 11.0
print("value of s(1+s)exp(-sqrt2 cosh(s/2-5pi/4)) at s=11:", s11 * (1 + s11) * np.exp(-np.sqrt(2) * np.cosh(s11 / 2 - 5 * np.pi / 4)))

# 4. erfc bound |erfc W| <= e^{-Re W^2}/(sqrt(pi) Re W) for Re W>0 (random complex W)
rng = np.random.default_rng(1)
W = rng.uniform(0.05, 6, 200000) + 1j * rng.uniform(-6, 6, 200000)
mask = np.real(W**2) > -30  # avoid overflow in erfc evaluation
W = W[mask]
lhs = np.abs(erfc(W))
rhs = np.exp(-np.real(W**2)) / (np.sqrt(np.pi) * np.real(W))
print("max |erfc W| / bound over", W.size, "samples:", np.max(lhs / rhs))
ok &= np.max(lhs / rhs) <= 1 + 1e-9

# 5. growth |erf W| <= (2/sqrt pi)|W| e^{max(0,-Re W^2)}
W2 = rng.uniform(-5, 5, 200000) + 1j * rng.uniform(-5, 5, 200000)
lhs = np.abs(erf(W2))
rhs = 2 / np.sqrt(np.pi) * np.abs(W2) * np.exp(np.maximum(0, -np.real(W2**2)))
print("max |erf W| / growth bound:", np.max(lhs / rhs))
ok &= np.max(lhs / rhs) <= 1 + 1e-9

# 6. product formula sin(k phi) = 2^{k-1} prod sin(phi + m pi/k)
phi = rng.uniform(0, 2 * np.pi, 1000)
err = 0
for k in range(1, 12):
    prod = np.prod([np.sin(phi + mm * np.pi / k) for mm in range(k)], axis=0)
    err = max(err, np.max(np.abs(np.sin(k * phi) - 2 ** (k - 1) * prod)))
print("product formula max error k<=11:", err)
ok &= err < 1e-9

# 7. Taylor-tail arithmetic: 1.05*0.5/0.81 <= 0.65 ; 0.65/0.35 <= 3/0.65^0... ; log(n/2)>=0.9 log n for n>=2^10
print("1.05*0.5/0.81 =", 1.05 * 0.5 / 0.81, "; log(2^9)/log(2^10) =", np.log(2**9) / np.log(2**10))
ok &= 1.05 * 0.5 / 0.81 <= 0.65

# 8. 4.04/log n <= 8.1/log(lambda_n): fails for n <= 50, holds for n >= 51 (the md file uses n >= 60)
n = np.arange(2, 10**6)
lam = n * (n + 1.0)
d = 8.1 / np.log(lam) - 4.04 / np.log(n)
print("4.04/log n <= 8.1/log lam fails exactly for n in [%d,%d]" % (n[d < 0].min(), n[d < 0].max()))
ok &= n[d < 0].max() < 60

print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
