# Curated by Paata Ivanisvili
# Audit test 5: Corollary 4 in the normalisation of Halasz: f(x) = sum b_j e^{mu_j x}, Re mu_j >= 0,
#    H(mu,a) = sup |f(0)|^2 / int_a^{a+1} |f|^2 = 1^T G^{-1} 1,   G_{kj} = int_a^{a+1} e^{mu_j x} conj(e^{mu_k x}) dx,
# computed directly in these variables (no reflection, no reduction to [-1,1]), so that the direction of time is tested.
# max_{[a,a+1]}|f|^2 >= int_a^{a+1}|f|^2, hence |f(0)|/max|f| <= sqrt(H).  Claim: sqrt(H) <= C n^C e^{2 n sqrt a}.
# We print the maximum of sqrt(H)/(n e^{2(n-1) arsinh sqrt a}) over many random and structured sets, and, as a control,
# the same quantity when one Re mu_j is negative (then there is no bound).
import math
import random
import sys
from flint import ctx, arb, acb, acb_mat

print("Curated by Paata Ivanisvili")
print("Audit test 5: Halasz's normalisation, value at 0 against [a,a+1]")
random.seed(1983)


def H(mu, a, tol='1e-9'):
    n = len(mu)
    prec = 192
    while prec < 100000:
        ctx.prec = prec
        A = arb(a)
        M = [acb(arb(z.real), arb(z.imag)) for z in map(complex, mu)]

        def I(z):                      # int_a^{a+1} e^{zx}dx = e^{z(a+1/2)} sinh(z/2)/(z/2)
            return (z * (A + arb(1) / 2)).exp() * (acb(0, -1) * z / 2).sinc()
        s = [(-M[j].real * (A + 1)).exp() for j in range(n)]          # normalisation of the columns
        G = acb_mat([[I(M[j] + M[k].conjugate()) * s[j] * s[k] for j in range(n)] for k in range(n)])
        b = acb_mat([[acb(s[k])] for k in range(n)])
        try:
            x = G.solve(b)
            t = sum((s[j] * x[j, 0] for j in range(n)), acb(0)).real
            if t.is_finite() and t > 0 and arb(t.rad()) / arb(t.mid()) < arb(tol):
                return t
        except ZeroDivisionError:
            pass
        prec *= 2
    raise RuntimeError


# check of the routine: n = 1, H = e^{0}/int = 2b/(e^{2b(a+1)}-e^{2ba})
b, a = 0.7, 0.3
print("n=1 check:", H([complex(b, 5.0)], a).str(12), 2 * b / (math.exp(2 * b * (a + 1)) - math.exp(2 * b * a)))

tot = 0
for n in (2, 3, 5, 8, 12, 20):
    for a in (1e-6, 0.1 / n ** 2, 1.0 / n ** 2, 0.01, 0.1, 0.3, 1.0):
        best = (0, None)
        den = lambda: (n * arb(2 * (n - 1) * math.asinh(math.sqrt(a))).exp())
        for sc in (0.02, 0.2, 1, 3, n / 2, n, 2 * n, 5 * n):
            w = sc * 10 ** random.uniform(-3, -1)
            m = random.randint(1, n - 1)
            sets = [
                ("random", [complex(random.random() * sc, random.uniform(-1, 1) * sc) for _ in range(n)]),
                ("one with Re=0", [complex(random.random() * sc * (j > 0), random.uniform(-1, 1) * sc) for j in range(n)]),
                ("Re=0", [complex(0, random.uniform(-1, 1) * sc) for _ in range(n)]),
                ("Re=0 equally spaced", [complex(0, sc * j / n) for j in range(n)]),
                ("real mu", [complex(sc * j / n, 0) for j in range(n)]),
                ("real mu lacunary", [complex(sc * 2.0 ** (-j), 0) for j in range(n)]),
                ("two clusters", [complex(w * random.random(), w * random.random()) for _ in range(m)]
                 + [complex(w * random.random(), sc + w * random.random()) for _ in range(n - m)]),
                ("small Re", [complex(w * random.random(), sc * j / n) for j in range(n)]),
            ]
            for name, mu in sets:
                if len(set(mu)) < n:
                    continue
                h = H(mu, a)
                tot += 1
                ctx.prec = 256
                q = float((h.sqrt() / den()))
                if q > best[0]:
                    best = (q, name, sc)
        print("n=%2d a=%-9.3g max sqrt(H)/(n e^{2(n-1)arsinh sqrt a}) = %.4f  (%s, scale %.3g)" % (n, a, best[0], best[1], best[2]))
        sys.stdout.flush()
print("evaluations:", tot)
print("control: one exponent with Re mu = -B (not allowed), n=3, a=1:")
for B in (0, 5, 20, 50):
    h = H([complex(-B, 0.3), 0.2j, complex(1, 1)], 1.0)
    print("   B=%2d  sqrt(H)/(n e^{2(n-1)arsinh 1}) = %.4g" % (B, float(h.sqrt() / (3 * arb(4 * math.asinh(1.0)).exp()))))
