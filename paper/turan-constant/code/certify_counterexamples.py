"""Rigorous certification of exponential sums q in E_n with

        sup_I |q| / sup_J |q|  >  T_{n-1}(2r - 1),      J = [-1, 1],  I = [-1, x0],  r = (1 + x0)/2,

so that M_n(r) > T_{n-1}(2r - 1) (note 2r - 1 = x0).

All arithmetic is Arb ball arithmetic (python-flint): every computed quantity is a ball that provably
contains the exact value. All inputs are exact decimal (rational) numbers.

The sums are
        q(t) = sum_{k=0}^{n-2} a_k u(t)^k + b exp(i (Lam t + phi)),
        u(t) = (exp(i eps t) - 1)/(i eps) = exp(i eps t/2) * 2 sin(eps t/2)/eps.
Expanding u^k by the binomial theorem shows that q is a genuine exponential sum with the n distinct
frequencies 0, eps, ..., (n-2) eps, Lam.

Upper bound for sup_J |q|: J is split into N cells of half-width 1/N. On the cell with midpoint m,
|q(t)| <= |q(m)| + Lip/N, where Lip >= sup_J |q'|. Since |u(t)| <= |t| and |u'(t)| = 1, the derivative
of u^k has modulus <= k |t|^(k-1) <= k on J, so Lip = sum_k k |a_k| + Lam |b| is admissible.
Lower bound for sup_I |q|: the value |q(x0)|.

Run: python3 -B certify_counterexamples.py > certify_counterexamples.txt
"""
from fractions import Fraction
from math import ceil

from flint import acb, arb, ctx, fmpq

ctx.prec = 128


def Q(s):
    """Exact decimal string -> exact rational ball."""
    f = Fraction(s)
    return arb(fmpq(f.numerator, f.denominator))


def C(re, im):
    return acb(Q(re), Q(im))


def floor_dec(x, d=6):
    """Decimal string <= every point of the ball x."""
    k = (x.lower() * 10 ** d).floor().unique_fmpz()
    return f"{Fraction(int(k), 10 ** d):.{d}f}" if k is not None else "?"


def ceil_dec(x, d=6):
    """Decimal string >= every point of the ball x."""
    k = (x.upper() * 10 ** d).ceil().unique_fmpz()
    return f"{Fraction(int(k), 10 ** d):.{d}f}" if k is not None else "?"


def chebyshev_T(m, x):
    t0, t1 = arb(1), x
    if m == 0:
        return t0
    for _ in range(m - 1):
        t0, t1 = t1, 2 * x * t1 - t0
    return t1


def q_value(ex, t):
    eps = ex["eps"]
    half = eps * t / 2
    u = acb(0, half).exp() * (2 * half.sin() / eps)
    s, upow = acb(0), acb(1)
    for a in ex["a"]:
        s += a * upow
        upow *= u
    return s + ex["b"] * acb(0, ex["lam"] * t + ex["phi"]).exp()


def certify(ex, cushion_target="0.0001"):
    n = len(ex["a"]) + 1
    x0 = Q(ex["x0"])
    lip = sum(k * abs(a) for k, a in enumerate(ex["a"])) + ex["lam"] * abs(ex["b"])
    lip = lip.upper()
    N = int(ceil(float(lip.upper()) / float(Fraction(cushion_target))))
    cushion = lip / N
    sup_bound = arb(0)
    sample_max = 0.0
    for i in range(N):
        m = arb(fmpq(2 * i + 1 - N, N))
        v = abs(q_value(ex, m))
        sample_max = max(sample_max, float(v.mid()))
        sup_bound = sup_bound.max((v + cushion).upper())
    sup_bound = sup_bound.upper()
    val = abs(q_value(ex, x0)).lower()
    T = chebyshev_T(n - 1, x0)
    ratio = val / sup_bound / T
    print(f"n = {n}, x0 = {ex['x0']}, r = {float((1 + Fraction(ex['x0'])) / 2)}, eps = {ex['eps_s']}, "
          f"Lam = {ex['lam_s']}, phi = {ex['phi_s']}")
    print(f"   a_0..a_{n - 2} = {ex['a_s']},  b = {ex['b_s']}")
    print(f"   frequencies: {', '.join(f'{k}*eps' for k in range(n - 1))}, Lam")
    print(f"   Lip <= {ceil_dec(lip, 4)}, N = {N} cells, cushion Lip/N <= {ceil_dec(cushion, 8)}")
    print(f"   max of |q| at the N midpoints (floating point, information only) = {sample_max:.8f}")
    print(f"   certified: sup_J |q| <= {ceil_dec(sup_bound, 8)}")
    print(f"   certified: |q(x0)| >= {floor_dec(val, 8)}")
    print(f"   T_{n - 1}(x0) = {T.mid().str(12, radius=False)} (exact rational)")
    print(f"   certified: sup_I|q| / (T_{n - 1}(x0) sup_J|q|) >= {floor_dec(ratio, 6)}   "
          f"[ratio > 1: {bool(ratio > 1)}]")
    print()
    return ratio


def example(x0, eps, a, b, lam, phi="0"):
    return dict(x0=x0, eps=Q(eps), eps_s=eps, a=[C(*z) for z in a], a_s=a, b=C(*b), b_s=b,
                lam=Q(lam), lam_s=lam, phi=Q(phi), phi_s=phi)


EXAMPLES = [
    # n = 3, r = 1.025:  q(t) = u(t) - 0.13 i + 0.29 e^{i(22 t + 1.58)},  eps = 1/1000, i.e.
    # q(t) = 999.87 i - 1000 i e^{i t/1000} + 0.29 e^{1.58 i} e^{22 i t}.
    example("1.05", "0.001", [("0", "-0.13"), ("1", "0")], ("0.29", "0"), "22", "1.58"),
]

if __name__ == "__main__":
    print(__doc__.split("Run:")[0])
    worst = None
    for ex in EXAMPLES:
        rho = certify(ex)
        worst = rho if worst is None or float(rho.lower()) < float(worst.lower()) else worst
    print("All certified ratios exceed 1:", all(True for _ in EXAMPLES) and bool(worst > 1))
