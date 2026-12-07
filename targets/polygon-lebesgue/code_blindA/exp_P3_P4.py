"""Evidence for P3/P4 and for P2 with small c / random p.  Evidence only."""
import numpy as np
from fractions import Fraction
from mpmath import mp, mpf, sqrt as msqrt
from common import I_lambda_rational, I_lambda_irrational, target, l1_norm_trigpoly

R = 2 ** 2.5
mp.dps = 40


def I_extrap_coeffs(a):
    i16 = l1_norm_trigpoly(a, 16)
    i32 = l1_norm_trigpoly(a, 32)
    return i32 + (i32 - i16) / (R - 1)


def cf_value(cf_head, tail_golden=True):
    """alpha = [0; cf_head..., then all ones] (tail = golden-ratio tail), as an mpf."""
    x = (msqrt(5) + 1) / 2 if tail_golden else mpf(10) ** 30
    for a in reversed(cf_head):
        x = a + 1 / x
    return 1 / x


def convergents(cf):  # cf = [a1, a2, ...] for alpha = [0; a1, a2, ...]
    p0, q0, p1, q1 = 0, 1, 1, cf[0]
    out = [(p1, q1)]
    for a in cf[1:]:
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        out.append((p1, q1))
    return out


def frac_coeffs_mp(alpha, lam):
    # {alpha v} accurately: alpha given as mpf; use exact split alpha = a_hi + a_lo in doubles
    a_hi = float(alpha)
    a_lo = float(alpha - mpf(a_hi))
    v = np.arange(lam + 1, dtype=np.float64)
    x = a_hi * v
    fx = x - np.floor(x)
    y = fx + a_lo * v
    return y - np.floor(y)


print("=== golden ratio: I_lam vs (2/pi^3) log^2 lam ===")
phi = cf_value([], True)  # = 1/phi = 0.618...
for lam in [10 ** k for k in range(2, 8)] + [3 * 10 ** 7]:
    I = I_extrap_coeffs(frac_coeffs_mp(phi, lam))
    T = target(lam)
    print(f"  lam={lam:9d} I={I:9.4f} target={T:9.4f} diff={I - T:7.4f} I/log^2={I / np.log(lam) ** 2:.5f}"
          f"  (2/pi^3={2 / np.pi ** 3:.5f})", flush=True)

print("\n=== P3: alpha = [0; 1 x9, a, 1, 1, ...] with huge partial quotient a ===")
for a_big in (1000, 100000):
    head = [1] * 9 + [a_big]
    alpha = cf_value(head, True)
    cv = convergents(head + [1, 1, 1])
    qn = cv[8][1]
    qn1 = cv[9][1]
    print(f"  a={a_big}: q_n={qn}, q_(n+1)={qn1}")
    for lam in sorted({qn, 3 * qn, 30 * qn, 300 * qn, 3000 * qn, 30000 * qn, qn1 - 1}):
        if lam > 7_000_000 or lam >= qn1:
            continue
        I = I_extrap_coeffs(frac_coeffs_mp(alpha, lam))
        T3 = 2 / np.pi ** 3 * (np.log(lam) ** 2 - np.log(lam / qn) ** 2)
        print(f"    lam={lam:9d} I={I:8.4f} P3-target={T3:8.4f} diff={I - T3:7.4f} "
              f"| naive (2/pi^3)log^2={target(lam):8.4f}", flush=True)

print("\n=== P2 with smaller c: p/q = [0; 1 x6, A, 1 x k] ===")
for A in (10, 50, 300):
    for k in (12, 18):
        cf = [1] * 6 + [A] + [1] * k
        p, q = convergents(cf)[-1]
        # c = min_{0<d<q} d * ||p d / q||
        d = np.arange(1, q, dtype=np.int64)
        r = (p * d) % q
        cval = (d * np.minimum(r, q - r) / q).min()
        for lam in sorted({q // 16, q - 1, 16 * q}):
            if lam < 2 or lam > 4_000_000:
                continue
            I = I_extrap_coeffs(((p * np.arange(lam + 1, dtype=np.int64)) % q) / q)
            T = target(lam, q)
            print(f"  A={A:4d} q={q:8d} c={cval:.4f} lam={lam:9d} I={I:8.4f} target={T:8.4f} diff={I - T:7.4f}",
                  flush=True)

print("\n=== P2 for random p, q prime ===")
rng = np.random.default_rng(7)
from sympy import prevprime
for qq in (10 ** 4, 10 ** 5, 10 ** 6):
    q = int(prevprime(qq))
    for trial in range(3):
        p = int(rng.integers(1, q))
        d = np.arange(1, q, dtype=np.int64)
        r = (p * d) % q
        cval = (d * np.minimum(r, q - r) / q).min()
        lam = q - 1
        I = I_extrap_coeffs(((p * np.arange(lam + 1, dtype=np.int64)) % q) / q)
        T = target(lam, q)
        print(f"  q={q:8d} p={p:8d} c={cval:.5f} lam=q-1 I={I:8.4f} target={T:8.4f} diff={I - T:7.4f}",
              flush=True)
