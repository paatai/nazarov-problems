# Curated by Paata Ivanisvili
# Check of Lemma H: p in H_Lambda vanishing at t_1..t_m, phi(t) = p(t)/prod(t - t_k).
# Compare (1/m) log|phi(t)/phi(0)| with s^2/2 (2 tbar t - t^2).
import sys, random
from flint import arb, acb, acb_mat, ctx
ctx.prec = int(sys.argv[1]) if len(sys.argv) > 1 else 600
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)

def cexp_i(x):
    return (acb(0, 1) * acb(x)).exp()

def logabs(z):
    return float(abs(z).log().mid())

def coeffs(lam, zeros):
    # minors: p(t) = det( e^{i lam_j t} ; e^{i lam_j t_k} ), solve for coefficients with c_0 = 1
    n = len(lam)
    A = acb_mat(n - 1, n - 1, [cexp_i(lam[j] * zeros[k]) for k in range(n - 1) for j in range(1, n)])
    b = acb_mat(n - 1, 1, [-cexp_i(lam[0] * zeros[k]) for k in range(n - 1)])
    x = A.solve(b)
    return [acb(1)] + [x[j, 0] for j in range(n - 1)]

def phi_log(lam, c, zeros, t):
    v = acb(0)
    for j in range(len(lam)):
        v += c[j] * cexp_i(lam[j] * t)
    L = logabs(v)
    for z in zeros:
        L -= float(abs(arb(t) - z).log().mid())
    return L

for n in (8, 14, 20):
    m = n - 1
    for kappa in (0.3, 0.6, 1.2):
        lam = sorted(random.uniform(-0.5, 0.5) for _ in range(n))
        mean = sum(lam) / n
        lam = [(x - mean) for x in lam]
        w = max(lam) - min(lam)
        lam = [arb(x) * kappa * m / w for x in lam]
        s2 = float((sum((x * x for x in lam), arb(0)) / (n * m * m)).mid())
        zeros = [arb(random.random()) for _ in range(m)]
        tb = float((sum(zeros, arb(0)) / m).mid())
        c = coeffs(lam, zeros)
        L0 = phi_log(lam, c, zeros, 0.0)
        out = []
        for t in (0.21, 0.5123, 0.77, 0.999):
            val = (phi_log(lam, c, zeros, t) - L0) / m
            pred = 0.5 * s2 * (2 * tb * t - t * t)
            out.append("%.5f/%.5f" % (val, pred))
        print(n, kappa, "s2=%.5f tbar=%.3f" % (s2, tb), "  ".join(out), flush=True)
