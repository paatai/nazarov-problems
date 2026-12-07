"""Random piecewise-linear convex V on half-lines (alpha, inf): is the gamma mixture (Lemma M') valid?
Usage: python3 test_halfline.py SEED NTRIALS [lefttrunc]   (lefttrunc: random finite left end alpha with p(alpha) > 0)
Also: python3 test_halfline.py kink   (V = max(1 - x, 1 + 0.01x, 1.1 + A(x - 10)) on R, m = 1, b = 0.01, delta = 0.01)"""
import sys, random
sys.path.insert(0, '.')
import mpmath as mp
from laplace_mix import run
mp.mp.dps = 30

if len(sys.argv) > 1 and sys.argv[1] == "kink":
    for A in [0.01, 0.1, 1, 10, 100, 1000, 1e5]:
        pairs = [(1, -1), (1, 0.01), (1 + 0.1 - A * 10, A)]
        r = run(pairs, -1e9, 1e9, 1, 0.01, 0.01)
        print(f"A={A}: target={mp.nstr(r['target'], 10)} gamma val={mp.nstr(r['val'], 10)} margin={mp.nstr(r['val'] - r['target'], 4)}")
    sys.exit(0)
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
worst = []
for trial in range(int(sys.argv[2]) if len(sys.argv) > 2 else 40):
    m = random.choice([1, 2, 3])
    # convex V: slopes increasing, V continuous, min 1 at x = 0
    kl = sorted([-10 ** random.uniform(-1.5, 1.5) for _ in range(random.randint(1, 3))])  # left slopes (most negative first)
    kr = sorted([10 ** random.uniform(-2, 1) for _ in range(random.randint(1, 3))])
    # breakpoints
    bl = sorted([-10 ** random.uniform(-2, 1.5) for _ in range(len(kl) - 1)])  # x where slope changes on left
    br = sorted([10 ** random.uniform(-2, 1.5) for _ in range(len(kr) - 1)])
    pairs = []
    # right: pieces with slopes kr[j] starting at br[j-1]
    xs = [0.0] + br
    v = 1.0
    for j, k in enumerate(kr):
        x0 = xs[j]
        pairs.append((v - k * x0, k))
        if j + 1 < len(xs):
            v = v + k * (xs[j + 1] - x0)
    # left: slopes kl (most negative far left); breakpoints bl ascending (negative)
    xsl = bl[::-1]  # descending towards -inf
    v = 1.0
    kls = kl[::-1]  # from closest to 0 (least negative) outward
    x0 = 0.0
    for j, k in enumerate(kls):
        pairs.append((v - k * x0, k))
        if j < len(xsl):
            x1 = xsl[j]
            v = v + k * (x1 - x0)
            x0 = x1
    b = 10 ** random.uniform(-2, 1.5)
    delta = random.choice([0.5, 0.2, 0.05, 0.01])
    lo = -1e9 if len(sys.argv) < 4 else -10 ** random.uniform(-1, 2)
    r = run(pairs, lo, 1e9, m, b, delta)
    marg = r['val'] - r['target']
    rel = marg / (1 - r['target'])
    worst.append((float(rel), float(marg), m, b, delta, pairs))
    print(f"trial {trial}: lo={lo:.3g} m={m} b={b:.3g} delta={delta} G={mp.nstr(r['G'],6)} mass={mp.nstr(r['mass'],8)} margin={mp.nstr(marg,4)} rel={float(rel):+.3e}", flush=True)
worst.sort(key=lambda z: z[0])
print("WORST:", worst[:3])
print("fails:", sum(1 for w in worst if w[1] < 0), "of", len(worst))
