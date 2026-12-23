"""Exact verification of the strict dual certificates (integer arithmetic only, no imports beyond the standard library).

Notation of the report, Lemma 7.  delta = d - s, m = largest integer < delta/2, a = (a1,a2,a3) integers with
1 <= a_j <= m, a1+a2+a3 = delta.  Up to a positive factor (Lemma 7) the transform of S_a is the polynomial

  H_a(l,t) = sum over the distinct permutations (al,be,ga) of a of
             2^(m-ga) * prod_{0<=j<m-ga} (d-2m+2j)(ga+j) * Re Pi_{al,be}(l, i tau),      t = tau^2,
  Pi_{al,be}(l,X) = prod_{j<m-be} (l+th+2j+X) prod_{j<m-al} (l+th+2j-X)
                    prod_{j<m-al} (l+s+2al+2j+X) prod_{j<m-be} (l+s+2be+2j-X),          th = delta-2m.

The certificate is Phi = sum_a (w_a/n_a) S_a, w_a integers from certificates.json, n_a = H_a(1,0) > 0.
Verified (exactly):
  (V0) the a are admissible and distinct, n_a > 0, and sum_a w_a = 0, that is H(1,0) = 0;
  (V1) for 0 <= l < L0:  h_l(t) = sum_a (w_a/n_a) H_a(l,t) > 0 for all t >= 0 (for l = 1: h_1(t)/t > 0 for all t >= 0);
  (V2) for l >= L0: for every k the coefficient p_k(l) of t^k is a polynomial in l of degree <= deg-2k, all its forward
       differences at L0 are >= 0, and p_0(L0) > 0.  Hence p_k(l) >= 0, p_0(l) > 0 for all integers l >= L0.
Positivity on [0,oo) is decided by Descartes' rule of signs with bisection (a polynomial with p(0) > 0 and no negative
coefficient is accepted at once).  Every violated condition raises an error or gives "NOT VERIFIED".
"""
import json
import math
import os
import sys
import time


