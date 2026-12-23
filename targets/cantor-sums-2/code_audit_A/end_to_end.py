# Curated by Paata Ivanisvili
"""End-to-end test of Theorem 1 (ii), (iii): for random z the digits of x in C_a and y in C_b with x + y = z (resp. x - s y = t) are produced
by following returns to L; the result is checked in exact arithmetic (truncation error <= a^m + s b^n).  Control: the same for (1/4, 1/3) fails."""
import lzma, random, sys
from bisect import bisect_right
from fractions import Fraction as F
fh = lzma.open('../code_A/certificate.txt.xz', 'rt'); NU, NX, _ = map(int, fh.readline().split()); S = [int(v) / 1e6 for v in fh.readline().split()]
dele = {tuple(map(int, fh.readline().split())) for _ in range(int(fh.readline()))}
random.seed(3)
def inL(s, x):
    if not (S[0] <= s <= S[-1] and 0.34 <= x <= 0.66): return False
    i = min(bisect_right(S, s) - 1, NU - 1); j = min(int((x - 0.34) / 0.32 * NX), NX - 1); return (i, j) not in dele
def step(A, B, s, t, maxlen=26):
    """shortest list of digits after which (s,t) is in L again: breadth-first in exact arithmetic"""
    layer = [((), (), s, t)]
    for _ in range(maxlen):
        new = []
        for w, e, s0, t0 in layer:
            if s0 >= 1: opts = [(w, e + (d,), s0 * B, t0 + d * (1 - B) * s0) for d in (0, 1)]
            else: opts = [(w + (d,), e, s0 / A, (t0 - d * (1 - A)) / A) for d in (0, 1)]
            for q in opts:
                x = float((q[3] + q[2]) / (1 + q[2]))
                if 0 <= x <= 1: new.append(q)
                if 0 <= x <= 1 and inL(float(q[2]), x): return q
        layer = new
        if not layer: return None
    return None
def digits(A, B, s, t, depth):
    s0, t0, w, e = s, t, (), ()
    while len(w) < depth or len(e) < depth:
        q = step(A, B, s, t)
        if q is None: return None
        w += q[0]; e += q[1]; s, t = q[2], q[3]
    x = (1 - A) * sum(A ** i for i, d in enumerate(w) if d); y = (1 - B) * sum(B ** i for i, d in enumerate(e) if d)
    err = abs(x - s0 * y - t0); assert err <= A ** len(w) + s0 * B ** len(e); return float(err), len(w), len(e)
for A, B in ((F(1413, 5000), F(751, 2000)), (F(1, 4), F(1, 3))):
    ok = 0; worst = 0; N = 400
    for _ in range(N):
        z = F(random.randrange(680000, 1320001), 10 ** 6)           # x + y = z  <=>  x - (1-y) = z - 1
        r = digits(A, B, F(1), z - 1, 40)
        if r: ok += 1; worst = max(worst, r[0])
    print(f"a={A}, b={B}: digits to depth 40 found for {ok} of {N} random z in [0.68,1.32]; largest |x+y-z| = {worst:.1e}")
A, B = F(1413, 5000), F(751, 2000); ok = 0; tot = 0
for _ in range(400):
    s = F(random.randrange(418600, 4125501), 10 ** 6); x = F(random.randrange(340000, 660001), 10 ** 6)
    if not inL(float(s), float(x)): continue
    tot += 1; ok += digits(A, B, s, x * (1 + s) - s, 30) is not None
print(f"random (s,t) in L: digits to depth 30 found for {ok} of {tot}")
