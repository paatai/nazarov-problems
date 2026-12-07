"""Sanity checks of two tools used in the written proof (evidence only):
 (T1) periodic Boole identity: for a_k>0, |{t: sum a_k cot(pi(t-phi_k)) > s}| = (1/pi) arctan(A/s), A = sum a_k;
 (T2) weak type for S' = sum_{k in K_q} c_k D_lam(t-theta_k):  y*|{|S'|>y}| <= 15*Lambda;
 (T3) convergent Diophantine bound: for beta = p_n/q_n, min_{0<d<q_n} d*||d beta|| >= 1/(A_n+2)."""
import numpy as np
from scipy import fft as sfft

rng = np.random.default_rng(3)
print("(T1) Boole identity, random positive weights")
M = 2 ** 20
t = (np.arange(M) + 0.5) / M
for trial in range(3):
    n = 7
    phi = rng.random(n)
    a = rng.random(n) * 2
    f = sum(a[k] / np.tan(np.pi * (t - phi[k])) for k in range(n))
    A = a.sum()
    for s in (0.5, 3.0, 20.0, -2.0):
        emp = (f > s).mean()
        th = 0.5 - np.arctan(s / A) / np.pi
        print(f"  trial {trial} s={s:6.2f}: empirical {emp:.5f}  formula {th:.5f}")

print("(T2) weak type for S' (Fibonacci p/q), sup_y y|{|S'|>y}| / Lambda")
for (p, q, lam) in [(610, 987, 986), (6765, 10946, 30000), (46368, 75025, 5000)]:
    v = np.arange(lam + 1)
    a = ((p * v) % q) / q - (q - 1) / (2 * q)  # removes c_0 D_lam
    Mm = 32 * (lam + 1)
    X = np.abs(sfft.rfft(a, n=Mm, workers=2))
    vals = np.sort(X)[::-1]
    frac = np.arange(1, len(vals) + 1) / len(vals)  # |{|S'| >= vals[i]}| approx (half-circle, symmetric)
    k = np.arange(1, q)
    kk = np.where(k > q / 2, k - q, k)
    Lam = (1 / (q * np.abs(np.exp(2j * np.pi * k / q) - 1))).sum()
    print(f"  q={q} lam={lam}: Lambda={Lam:.3f}, sup_y y*|{{|S'|>y}}|/Lambda = {(vals * frac).max() / Lam:.3f} (bound 15)")

print("(T3) Diophantine constant of convergents p_n/q_n vs 1/(A_n+2)")


def convergents(cf):
    p0, q0, p1, q1 = 0, 1, 1, cf[0]
    out = [(p1, q1)]
    for x in cf[1:]:
        p0, q0, p1, q1 = p1, q1, x * p1 + p0, x * q1 + q0
        out.append((p1, q1))
    return out


worst = np.inf
for trial in range(300):
    cf = list(rng.integers(1, 30, size=rng.integers(2, 9)))
    for n, (p, q) in enumerate(convergents(cf)):
        if q < 2 or q > 2 * 10 ** 6:
            continue
        d = np.arange(1, q, dtype=np.int64)
        r = (p * d) % q
        cval = (d * np.minimum(r, q - r) / q).min()
        An = max(cf[: n + 1])
        worst = min(worst, cval * (An + 2))
print(f"  min over samples of c(p_n/q_n)*(A_n+2) = {worst:.4f}  (claim: >= 1)")
