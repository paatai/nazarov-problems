# Curated by Paata Ivanisvili
# Checks for constructor_A.md (N128: log-integrability fails for a B_2 spectrum).
# Parts 1, 2, 4 are exact (integers / fractions); part 3 uses mpmath with 2000 digits (evidence, not proof); part 5 checks the
# inequalities of the version with explicit primes. Nothing here is used in the proofs.
#  Blocks: F(p,D) = {4pk + (k^2 mod p) + D + 1 : k odd, |k| <= 2M-1}, M = floor((p+1)/4), p prime, p > 4D.
#  (1) sizes, gaps, Lagrange coefficients at 0 (|l_n(0)| <= 2M), and the B_2 property of Lambda_0 u F(p,6), Lambda_0 = {0,1,4,6}.
#  (2) one correction step for f_0 = 5 - 8z + 5z^4 - 2z^6, z = e^{ix}: moments of f_0 + g vanish exactly up to order 2M-1; ||g^||_1.
#  (3) two steps, p_1 = 29 and p_2 = 6163: B_2 property of Lambda_2, size of the corrections, |f_2| on J_1 and J_2.
#  (4) Theorem 3: r_k < Q/(4s) and the B_s property of the blocks for s = 2, 3, 4 and small p.
#  (5) the inequalities (A1)-(A4) for p_1 = 10^6 and the next step.
import sys
from fractions import Fraction
import mpmath as mp

F0 = {0: 5, 1: -8, 4: 5, 6: -2}


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def block(p, D):
    M = (p + 1) // 4
    return M, [4 * p * k + (k * k) % p + D + 1 for k in range(-(2 * M - 1), 2 * M, 2)]


def is_B2(S):
    S = sorted(S)
    seen = set()
    for i, a in enumerate(S):
        for b in S[:i]:
            if a - b in seen:
                return False
            seen.add(a - b)
    return True


def part1():
    ok = True
    worst = 0
    for p in [q for q in range(29, 300) if is_prime(q)] + [401, 601]:
        M, S = block(p, 6)
        Q = 4 * p
        s = sorted(S)
        ok &= len(set(S)) == 2 * M and all(2 * abs(n) > Q for n in S) and all(abs(n) < 2 * p * p for n in S)
        ok &= all(2 * (b - a) > 3 * Q for a, b in zip(s, s[1:]))
        ok &= is_B2(list(F0) + S)
        for n in S:
            num, den = 1, 1
            for l in S:
                if l != n:
                    num *= -l
                    den *= (n - l)
            r = abs(Fraction(num, den)) / (2 * M)
            ok &= r <= 1
            worst = max(worst, float(r))
    print("(1) blocks for 29 <= p < 300 and p = 401, 601, D = 6: all exact checks", "ok" if ok else "FAILED",
          "; largest |l_n(0)|/(2M) =", round(worst, 4))
    return ok


def part2():
    ok = True
    ok &= all(sum(c * t ** j for t, c in F0.items()) == 0 for j in range(3))
    for p in (29, 53, 101, 151):
        M, S = block(p, 6)
        f = {t: Fraction(c) for t, c in F0.items()}
        g = {}
        for n in S:
            den = 1
            for l in S:
                if l != n:
                    den *= (n - l)
            tot = Fraction(0)
            for t, c in F0.items():
                num = 1
                for l in S:
                    if l != n:
                        num *= (t - l)
                tot += c * Fraction(num, den)
            g[n] = -tot
        f.update(g)
        ok &= all(sum(c * t ** j for t, c in f.items()) == 0 for j in range(2 * M))
        print(f"(2) p={p:4d} M={M:3d}: moments of f_0+g vanish up to order {2*M-1}: {ok};  ||g^||_1 = {float(sum(abs(c) for c in g.values())):.3e}")
    return ok


def correction_mp(v, S):
    g = {}
    nums = {}
    for t in v:
        q = mp.mpf(1)
        for l in S:
            q *= (t - l)
        nums[t] = q
    for n in S:
        d = mp.mpf(1)
        for l in S:
            if l != n:
                d *= (n - l)
        g[n] = -mp.fsum(c * nums[t] / (t - n) for t, c in v.items()) / d
    return g


