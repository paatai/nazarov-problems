"""Independent numerical checks for paper audit 2 (evidence only, single-threaded, standard library).

1. Lemma 4.3: fourth moment of lacunary sine sums, exact count versus closed form.
2. Lemma 7.1: crossing bound |C+ symmetric-difference C-| <= 4*eta for axis-parallel squares and diagonal layers.
3. Proposition 7.2, line 616: which layer the disc B_k = B(p - R e_perp, R) contains.
4. Line 176: |K(x,y)-K(x',y)| + |K(y,x)-K(y,x')| for kernels with |grad_x K| + |grad_y K| <= C/|x-y|^2.
5. Arithmetic of the constants quoted in Sections 6-10.
"""
import itertools
import math
import random


def fourth_moment_exact(k):
    """(1/16) * sum of eps1*eps2*eps3*eps4 over solutions of sum eps_r 2^{i_r} = 0, i_r in {0..k-1}."""
    entries = [(i, e) for i in range(k) for e in (1, -1)]
    total = 0
    for q in itertools.product(entries, repeat=4):
        if sum(e * (1 << i) for i, e in q) == 0:
            total += q[0][1] * q[1][1] * q[2][1] * q[3][1]
    return total / 16


def fourth_moment_sampled(k):
    """Mean of F^4 over equispaced points; exact for a trigonometric polynomial of this degree."""
    m = 8 * (1 << k)
    s = 0.0
    for j in range(m):
        t = j / m
        f = sum(math.sin(2 * math.pi * (1 << i) * t) for i in range(k))
        s += f ** 4
    return s / m


def check_lacunary():
    print("1. Lemma 4.3: int F^4 = (12k^2 - 6k - 24 max(k-2,0))/16 <= 3k^2/4")
    for k in range(1, 8):
        formula = (12 * k * k - 6 * k - 24 * max(k - 2, 0)) / 16
        exact = fourth_moment_exact(k)
        sampled = fourth_moment_sampled(k)
        ok = abs(exact - formula) < 1e-12 and abs(sampled - formula) < 1e-9 and formula <= 0.75 * k * k
        print(f"   k={k}: formula {formula:.4f}, exact count {exact:.4f}, sampled {sampled:.6f}, ok={ok}")


def interval_of_line_in_square(alpha, beta, sigma_eta):
    """Block coordinates: layer {p + t e + s e_perp}, e=(1,1)/sqrt2, e_perp=(-1,1)/sqrt2, p = 0.
    Point = ((t - s)/sqrt2, (t + s)/sqrt2). Square [x1,x2] x [y1,y2]; returns the t-interval (possibly empty)."""
    (x1, x2), (y1, y2) = alpha, beta
    r2 = math.sqrt(2)
    s = sigma_eta
    lo = max(r2 * x1 + s, r2 * y1 - s)
    hi = min(r2 * x2 + s, r2 * y2 - s)
    return (lo, hi) if lo <= hi else None


def length_sym_diff(a, b):
    la = 0.0 if a is None else a[1] - a[0]
    lb = 0.0 if b is None else b[1] - b[0]
    if a is None or b is None:
        return la + lb
    inter = max(0.0, min(a[1], b[1]) - max(a[0], b[0]))
    return la + lb - 2 * inter


def check_crossing(trials=200000, seed=1):
    print("2. Lemma 7.1: |C+ sym.diff. C-| <= 4 eta (random squares, diagonal layers)")
    rng = random.Random(seed)
    worst = 0.0
    for _ in range(trials):
        eta = 10 ** rng.uniform(-6, -1)
        ell = 10 ** rng.uniform(-6, 1)
        cx, cy = rng.uniform(-2, 2), rng.uniform(-2, 2)
        sq = ((cx - ell / 2, cx + ell / 2), (cy - ell / 2, cy + ell / 2))
        cp = interval_of_line_in_square(sq[0], sq[1], eta)
        cm = interval_of_line_in_square(sq[0], sq[1], -eta)
        worst = max(worst, length_sym_diff(cp, cm) / eta)
    print(f"   max |C+ sym.diff. C-|/eta over {trials} squares: {worst:.6f} (claim <= 4)")


