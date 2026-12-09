"""Rigorous certification for R5:  R_p(f) < 1 for all p in [1, P_END], for one explicit odd
symmetric f on {-1,1}^n (n odd).

f(x) = F(k), k = #{i: x_i=+1}, m=(n-1)/2, F(n-k) = -F(k),
F(m+j) = h_j = N_j / D  (exact rationals, 1<=j<=K),  F(k) = 1 for k >= m+K+1.
E f = 0 exactly (oddness), so R_p = E|grad f|^p / E|f|^p.

By the symmetry x -> -x (k -> n-k, f -> -f, |grad f| unchanged):
  E|grad f|^p = 2 sum_{k=m+1}^{m+K+1} w_k G_k^{p/2}          (G_k = 0 for k >= m+K+2)
  E|f|^p      = 2 sum_{k=m+1}^{m+K}   w_k |h_{k-m}|^p + tail,  tail = 2 sum_{k>=m+K+1} w_k  (exact rational)
with w_k = C(n,k)/2^n (exact integers) and
  G_k = k((F(k)-F(k-1))/2)^2 + (n-k)((F(k)-F(k+1))/2)^2   (exact rationals).
On a p-interval [a,b], each term t^p (t>0 fixed) is monotone in p, so
  sup_p E|grad f|^p <= 2 sum w_k max(G_k^{a/2}, G_k^{b/2}),
  inf_p E|f|^p      >= 2 sum w_k min(|h|^a, |h|^b) + tail.
All quantities are evaluated in arb ball arithmetic (python-flint); an interval is certified when
upper(sup num) < lower(inf den).  A second, independent check evaluates num-den with p itself an
arb ball covering [a,b].
"""
import sys
from fractions import Fraction
import flint
from flint import arb, fmpz, fmpq

flint.ctx.prec = 160


def load_h(path, D):
    """either floats h_j in (0,1] (rounded to N_j/D) or, for certificate files, the integers N_j."""
    rows = [l.split()[0] for l in open(path) if l.strip() and not l.startswith("#")]
    if all(r.isdigit() for r in rows):
        N = [int(r) for r in rows]
        assert all(1 <= x <= D for x in N)
        return N
    vals = [float(r) for r in rows]
    N = [max(1, min(D, int(round(v * D)))) for v in vals]
    return N


def setup(n, N, D):
    assert n % 2 == 1
    m = (n - 1) // 2
    K = len(N)
    F = {}
    for j in range(1, K + 1):
        F[m + j] = Fraction(N[j - 1], D)
    for k in range(m + K + 1, m + K + 3):
        F[k] = Fraction(1)
    F[m] = -F[m + 1]
    # exact binomials C(n,k), k=m+1..m+K+1
    C = {}
    c = fmpz.bin_uiui(n, m + 1)
    C[m + 1] = c
    for k in range(m + 2, m + K + 2):
        c = c * (n - k + 1) // k
        C[k] = c
    assert C[m + K + 1] == fmpz.bin_uiui(n, m + K + 1)
    two_n = fmpz(2) ** n
    S_win = sum((C[k] for k in range(m + 1, m + K + 1)), fmpz(0))  # k = m+1..m+K
    # 2*sum_{k=m+1}^{n} C(n,k) = 2^n  (n odd)  =>  tail = (2^n - 2*S_win)/2^n
    tail_num = two_n - 2 * S_win
    assert tail_num > 0
    G = {}
    for k in range(m + 1, m + K + 2):
        G[k] = k * ((F[k] - F[k - 1]) / 2) ** 2 + (n - k) * ((F[k] - F[k + 1]) / 2) ** 2
        assert G[k] > 0
    return m, K, F, C, two_n, tail_num, G


def to_arb(q):
    q = Fraction(q)
    return arb(fmpq(q.numerator, q.denominator))


