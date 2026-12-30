# Curated by Paata Ivanisvili
# Hostile audit A, test of Theorem 1 (independent of code_A; closed-form Gram matrices, no quadrature).
# K_Lambda(a,b) = sup |p(0)|^2/int_a^b |p|^2 over H_Lambda = v^* G^{-1} v, compared with kappa_n(a,b).
# Parts: (A) random real / complex (Im <= 0) lists with multiplicities, a = 0 and a > 0
#        (B) near-collisions down to gaps 1e-12, 300 digits
#        (C) adversarial local maximisation of K/kappa over Lambda with a lower bound on the spread
#        (D) sanity of the test itself: frequencies with Im > 0 must violate the inequality
import sys, random
from flint import acb, arb, acb_mat, ctx, fmpq
ctx.dps = 120


def moment(cre, cim, m, a, b):
    """int_a^b t^m e^{c t} dt, c = cre + i cim with exact rationals (possibly zero), by the recursion in m"""
    a = arb(a); b = arb(b)
    if cre == 0 and cim == 0:
        return acb((b**(m + 1) - a**(m + 1)) / (m + 1))
    c = acb(arb(cre), arb(cim))
    ea = (c * a).exp(); eb = (c * b).exp()
    r = (eb - ea) / c
    for k in range(1, m + 1):
        r = (b**k * eb - (a**k * ea if k > 0 else 0)) / c - r * k / c
    return r


def K(lams, a, b):
    """K_Lambda(a,b) with adaptive precision (the enclosure must be good to 40 bits)"""
    old = ctx.dps
    try:
        while True:
            try:
                r = K0(lams, a, b)
                if r.rel_accuracy_bits() > 60:
                    return r
            except ZeroDivisionError:
                pass
            ctx.dps = 2 * ctx.dps
            if ctx.dps > 4000:
                raise ZeroDivisionError('frequencies equal?')
    finally:
        ctx.dps = old


def K0(lams, a, b):
    """lams: list of ((Re lambda, Im lambda), multiplicity), exact rationals"""
    idx = [(l, k) for l, m in lams for k in range(m)]
    n = len(idx)
    G = acb_mat(n, n)
    for i, (l, p) in enumerate(idx):
        for j, (mu, q) in enumerate(idx):
            # <e_j, e_i> = int t^{p+q} e^{i mu t} conj(e^{i l t})
            # i mu - i conj(l) = -(Im mu + Im l) + i (Re mu - Re l)
            G[i, j] = moment(-(mu[1] + l[1]), mu[0] - l[0], p + q, a, b)
    v = acb_mat(n, 1, [acb(1 if k == 0 else 0) for _, k in idx])
    x = G.solve(v)
    s = acb(0)
    for i in range(n):
        s += v[i, 0].conjugate() * x[i, 0]
    return s.real


def kappa(n, a, b):
    R = (arb(b) + arb(a)) / (arb(b) - arb(a))
    P = [arb(1), R]
    for k in range(1, n):
        P.append(((2 * k + 1) * R * P[k] - k * P[k - 1]) / (k + 1))
    return sum(((2 * k + 1) * P[k]**2 for k in range(n)), arb(0)) / (arb(b) - arb(a))


def rat(x, d=10**6):
    return fmpq(int(round(x * d)), d)


def lam(re, im=0.0):
    return (rat(re), rat(im))


def partA(rng, trials):
    worst = {}
    for t in range(trials):
        nd = rng.randint(1, 5)
        mult = [rng.choice([1, 1, 1, 2, 3]) for _ in range(nd)]
        n = sum(mult)
        a = rng.choice([0, 0, 0.01, 0.2, 1, 5])
        b = a + rng.choice([0.3, 1, 2.5])
        sc = rng.choice([0.2, 1, 4, 12, 40]) / b
        re = [rng.uniform(-1, 1) * sc for _ in range(nd)]
        for typ in ('real', 'complex', 'imaginary'):
            if typ == 'real':
                L = [(lam(r), m) for r, m in zip(re, mult)]
            elif typ == 'complex':
                L = [(lam(r, -rng.random() * sc * rng.choice([0.05, 1])), m) for r, m in zip(re, mult)]
            else:
                L = [(lam(0, -rng.random() * sc), m) for m in mult]
            q = K(L, rat(a), rat(b)) / kappa(n, rat(a), rat(b))
            assert q.rel_accuracy_bits() > 40, (n, q)
            key = (typ, 'a=0' if a == 0 else 'a>0')
            if key not in worst or q > worst[key][0]:
                worst[key] = (q, n, a, b)
    for k in sorted(worst):
        q, n, a, b = worst[k]
        print('A %-10s %-4s max K/kappa = %.12f  (1 - ratio = %s) at n=%d a=%g b=%g' % (k[0], k[1], float(q.mid()), (1 - q).str(5), n, a, b))