def check(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def admissible(delta):
    m = (delta - 1) // 2
    return m, [(a, b, delta - a - b) for a in range(m, 0, -1) for b in range(a, 0, -1) if 1 <= delta - a - b <= b]


def even_part(factors):
    """factors: list of (c, e) for c + e*X; returns the coefficients in t of Re prod (c + e*i*tau), t = tau^2"""
    p = [1]
    for c, e in factors:
        q = [c * x for x in p] + [0]
        for i, x in enumerate(p):
            q[i + 1] += e * x
        p = q
    return [p[2 * k] if k % 2 == 0 else -p[2 * k] for k in range((len(p) + 1) // 2)]


def add(p, q, c):
    if len(p) < len(q):
        p = p + [0] * (len(q) - len(p))
    for i, x in enumerate(q):
        p[i] += c * x
    return p


class Pair:
    def __init__(self, s, d):
        self.s, self.d, self.delta = s, d, d - s
        self.m, self.adm = admissible(self.delta)
        self.th = self.delta - 2 * self.m
        m = self.m
        self.g = {}
        for ga in range(1, m + 1):
            v = 2 ** (m - ga)
            for j in range(m - ga):
                v *= (d - 2 * m + 2 * j) * (ga + j)
            self.g[ga] = v

    def pi(self, l, al, be):
        s, m, th = self.s, self.m, self.th
        f = [(l + th + 2 * j, 1) for j in range(m - be)] + [(l + th + 2 * j, -1) for j in range(m - al)]
        f += [(l + s + 2 * al + 2 * j, 1) for j in range(m - al)] + [(l + s + 2 * be + 2 * j, -1) for j in range(m - be)]
        return even_part(f)

    def H(self, a, l, cache):
        perms = {(a[i], a[j], a[k]) for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0))}
        tot = [0]
        for al, be, ga in perms:
            key = (min(al, be), max(al, be))        # Re Pi is symmetric in (al, be)
            if key not in cache:
                cache[key] = self.pi(l, *key)
            tot = add(tot, cache[key], self.g[ga])
        return tot


def variations(c):
    sg = [x > 0 for x in c if x != 0]
    return sum(1 for i in range(len(sg) - 1) if sg[i] != sg[i + 1])


def shift1(c):
    """coefficients of p(x+1)"""
    c = list(c)
    n = len(c)
    for i in range(n - 1):
        for j in range(n - 2, i - 1, -1):
            c[j] += c[j + 1]
    return c


def positive_on_halfline(c):
    """exact test of p > 0 on [0,oo) for an integer polynomial p; returns (bool, number of intervals)"""
    while c and c[-1] == 0:
        c = c[:-1]
    if not c or c[0] <= 0 or c[-1] <= 0:
        return False, 0
    if variations(c) == 0:
        return True, 0
    n = len(c) - 1
    k = 0
    while True:                                     # p(2^k + 2^k y) has no sign variation: p > 0 on [2^k, oo)
        ck = [x << (k * i) for i, x in enumerate(c)]
        if variations(shift1(ck)) == 0 and sum(ck) > 0:
            break
        k += 1
        if k > 2000:
            return False, 0
    stack, count = [ck], 0
    while stack:                                    # each entry q: is q > 0 on (0,1)?  (end points are checked separately)
        q = stack.pop()
        count += 1
        if count > 10 ** 5:
            return False, count
        if variations(shift1(q[::-1])) == 0:
            continue
        q2 = [x << (n - i) for i, x in enumerate(q)]
        if sum(q2) <= 0:                            # value at the midpoint
            return False, count
        stack.append(q2)
        stack.append(shift1(q2))
    return True, count


def verify(s, d, cert, L0, out=print):
    t0 = time.time()
    P = Pair(s, d)
    a_list = [tuple(x[:3]) for x in cert]
    w = {tuple(x[:3]): x[3] for x in cert}
    check(len(w) == len(cert) and all(isinstance(v, int) and v != 0 for v in w.values()), "terms not distinct")
    check(all(a in P.adm and sum(a) == P.delta and 2 * max(a) < P.delta and min(a) >= 1 for a in a_list), "not admissible")
    check(sum(w.values()) == 0, "sum of the weights is not 0")
    n = {}
    cache = {}
    for a in a_list:
        n[a] = P.H(a, 1, cache)[0]
        check(n[a] > 0, "n_a <= 0")
    N = 1
    for a in a_list:
        N = N * n[a] // math.gcd(N, n[a])
    X = {a: w[a] * (N // n[a]) for a in a_list}
    deg = 2 * (3 * P.m - P.delta)                   # total degree in (l, tau)
    rows, maxint, noneg = [], 0, None
    for l in range(0, L0 + deg + 1):
        cache = {}
        h = [0]
        for a in a_list:
            h = add(h, P.H(a, l, cache), X[a])
        h += [0] * (deg // 2 + 1 - len(h))
        check(len(h) == deg // 2 + 1, "degree")
        if l < L0:
            q = h
            if l == 1:
                check(h[0] == 0, "h(1,0) != 0")
                q = h[1:]
            ok, cnt = positive_on_halfline(q)
            if not ok:
                out(f"  FAILED at l={l}")
                return False
            maxint = max(maxint, cnt)
        else:
            rows.append(h)
    for k in range(deg // 2 + 1):
        full = [r[k] for r in rows]
        diffs = []
        while full:
            diffs.append(full[0])
            full = [full[j + 1] - full[j] for j in range(len(full) - 1)]
        check(all(x == 0 for x in diffs[deg - 2 * k + 1:]), "degree bound of p_k")
        if min(diffs) < 0 or (k == 0 and diffs[0] <= 0):
            out(f"  (V2) fails for L0={L0} at k={k}")
            return False
    out(f"(s,d)=({s},{d}): delta={P.delta}, m={P.m}, {len(cert)} terms, max|w|={max(abs(v) for v in w.values())}; "
        f"(V0) ok; (V1) ok for 0<=l<{L0} (at most {maxint} intervals); (V2) ok for l>={L0}, degree {deg}; "
        f"{time.time() - t0:.0f} s")
    return True


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    data = json.load(open(os.path.join(here, sys.argv[1] if len(sys.argv) > 1 else "certificates.json")))
    res = [verify(c["s"], c["d"], c["terms"], c["L0"]) for c in data]
    print("ALL VERIFIED" if all(res) else "NOT VERIFIED")
