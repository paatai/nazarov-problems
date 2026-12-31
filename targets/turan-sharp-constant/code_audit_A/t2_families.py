# Curated by Paata Ivanisvili
# Audit test 2: the L^2(-1,1) version of (0.1) for many structured and random frequency sets in the closed upper half-plane
# (at least one frequency is real, as after the reduction in Section 2 of constructor_A.md).
# For each set: q = sqrt(K/Kpoly), where K = v* G^{-1} v and Kpoly is the value for coinciding frequencies (polynomials).
# Kpoly = sum_{k<n}(k+1/2)P_k(R)^2 <= n^2/2 * rho^{2(n-1)}, so q <= C n^C is what the theorem claims.
# All values are certified in ball arithmetic (relative radius < 1e-9).
import sys
import math
import random
from flint import ctx, arb
from extremal import K_certified, Kpoly, E

print("Curated by Paata Ivanisvili")
print("Audit test 2: families of frequencies")
random.seed(129)


def families(n, L):
    """list of (name, frequencies) of size about L"""
    w = L * 10 ** random.uniform(-4, -1)
    m = random.randint(1, n - 1)
    out = [
        ("equally spaced", [L * k / n for k in range(n)]),
        ("arcsine", [L / 2 * math.cos(math.pi * (k + .5) / n) for k in range(n)]),
        ("random uniform", [random.random() * L for _ in range(n)]),
        ("two clusters", [random.random() * w for _ in range(m)] + [L + random.random() * w for _ in range(n - m)]),
        ("one outlier", [k * w / n for k in range(n - 1)] + [L]),
        ("three clusters", [random.choice([0, L / 2, L]) + random.random() * w for _ in range(n)]),
        ("lacunary", [L * 2.0 ** (-k) for k in range(n)]),
        ("random complex", [complex(random.random() * L, random.random() * L * (k > 0)) for k in range(n)]),
        ("imaginary axis", [complex(0, L * k / n) for k in range(n)]),
        ("imaginary lacunary", [complex(0, L * 2.0 ** (-k) if k else 0) for k in range(n)]),
        ("small imaginary part", [complex(L * k / n, random.random() * w * (k > 0)) for k in range(n)]),
        ("half circle", [complex(L * math.cos(math.pi * k / n), L * abs(math.sin(math.pi * k / n)) * (k > 0)) for k in range(n)]),
        ("one real, rest near iL", [0.0] + [complex(w * random.random(), L + w * random.random()) for _ in range(n - 1)]),
        ("one at iL, rest near 0", [complex(0, L)] + [w * random.random() for _ in range(n - 1)]),
    ]
    return out


RS = ("1", "1+0.01/n^2", "1+1/n^2", "1+10/n^2", "1.1", "1.5", "2", "5", "100", "1e6", "1e30")
NS = [int(a) for a in sys.argv[1:]] or [2, 3, 4, 5, 6, 8, 10, 14, 20, 30]
RS_LARGE = ("1", "1+1/n^2", "1.1", "2", "100", "1e30")      # for n >= 14
best_by_family = {}
exceed = []
count = 0
for n in NS:
    for Rs in (RS if n < 14 else RS_LARGE):
        ctx.prec = 512
        if "/n^2" in Rs:
            R = arb((1 + arb(Rs[2:].split("/")[0]) / n ** 2).mid())
        else:
            R = arb(arb(Rs).mid())
        Rf = float(R)
        ctx.prec = 512 + 220 * n
        base = Kpoly(n, R)
        near = (-1.0, None, None)      # sets with diameter * R < 1/2 (close to polynomials on the whole of [-1,R])
        far = (-1.0, None, None)       # all other sets
        scales = [0.03 / Rf, 0.3 / Rf, 1 / Rf, 3 / Rf, 0.3 * n / Rf, n / Rf, 3 * n / Rf]
        scales += [0.1, 1, 3, 0.5 * n, n, 3 * n]
        if n >= 20:
            scales = [0.3 / Rf, 1 / Rf, 0.3 * n / Rf, n / Rf, 1, 0.5 * n]
        for L in scales:
            for name, lam in families(n, L):
                if len(set(map(complex, lam))) < n:
                    continue
                if max(complex(z).imag for z in lam) * Rf > 3000 and all(complex(z).imag * Rf > 3000 for z in lam):
                    continue
                val = K_certified(lam, R)
                count += 1
                q = float((val / base).sqrt())
                diam = max(abs(complex(a) - complex(b)) for a in lam for b in lam)
                if diam * Rf < 0.5:
                    if q > near[0]:
                        near = (q, name, L)
                elif q > far[0]:
                    far = (q, name, L)
                if not val < base * (1 + arb('1e-8')):
                    exceed.append((n, Rs, name, L, q))
                best_by_family[name] = max(best_by_family.get(name, 0), q)
        N = n - 1
        ctx.prec = 512
        r1 = float((base / (2 * N * E(R)).exp()).sqrt())
        print("n=%2d R=%-10s near-confluent: q=%.7f (%s, L=%.3g) | others: q=%.7f (%s, L=%.3g) | sqrt(Kpoly)/rho^(n-1)=%.4g"
              % (n, Rs, near[0], near[1], near[2] or 0, far[0], far[1], far[2] or 0, r1))
        sys.stdout.flush()
print("number of certified evaluations:", count)
print("cases where K < (1+1e-8) Kpoly is not certified:", len(exceed))
for e in exceed[:60]:
    print("   ", e)
print("largest q by family:")
for k in best_by_family:
    print("   %-24s %.9f" % (k, best_by_family[k]))
