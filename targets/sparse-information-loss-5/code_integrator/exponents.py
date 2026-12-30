# Curated by Paata Ivanisvili
# Exact rational check of the exponent identities and inequalities used in the text of the paper.
from fractions import Fraction as F

bad = []
count = 0


def ck(name, cond, *info):
    global count
    count += 1
    if not cond:
        bad.append((name,) + info)


ps = [F(a, b) for b in (1, 2, 3, 5, 7, 10, 97) for a in range(b + 1, 12 * b, max(1, b // 3))]
for m in range(2, 9):
    for p in ps:
        r = m * p
        r1 = r / (r - 1)
        p1 = p / (p - 1)
        i = (m, p)
        # preliminaries
        ck("(r-1)r'=r", (r - 1) * r1 == r, i)
        ck("p/r", p / r == F(1, m), i)
        ck("1/r+1/p'<=1", 1 / r + 1 / p1 <= 1, i)
        # Lemma on [w]
        ck("[w]<=N^{p(m+1)/m}", r1 * (r - 1) / p == m, i)
        # dual part, two components
        ck("1+r/p'", 1 + r / p1 == 1 + m * (p - 1), i)
        ck("x^{1+mp}", 1 + m * (p - 1) + m == 1 + m * p, i)
        ck("1/(r'(r-1))", 1 / (r1 * (r - 1)) == 1 / r, i)
        # all components
        al = 1 / (1 + m * (p - 1))
        ck("(1-1/p)al", (1 - 1 / p) * al == 1 / (m * p + p1), i)
        ck("(p-1)al", (p - 1) * al == 1 / (m - 1 + p1), i)
        e = p / (2 * (r - 1))
        ck("e<1/m", e < F(1, m), i)
        th = p / (m * p + p - 1)
        ck("e<=theta", e <= th, i)
        ck("theta/p", th / p == 1 / (m * p + p - 1), i)
        ck("theta balance", th / m + (1 - th) * p * (m + 1) / m == p, i)
        if p >= 2:
            ck("direct<=dual p>=2", 1 / (2 * (r - 1)) <= 1 / (m * p + 2), i)
            ck("norm direct p>=2", p / (2 * (r - 1)) <= F(1, m + 1), i)
            tau = -r / (r + 2)
            ck("tau", -tau / r == 1 / (r + 2) and (1 + tau) / 2 == 1 / (r + 2), i)
        if p > 2:
            A = (m * p + 2) / F(m + 1)
            ck("crossing p>2", A / (m * p + 2) == F(1, m + 1) and (p - A) / (p - 2) == F(1, m + 1), i)
        if p < 2:
            A = p / (2 - p) / (1 / (2 * (r - 1)) + 1 / (2 - p))
            ck("crossing p<2", A / (2 * (r - 1)) == F(1, 2 * m - 1), i)
            ck("(5.7)", 1 - 2 / (2 - p) == -p / (2 - p), i)
        # D1
        s = (p - 1) / (p * (m - 1))
        ck("D1 a", p * s + p == (r - 1) / (m - 1), i)
        ck("D1 b", r * s + 1 == (r - 1) / (m - 1), i)
        ck("Hoelder 1/m", (r - 1) / m * F(m, m - 1) == (r - 1) / (m - 1), i)
        ck("Hoelder r'", (r - 1) / r * r1 == 1, i)
        ck("D2 power", 1 / ((r - 1) * r1) == 1 / r, i)
        # case distinction p<2
        ck("thr", (1 / (m * p + p1) >= 1 / (2 * m * p - 2)) == (m * p >= 2 + p1), i)
        ck("thr2", (F(1) / (m - 1 + p1) >= F(1, 2 * m - 1)) == (p1 <= m), i)
        # examples
        ss = max(F(2), p1)
        ck("sigma(B_I)", 1 / ((r - 1) * r1) == 1 / r and 1 / r + 1 / r1 == 1, i)
        ck("chi^r", r1 * (r - 1) == r, i)
        ck("third ex.", 2 * (r - 1) + p == 2 * m * p + p - 2, i)
        ck("2^k (c2)", (r - 1) - p / r1 - p * (m - 1) == -1 + F(1, m), i)
        ck("J (c2)", p / 2 - p / r1 + 1 - F(1, m) == 1 - p / 2, i)
        ck("type P exponent", F(1, m) + (m - 1) * (1 + F(1, m)) == m, i)
        ck("type D form", 2 - 1 / p + m - 1 / p1 == m + 1, i)
        ck("type D norm f", (1 - r) * m / r == 1 / p - m, i)
        ck("type P sum", -r + r / r1 == -1, i)
        ck("gamma_1", max(1 / (m * p + p - 1), 1 / (m * p + 1)) == 1 / (m * p + min(F(1), p - 1)), i)
        ck("Schur p,s", max(F(0), F(1, 2) - 1 / p) == 1 / p1 - 1 / ss if p >= 2 else 1 / ss == 1 / p1, i)
        ck("N_* main", (F(1, 2) - 1 / p + 1 / p + 1 / ss == 1) if p >= 2 else (1 / p + 1 / ss == 1), i)
print(count, "checks,", len(bad), "failures")
print(bad[:10])
