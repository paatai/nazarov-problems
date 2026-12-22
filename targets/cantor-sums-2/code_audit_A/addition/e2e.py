# Curated by Paata Ivanisvili
"""End-to-end test of the addition (needs Q2.txt and Q3.txt from certificates.tar.xz: python3 e2e.py Q2.txt Q3.txt): digits of x in C_a, y in C_b with x + lambda*y = z are produced by following returns to L; the result is checked with
rational approximations of (a,b) to 60 digits (so the check of x+lambda*y-z is exact up to 1e-50)."""
import random, sys
from bisect import bisect_right
from fractions import Fraction as F
def load(fn):
    fh = open(fn) if not fn.endswith('.xz') else __import__('lzma').open(fn, 'rt')
    NU, NX, X0, HX = map(int, fh.readline().split()); S = [int(v) / 2 ** 30 for v in fh.readline().split()]; d = set()
    for _ in range(int(fh.readline())): d.add(tuple(map(int, fh.readline().split())))
    return NU, NX, X0, HX, S, d
def root(f, lo, hi):
    lo, hi = F(lo), F(hi)
    for _ in range(210):
        m = (lo + hi) / 2
        if f(m) < 0: lo = m
        else: hi = m
    return lo
def run(name, fn, A, B, N=200, depth=40):
    NU, NX, X0, HX, S, dele = load(fn); random.seed(5)
    def inL(s, x):
        if not (S[0] <= s <= S[-1] and X0 / 2 ** HX <= x <= 1 - X0 / 2 ** HX): return False
        i = min(bisect_right(S, s) - 1, NU - 1); j = min(int(x * 2 ** HX) - X0, NX - 1); return (i, j) not in dele
    def step(s, t):
        layer = [((), (), s, t)]
        for _ in range(26):
            new = []
            for w, e, s0, t0 in layer:
                opts = [(w, e + (d,), s0 * B, t0 + d * (1 - B) * s0) for d in (0, 1)] if s0 >= 1 else [(w + (d,), e, s0 / A, (t0 - d * (1 - A)) / A) for d in (0, 1)]
                for q in opts:
                    x = float((q[3] + q[2]) / (1 + q[2]))
                    if 0 <= x <= 1:
                        new.append(q)
                        if inL(float(q[2]), x): return q
            layer = new
            if not layer: return None
        return None
    def digits(s, t):
        s0, t0, w, e = s, t, (), ()
        while len(w) < depth or len(e) < depth:
            q = step(s, t)
            if q is None: return None
            w += q[0]; e += q[1]; s, t = q[2], q[3]
        x = (1 - A) * sum(A ** i for i, d in enumerate(w) if d); y = (1 - B) * sum(B ** i for i, d in enumerate(e) if d); err = abs(x - s0 * y - t0); assert err <= A ** len(w) + s0 * B ** len(e); return float(err)
    ok = 0; worst = 0
    for _ in range(N):
        z = F(random.randrange(681000, 1319001), 10 ** 6); r = digits(F(1), z - 1)
        if r is not None: ok += 1; worst = max(worst, r)
    print(f"{name}: x+y=z: digits to depth {depth} found for {ok} of {N} random z in [0.681,1.319]; largest |x+y-z| = {worst:.1e}", flush=True)
    ok = tot = 0
    for _ in range(N):
        s = F(random.randrange(int(S[0] * 1e6) + 1, int(S[-1] * 1e6)), 10 ** 6); x = F(random.randrange(341000, 659000), 10 ** 6)
        if not inL(float(s), float(x)): continue
        tot += 1; ok += digits(s, x * (1 + s) - s) is not None
    print(f"{name}: random (s,t) in L: digits found for {ok} of {tot}", flush=True)
if __name__ == '__main__':
    pa = F(1) / root(lambda x: x * x - 3 * x - 2, 3, 4); pb = F(1) / root(lambda x: x ** 3 - 2 * x * x - x - 2, 2, 3)
    pa, pb = F(int(pa * 10 ** 60), 10 ** 60), F(int(pb * 10 ** 60), 10 ** 60)
    run("Pisot pair", sys.argv[1], pa, pb)
    if len(sys.argv) > 2:
        g = F(10321, 10000); run("Pourbarat's pair", sys.argv[2], g ** -40, g ** -31, N=60, depth=20); run("(0.2826,0.3755)", sys.argv[2], F(2826, 10000), F(3755, 10000))