def partB(rng):
    ctx.dps = 320
    for n in (2, 3, 4, 5, 6):
        for eps in (1e-3, 1e-6, 1e-12):
            m = None
            for t in range(12):
                a = rng.choice([0, 0.5]); b = a + 1
                L = [((rat(rng.uniform(-1, 1)) * rat(eps, 10**15), -rat(rng.choice([0, rng.random()])) * rat(eps, 10**15)), 1) for _ in range(n)]
                q = 1 - K(L, rat(a), rat(b)) / kappa(n, rat(a), rat(b))
                assert q.rel_accuracy_bits() > 40
                m = q if m is None or q < m else m
            print('B n=%d gap scale %.0e: min of 1 - K/kappa = %s' % (n, eps, m.str(6)), ' > 0' if m > 0 else ' VIOLATION?')
    ctx.dps = 120


def partC(rng, starts, steps):
    """maximise K/kappa over Lambda under the constraint: spread (max distance) >= s0"""
    for n in (2, 3, 4, 5):
        for a in (0, 0.05, 1):
            b = a + 1
            kap = kappa(n, rat(a), rat(b))
            for typ in ('real', 'complex'):
                best_all = -1; barg = None
                for st in range(starts):
                    sc = rng.choice([2, 6, 15])
                    x = [[rng.uniform(-sc, sc), -rng.random() * sc if typ == 'complex' else 0.0] for _ in range(n)]
                    s0 = 1.0

                    def proj(x):
                        c = sum(p[0] for p in x) / n
                        sp = max(((p[0] - q[0])**2 + (p[1] - q[1])**2)**0.5 for p in x for q in x)
                        if sp < s0:
                            f = s0 / max(sp, 1e-9)
                            x = [[c + (p[0] - c) * f, p[1] * f] for p in x]
                        return x

                    def val(x):
                        L = [(lam(p[0], p[1]), 1) for p in x]
                        try:
                            q = K(L, rat(a), rat(b)) / kap
                        except ZeroDivisionError:
                            return -1.0
                        return float(q.mid())
                    x = proj(x); v = val(x); h = 0.3
                    for it in range(steps):
                        y = [[p[0] + rng.gauss(0, 1) * h * sc, min(0.0, p[1] + rng.gauss(0, 1) * h * sc) if typ == 'complex' else 0.0] for p in x]
                        y = proj(y); w = val(y)
                        if w > v:
                            x, v = y, w; h *= 1.3
                        else:
                            h *= 0.93
                        if h < 1e-4:
                            h = 0.1
                    if v > best_all:
                        best_all, barg = v, x
                print('C n=%d a=%g %-7s sup K/kappa with spread >= 1: %.9f at %s' % (n, a, typ, best_all, [(round(p[0] - barg[0][0], 3), round(p[1], 3)) for p in barg]))
                sys.stdout.flush()


def partD(rng):
    n = 3
    q = K([(lam(1.0, 0.5), 1), (lam(-1.0, 0.7), 1), (lam(0.3, 0.2), 1)], rat(0.5), rat(1.5)) / kappa(3, rat(0.5), rat(1.5))
    print('D (control) Im lambda > 0: K/kappa = %.6f (must exceed 1)' % float(q.mid()))
    q = K([(lam(0.0), 1), (lam(6.0), 1), (lam(12.0), 1)], rat(-0.5), rat(0.5)) / kappa(3, rat(-0.5), rat(0.5))
    print('D (control) point inside J (a<0): K/kappa = %.6f (exceeds 1: the condition a>=0 is needed)' % float(q.mid()))


if __name__ == '__main__':
    rng = random.Random(20261229)
    q = K([(lam(0), 4)], rat(0.3), rat(1.7)) / kappa(4, rat(0.3), rat(1.7))
    print('sanity: Lambda=(0,0,0,0): K/kappa - 1 = %s' % (q - 1).str(3))
    partD(rng)
    partA(rng, int(sys.argv[1]))
    partB(rng)
    partC(rng, int(sys.argv[2]), int(sys.argv[3]))
