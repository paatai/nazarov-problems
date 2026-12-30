# Curated by Paata Ivanisvili
# Test of the K-ratio inequality: q = (delta/4T)^2 * min over extreme lambda of K_Lambda(0,0)/K_{Lambda minus lambda}(0,0) <= 1 ?
import sys, random, math
from flint import arb, acb, acb_mat, ctx
ctx.prec = 260

def gram(lam, ivs):
    n = len(lam)
    A = acb_mat(n, n)
    for j in range(n):
        for k in range(n):
            d = arb(lam[j]) - arb(lam[k])
            s = acb(0)
            for (a, b) in ivs:
                if j == k:
                    s += acb(arb(b) - arb(a))
                else:
                    s += ((acb(0, 1) * d * arb(b)).exp() - (acb(0, 1) * d * arb(a)).exp()) / (acb(0, 1) * d)
            A[j, k] = s
    return A

def K(lam, ivs):
    n = len(lam)
    G = gram(lam, ivs)
    one = acb_mat(n, 1, [acb(1)] * n)
    x = G.solve(one)
    s = acb(0)
    for j in range(n):
        s += x[j, 0]
    return float(s.real.mid())

def Ksup(lam, ivs, N=48):
    # sup over x in [0,1] (grid) of K(x,x)
    n = len(lam)
    G = gram(lam, ivs)
    Gi = G.inv()
    best = 0.0
    for i in range(N + 1):
        x = i / N
        e = [(acb(0, -1) * arb(lam[j]) * arb(x)).exp() for j in range(n)]
        s = acb(0)
        for j in range(n):
            t = acb(0)
            for k in range(n):
                t += Gi[j, k] * e[k]
            s += e[j].conjugate() * t
        v = abs(float(s.real.mid()))
        if v > best:
            best = v
    return best

def build(v, n, k):
    # v: n-1 log-gaps of the frequencies, then 2k positive lengths (gap, interval, gap, interval, ...)
    lam = [0.0]
    for j in range(n - 1):
        lam.append(lam[-1] + math.exp(v[j]))
    ls = [math.exp(x) for x in v[n - 1:]]
    ivs, pos = [], 0.0
    for i in range(k):
        pos += ls[2 * i]
        ivs.append((pos, pos + ls[2 * i + 1]))
        pos += ls[2 * i + 1]
    T = pos
    lam = [x / 1.0 for x in lam]
    return lam, [(a / T, b / T) for (a, b) in ivs]

def crit(lam):
    # zeros of the derivative of prod(s - lam_j), one in each gap
    out = []
    for j in range(len(lam) - 1):
        a, b = lam[j], lam[j + 1]
        lo, hi = 0.0, 1.0
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            s = a + mid * (b - a)
            g = 0.0
            for i, x in enumerate(lam):
                if i <= j:
                    d = (a - x) + mid * (b - a)
                else:
                    d = (b - x) - (1 - mid) * (b - a)
                g += 1.0 / d if d != 0 else (1e300 if i <= j else -1e300)
            if g > 0:
                lo = mid
            else:
                hi = mid
        out.append(a + 0.5 * (lo + hi) * (b - a))
    return out

def score(v, n, k, mode):
    try:
        if max(abs(x) for x in v) > 9:
            return -1.0
        lam, ivs = build(v, n, k)
        d = sum(b - a for a, b in ivs)
        K0 = K(lam, ivs)
        if mode == "sup":
            return K0 / max(Ksup(lam[:-1], ivs), Ksup(lam[1:], ivs)) * (d / 4) ** 2
        if mode == "crit":
            return K0 / K(crit(lam), ivs) * (d / 4) ** 2
        r1 = K0 / K(lam[:-1], ivs)
        r2 = K0 / K(lam[1:], ivs)
        if mode == "min":
            r = min(r1, r2)
        elif mode == "max":
            r = max(r1, r2)
        else:
            r = K0 * d * (16 / d ** 2) ** 0 / (16 / d ** 2) ** (n - 2)
        q = r * (d / 4) ** 2
        return q if q == q else -1.0
    except Exception:
        return -1.0

def climb(n, k, mode, steps):
    v = [random.uniform(-2, 3) for _ in range(n - 1)] + [random.uniform(-3, 1) for _ in range(2 * k)]
    best = score(v, n, k, mode)
    sig = 0.6
    for it in range(steps):
        w = [x + random.gauss(0, sig) * (random.random() < 0.5) for x in v]
        s = score(w, n, k, mode)
        if s > best:
            best, v = s, w
            sig = min(1.0, sig * 1.2)
        else:
            sig = max(0.01, sig * 0.985)
    return best, v

if __name__ == "__main__":
    n = int(sys.argv[1]); k = int(sys.argv[2]); mode = sys.argv[3]; runs = int(sys.argv[4]); steps = int(sys.argv[5])
    random.seed(int(sys.argv[6]) if len(sys.argv) > 6 else 1)
    res = []
    for r in range(runs):
        b, v = climb(n, k, mode, steps)
        lam, ivs = build(v, n, k)
        res.append((b, lam, ivs))
    res.sort(key=lambda x: -x[0])
    for b, lam, ivs in res[:4]:
        d = sum(q - p for p, q in ivs)
        print(n, k, mode, "q=%.4f" % b, "lam", ["%.3f" % x for x in lam], "E", [("%.4f" % p, "%.4f" % q) for p, q in ivs], "delta %.4f" % d, flush=True)