def check_line616():
    print("3. Line 616: B_k = closed disc of centre p_k - R_k e_perp, radius R_k = 1/(4 eta_k)")
    for eta in (1e-3, 1e-6):
        R = 1 / (4 * eta)
        for t in (-0.5, 0.0, 0.5):
            lower = t * t + (R - eta) ** 2  # point p + t e - eta e_perp (lower layer)
            upper = t * t + (R + eta) ** 2  # point p + t e + eta e_perp (upper layer)
            print(f"   eta={eta:g} t={t:+.1f}: lower layer inside: {lower <= R * R}, upper layer inside: {upper <= R * R}")
    print("   With '\\mp' the lower sign is '+', i.e. the upper layer, which is outside: the wording needs '\\pm'.")


def check_CK():
    print("4. Line 176: one difference <= C|x-x'|/(|x-y|(|x-y|-|x-x'|)) <= 2C|x-x'|/|x-y|^2;")
    print("   the mean value theorem as written gives 4C per difference, i.e. 8C for the sum in (1.2).")
    worst = 0.0
    for r in (1.0,):
        for h in [r / 2 * j / 1000 for j in range(1, 1001)]:
            integral = h / (r * (r - h))
            worst = max(worst, integral * r * r / h)
    print(f"   sup over |x-x'| <= |x-y|/2 of integral bound / (C|x-x'|/|x-y|^2) = {worst:.6f} (so C_K = 2C + 2C = 4C)")


def check_arithmetic():
    print("5. Constants")
    rows = [
        ("Lemma 4.2: 4/0.96", 4 / 0.96, "<= 4.2"),
        ("Prop 4.5: 4.2/48", 4.2 / 48, "<= 0.1"),
        ("Prop 6.5 (W4)_a, my bound 28.1+12.2+12.2/3+4", 28.1 + 12.2 + 12.2 / 3 + 4, "<= 48.4"),
        ("Prop 7.2: (5/8)/sqrt2", 0.625 / math.sqrt(2), "> 0.44"),
        ("Lemma 9.1 node bound 8/pi+1/16+4", 8 / math.pi + 1 / 16 + 4, "<= 6.7"),
        ("Lemma 9.2(i) (12/pi+16)*1.6/(1-2^-24)+(16/pi)2^-14", (12 / math.pi + 16) * 1.6 / (1 - 2 ** -24) + (16 / math.pi) * 2 ** -14, "<= 31.8"),
        ("Lemma 9.2(ii) 8+8/pi+8/(1-2^-24)+(2^8+3*2^9+4pi)2^-14", 8 + 8 / math.pi + 8 / (1 - 2 ** -24) + (2 ** 8 + 3 * 2 ** 9 + 4 * math.pi) * 2 ** -14, "<= 18.7"),
        ("Prop 9.3 cases 31.8+12.2, 18.7+12.2, 50.5+12.2", (31.8 + 12.2, 18.7 + 12.2, 50.5 + 12.2), "44, 30.9, 62.7"),
        ("Prop 9.3 failure (8/pi)*7.7e-4", 8 / math.pi * 7.7e-4, ">= 1.9e-3"),
        ("Prop 10.1 31.8+3*12.2+3*12.2, 50.5+73.2", (31.8 + 6 * 12.2, 50.5 + 73.2), "105.0, 123.7"),
        ("Lemma 8.1: 1-2/sqrt3+2/(3 sqrt3)", 1 - 2 / math.sqrt(3) + 2 / (3 * math.sqrt(3)), "> 0"),
        ("Lemma 8.1: sqrt(2 e^-8)", math.sqrt(2 * math.exp(-8)), "<= 0.026"),
    ]
    for name, val, claim in rows:
        if isinstance(val, tuple):
            vs = ", ".join(f"{v:.4f}" for v in val)
        else:
            vs = f"{val:.6g}"
        print(f"   {name}: {vs} (claim {claim})")


if __name__ == "__main__":
    check_lacunary()
    check_crossing()
    check_line616()
    check_CK()
    check_arithmetic()