def absval(f, x):
    return abs(mp.fsum(c * mp.expj(t * x) for t, c in f.items()))


def part3():
    mp.mp.dps = 2000
    ok = True
    p1, p2 = 29, 6163
    ok &= is_prime(p2)
    v = {t: mp.mpf(c) for t, c in F0.items()}
    M1, S1 = block(p1, 6)
    g1 = correction_mp(v, S1)
    f1 = dict(v)
    f1.update(g1)
    D1 = max(abs(n) for n in f1)
    ok &= p2 > 4 * D1
    M2, S2 = block(p2, D1)
    g2 = correction_mp(f1, S2)
    f2 = dict(f1)
    f2.update(g2)
    b2 = is_B2(list(f2))
    ok &= b2
    n1 = mp.fsum(abs(c) for c in g1.values())
    n2 = mp.fsum(abs(c) for c in g2.values())
    print(f"(3) p1={p1}, D1={D1}, p2={p2}: Lambda_2 is B_2: {b2}; ||g1^||_1 = {mp.nstr(n1, 5)}; ||g2^||_1 = {mp.nstr(n2, 5)}")
    for name, p, M in (("f_2 on J_1", p1, M1), ("f_2 on J_2", p2, M2)):
        X = 1 / (4 * mp.e * p)
        worst = max(absval(f2, X * q / 8) for q in range(-8, 9))
        print(f"    {name}: |x| <= 1/(4 e p) = {mp.nstr(X, 4)}, max |f_2| = {mp.nstr(worst, 5)}, e^(-M) = {mp.nstr(mp.e**(-M), 5)};"
              f" M * mu(J) = {float(M / (4 * mp.pi * mp.e * p)):.4f}")
        ok &= worst <= mp.e ** (-M)
    return ok


def part4():
    from itertools import combinations_with_replacement
    ok = True
    for s, primes in ((2, (11, 13, 29, 61, 101)), (3, (11, 13, 29, 61, 101)), (4, (11, 13, 29, 41))):
        for p in primes:
            M = (p + 1) // 4
            b = 4 * s * p
            Q = b ** (s - 1)
            S = []
            for k in range(-(2 * M - 1), 2 * M, 2):
                r = sum(pow(k, j, p) * b ** (s - j) for j in range(2, s + 1))
                ok &= 0 <= r and 4 * s * r < Q
                S.append(Q * k + r)
            sums = [sum(c) for c in combinations_with_replacement(S, s)]
            ok &= len(sums) == len(set(sums))
    print("(4) B_s property and size of r_k for s = 2, 3, 4:", "ok" if ok else "FAILED")
    return ok


def part5():
    mp.mp.dps = 50
    ok = True
    p = mp.mpf(10) ** 6
    M = (p + 1) / 4
    DS = 6 * (4 + mp.log(p)) / (4 * p)
    a2 = 84 * M ** 2 * DS ** 3 * mp.e ** DS
    ok &= a2 <= mp.mpf(1) / 4 and DS <= p ** (-mp.mpf(1) / 5)
    P = p
    rho = (4 + 3 * mp.log(P)) / (2 * P)
    ok &= rho <= P ** (-mp.mpf(3) / 4) and P ** (-mp.mpf(3) / 4) <= (2 * P ** 3) ** (-mp.mpf(1) / 5)
    lhs = mp.log(84) + 1 + 2 * mp.log(mp.mpf('0.6') * P ** 3) - 2 * (P / 5) * mp.log(1 / rho)
    rhs = -3 * mp.log(2) - (P + 1) / 4
    ok &= lhs <= rhs
    ok &= 42 * 15 <= mp.e ** 7
    print(f"(5) explicit version: (A2) at i = 1 is {mp.nstr(a2, 4)} <= 1/4; at i = 2, log LHS = {mp.nstr(lhs, 5)} <= {mp.nstr(rhs, 5)}:",
          "ok" if ok else "FAILED")
    return bool(ok)


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili", flush=True)
    res = []
    for part in (part1, part2, part4, part5, part3):
        res.append(bool(part()))
        sys.stdout.flush()
    print("ALL OK" if all(res) else "SOME CHECK FAILED", res)
    sys.exit(0 if all(res) else 1)
