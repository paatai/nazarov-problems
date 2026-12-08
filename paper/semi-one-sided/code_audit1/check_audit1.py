"""Independent numerical checks for paper audit 1 (single-threaded, standard library only).

Run:  python3 check_audit1.py
"""

import math

E = math.e
ok_all = True


def report(label, ok, detail=""):
    global ok_all
    ok_all &= bool(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {label}  {detail}")


def prop53_logbound(delta, s):
    """log of delta^{1/12} [ (e/2) (2 + (1/2) log(1/delta))^{1/3} ]^s (Prop 5.3 without the prefactor)."""
    return math.log(delta) / 12 + s * (math.log(E / 2) + math.log(2 + 0.5 * math.log(1 / delta)) / 3)


def main():
    # 1. The bound of Prop 5.3 is not monotone in delta (paragraph after Lemma 2.6 says it increases).
    s = 10.0
    lo, hi = prop53_logbound(1e-6, s), prop53_logbound(1 / 20, s)
    print(f"INFO  Prop 5.3 log-bound, s=16a|S_far|=10: delta=1e-6 -> {lo:.4f}, delta=1/20 -> {hi:.4f}")
    report("Prop 5.3 bound is NOT increasing in delta (value at 1e-6 exceeds value at 1/20)", lo > hi)
    # derivative sign: d/d(delta) has the sign of 12 + 3 log(1/delta) - 12 s
    turn = math.exp(-(4 * s - 4))
    print(f"INFO  increasing only for log(1/delta) > 4s-4, i.e. delta < {turn:.3e}")
    report("Prop 5.3 bound -> 0 as delta -> 0 (so the delta = 0 case is still a limit)",
           prop53_logbound(1e-300, 1.0) < prop53_logbound(1e-30, 1.0) < 0)

    # 2. Prop 4.3: c(r) = 16 log(1/r)(1+r)/(1-r); series coefficients (k-1)/(k(k+1)) >= 0, so c(r) > 32.
    c = lambda r: 16 * math.log(1 / r) * (1 + r) / (1 - r)
    report("Prop 4.3: c(r) > 32 on a grid of r in (0,1)", all(c(i / 1000) > 32 for i in range(1, 1000)))
    report("Prop 4.3: c(1/2) = 48 log 2", abs(c(0.5) - 48 * math.log(2)) < 1e-12)
    report("Prop 4.3: c(r) decreasing in r (grid)", all(c(i / 1000) > c((i + 1) / 1000) for i in range(1, 998)))

    # 3. Lemma 4.2 entropy step: w log(1/w) + (1-w) log(1/(1-w)) <= log 2.
    report("Lemma 4.2: binary entropy <= log 2",
           all(-(w * math.log(w) + (1 - w) * math.log(1 - w)) <= math.log(2) + 1e-15
               for w in [i / 10000 for i in range(1, 10000)]))

    # 4. Prop 5.4: offset and 2u + u3 = 1.
    off = 0.5 * math.log(2) + 0.25 * math.log(5 / 3) + 0.25 * math.log(2)
    report("Prop 5.4: offset (1/2)log2 + (1/4)log(5/3) + (1/4)log2 < 1", off < 1, f"{off:.4f}")
    for ep in (0.01, 0.5, 3.0):
        u, u3 = ep / (2 * (1 + ep)), 1 / (1 + ep)
        report(f"Prop 5.4: 2u + u3 = 1 for eta'={ep}", abs(2 * u + u3 - 1) < 1e-15)

    # 5. Thresholds: coefficient bookkeeping.
    # Theorem B: C/12 > 4 kappa log2 + (16/3) sigma  <=>  C > 48 kappa log2 + 64 sigma.
    report("Thm B: 12 * (16/3) = 64", abs(12 * 16 / 3 - 64) < 1e-12)
    # Theorem C: C/24 > 4 kappa log2 + 16 log(192/eta)  <=>  C > 96 kappa log2 + 384 log(192/eta).
    report("Thm C: 24*4 = 96 and 24*16 = 384", 24 * 4 == 96 and 24 * 16 == 384)
    # Cor D.2: C/16 > 4 kappa log2 + 49 log(19600 q0^2/eta)  <=>  C > 64 kappa log2 + 784 log(...).
    report("Cor D.2: 16*4 = 64 and 16*49 = 784; 4900*4 = 19600", 16 * 4 == 64 and 16 * 49 == 784 and 4900 * 4 == 19600)
    # Cor D.1: 49 * 2 = 98 and 98 * 16 = 1568 < 1600.
    report("Cor D.1: 49*2*16 = 1568 < 1600", 49 * 2 * 16 == 1568 < 1600)
    # Section 8 list: heads in one scale, 7 (32/eta)^d <= (224/eta)^n for 1 <= d <= n.
    report("Sec 8: 7*(32/eta)^d <= (224/eta)^n, 1<=d<=n<=30, eta in {1, 0.5, 0.01}",
           all(7 * (32 / eta) ** d <= (224 / eta) ** n * (1 + 1e-12)
               for eta in (1.0, 0.5, 0.01) for n in range(1, 31) for d in range(1, n + 1)))

    # 6. Remark 8.3: |h^(1)| = (4G/pi)(log(1/G) + K) and the ratio limit 4/(pi e).
    y = 1e4
    K = 0.5 * math.log(2 - math.exp(-2 * y))
    logInvG = (y - K) / 2
    ratio = (4 / math.pi) * (logInvG + K) / (E * (1 + logInvG))
    report("Rem 8.3: ratio close to 4/(pi e) at y=1e4", abs(ratio - 4 / (math.pi * E)) < 1e-3, f"{ratio:.5f}")
    report("Rem 8.3: int_{|t|<1/4} e^{-2 pi i t} dt = 1/pi", abs(math.sin(math.pi / 2) / math.pi - 1 / math.pi) < 1e-15)

    # 7. Section 1.2 example: int_R (1+x^2)^{-2} dx = pi/2 (midpoint rule on [-200, 200] plus tail bound).
    n, A = 400000, 200.0
    hstep = 2 * A / n
    val = sum(hstep / (1 + (-A + (i + 0.5) * hstep) ** 2) ** 2 for i in range(n))
    report("Sec 1.2: int (1+x^2)^{-2} = pi/2", abs(val - math.pi / 2) < 1e-5, f"{val:.6f}")

    print("\nALL PASS" if ok_all else "\nSOME CHECK FAILED")
    return ok_all


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