def bounds(n, data, a, b):
    """a,b Fractions; returns (sup_num, inf_den) as arb balls (rigorous)."""
    m, K, F, C, two_n, tail_num, G = data
    A, B = to_arb(a), to_arb(b)
    inv2n = arb(1) / arb(two_n)
    num = arb(0)
    for k in range(m + 1, m + K + 2):
        g = to_arb(G[k])
        lg = g.log()
        t1 = (A / 2 * lg).exp()
        t2 = (B / 2 * lg).exp()
        t = t2 if G[k] >= 1 else t1      # max over [a,b] of g^{p/2}
        num += arb(C[k]) * t
    num = 2 * num * inv2n
    den = arb(0)
    for k in range(m + 1, m + K + 1):
        h = to_arb(abs(F[k]))
        lh = h.log()
        tb = (B * lh).exp()               # |h|<=1 : min over [a,b] of |h|^p is at p=b
        if abs(F[k]) > 1:
            tb = (A * lh).exp()
        den += arb(C[k]) * tb
    den = 2 * den * inv2n + arb(tail_num) * inv2n
    return num, den


def ball_check(n, data, a, b):
    """independent check: p as a ball covering [a,b]; returns upper bound of num-den."""
    m, K, F, C, two_n, tail_num, G = data
    mid = (to_arb(a) + to_arb(b)) / 2
    rad = (to_arb(b) - to_arb(a)) / 2
    P = mid + arb(0, rad.upper())
    inv2n = arb(1) / arb(two_n)
    num = arb(0)
    for k in range(m + 1, m + K + 2):
        num += arb(C[k]) * (P / 2 * to_arb(G[k]).log()).exp()
    den = arb(0)
    for k in range(m + 1, m + K + 1):
        den += arb(C[k]) * (P * to_arb(abs(F[k])).log()).exp()
    diff = 2 * (num - den) * inv2n - arb(tail_num) * inv2n
    return diff


def certify(n, N, D, p0, p1, step, out):
    data = setup(n, N, D)
    todo = []
    a = p0
    while a < p1:
        b = min(p1, a + step)
        todo.append((a, b))
        a = b
    ok_count, worst = 0, None
    while todo:
        a, b = todo.pop(0)
        num, den = bounds(n, data, a, b)
        diff = ball_check(n, data, a, b)
        if num.upper() < den.lower() and diff.upper() < 0:
            ok_count += 1
            gap = den.lower() - num.upper()
            if worst is None or gap < worst[0]:
                worst = (gap, a, b, num, den)
        else:
            if b - a < Fraction(1, 10 ** 7):
                out.write(f"FAILED on [{float(a)}, {float(b)}]: num<= {num.upper()} den>= {den.lower()}\n")
                return False
            mid = (a + b) / 2
            todo[:0] = [(a, mid), (mid, b)]
    gap, a, b, num, den = worst
    out.write(f"certified {ok_count} p-intervals covering [{p0}, {p1}] (={float(p0)}..{float(p1)})\n")
    out.write(f"smallest certified gap inf(den)-sup(num) = {gap} on [{float(a)}, {float(b)}]\n")
    out.write(f"  there: sup E|grad f|^p <= {num.upper()},  inf E|f|^p >= {den.lower()}\n")
    return True


if __name__ == "__main__":
    n = int(sys.argv[1])
    path = sys.argv[2]
    D = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 6
    p0 = Fraction(sys.argv[4]) if len(sys.argv) > 4 else Fraction(1)
    p1 = Fraction(sys.argv[5]) if len(sys.argv) > 5 else Fraction(11122, 10000)
    step = Fraction(sys.argv[6]) if len(sys.argv) > 6 else Fraction(1, 500)
    N = load_h(path, D)
    out = sys.stdout
    out.write(f"n={n}, K={len(N)}, denominator D={D}, p-range [{p0},{p1}], initial step {step}\n")
    res = certify(n, N, D, p0, p1, step, out)
    out.write("RESULT: " + ("ALL CERTIFIED" if res else "NOT CERTIFIED") + "\n")
