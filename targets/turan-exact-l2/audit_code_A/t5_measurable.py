# Curated by Paata Ivanisvili
# Hostile audit A, tests for Sections 5 and 7 of constructor_A.md.  Independent of code_A.
# (1) Lemma 3, exact: c(R) = N/D, N = sum a_k P_k, D = sum a_k P_k^2.  D N' - N D' is a polynomial in x = R-1; print whether all its
#     coefficients are <= 0 (then c is nonincreasing on [1,oo) for this n, a certificate that does not use interlacing)
# (2) (X) for polynomials, E = random union of intervals, exact rational arithmetic (n = 2..6), x = 0 and x inside
# (3) (X) for n = 2 real exponentials, E = random union of intervals, x = 0 and x inside; adversarial E (sublevel set of the extremal |p|)
# (4) Theorem 6(d): random nondecreasing step weights 0 <= rho <= 1 on (0,T), frequencies with Im <= 0, n = 2..5
# (5) constants: sum_{k<n}(2k+1)P_k(2r-1)^2 <= (49/60)(4r)^{2(n-1)} (exact, coefficientwise in r-1) and the limits of A_n
# (6) Corollary 7: sup_E|p| >= (2/d - 1)^{-1} for |p(x)| = max = 1, n = 2, random E of density d
# usage: t5_measurable.py trials seed
import sys, random
from fractions import Fraction as Fr
from math import comb, exp
from flint import acb, arb, acb_mat, fmpq_mat, fmpq, fmpq_poly, ctx
ctx.dps = 60
J = acb(0, 1)


def legendre_shift(n):
    """P_k(1+x), k < n, as fmpq_poly in x:  P_k(1+x) = sum_j C(k,j)C(k+j,j)(x/2)^j"""
    return [fmpq_poly([fmpq(comb(k, j) * comb(k + j, j), 2**j) for j in range(k + 1)]) for k in range(n)]


def part1(nmax):
    ok = []
    for n in range(2, nmax + 1):
        P = legendre_shift(n); N = fmpq_poly([0]); D = fmpq_poly([0])
        for k in range(n): N += (2 * k + 1) * P[k]; D += (2 * k + 1) * P[k] * P[k]
        Q = N.derivative() * D - N * D.derivative()
        ok.append(all(c <= 0 for c in Q.coeffs()))
    print('(1) D N\' - N D\' has only nonpositive coefficients in x = R-1 for n = 2..%d: %s' % (nmax, all(ok)))


def S(n, R):
    P = [fmpq(1), R]
    for k in range(1, n): P.append(((2 * k + 1) * R * P[k] - k * P[k - 1]) / (k + 1))
    return sum(((2 * k + 1) * P[k]**2 for k in range(n)), fmpq(0))


def rand_E(rng, Tden=360):
    """union of m disjoint intervals in [0,1] with rational end points"""
    m = rng.randint(1, 5)
    pts = sorted(rng.sample(range(0, Tden + 1), 2 * m))
    return [(fmpq(pts[2 * i], Tden), fmpq(pts[2 * i + 1], Tden)) for i in range(m)]


def part2(trials, rng):
    worst = {}
    for t in range(trials):
        E = rand_E(rng); d = sum((b - a for a, b in E), fmpq(0)); n = rng.randint(2, 6)
        G = fmpq_mat(n, n, [sum(((b**(i + j + 1) - a**(i + j + 1)) / (i + j + 1) for a, b in E), fmpq(0)) for i in range(n) for j in range(n)])
        for x in (fmpq(0), fmpq(rng.randint(1, 359), 360), fmpq(1)):
            v = fmpq_mat(n, 1, [x**i for i in range(n)])
            K = (v.transpose() * G.inv() * v)[0, 0]
            r = K * d / S(n, 2 / d - 1)
            key = (n, 'x=0' if x == 0 else ('x=1' if x == 1 else 'inside'))
            if key not in worst or r > worst[key]: worst[key] = r
    print('(2) polynomials, random E (exact): max of K_E(x,x) delta/S_n(2/delta-1):', {k: round(float(fr(v)), 6) for k, v in sorted(worst.items())}, 'all <= 1:', all(v <= 1 for v in worst.values()))


def fr(q): return Fr(int(q.p), int(q.q))


def rat(x, d=2**14): return fmpq(int(round(x * d)), d)


def gram_exp(lam, E, rho=None):
    n = len(lam); G = acb_mat(n, n)
    for i in range(n):
        for j in range(n):
            z = J * (lam[j] - lam[i].conjugate()); s = acb(0)
            for m, (a, b) in enumerate(E):
                w = 1 if rho is None else arb(rho[m])
                s += w * (acb(arb(b) - arb(a)) if (z.real == 0 and z.imag == 0) else ((z * arb(b)).exp() - (z * arb(a)).exp()) / z)
            G[i, j] = s
    return G


def Kx(lam, G, x):
    n = len(lam)
    v = acb_mat(n, 1, [(J * l * arb(x)).exp().conjugate() for l in lam])       # K(x,x) = e(x) G^{-1} e(x)^* with e=(e_1(x),..,e_n(x))
    # coefficients: maximise |sum c_j e_j(x)|^2 / c^* G c ; G_ij = <e_j,e_i>;  value = u^* G^{-1} u with u_i = conj(e_i(x))
    w = G.solve(v)
    return sum((v[i, 0].conjugate() * w[i, 0] for i in range(n)), acb(0)).real, [w[i, 0] for i in range(n)]


def Sarb(n, R):
    P = [arb(1), R]
    for k in range(1, n): P.append(((2 * k + 1) * R * P[k] - k * P[k - 1]) / (k + 1))
    return sum(((2 * k + 1) * P[k]**2 for k in range(n)), arb(0))


def sublevel(lam, c, d, M=720):
    """union of M-cells with the smallest |p|, total length about d"""
    import cmath
    l = [complex(float(x.real.mid()), float(x.imag.mid())) for x in lam]; cc = [complex(float(x.real.mid()), float(x.imag.mid())) for x in c]
    val = sorted((abs(sum(a * cmath.exp(1j * b * (k + .5) / M) for a, b in zip(cc, l))), k) for k in range(M))
    ks = sorted(k for _, k in val[:max(1, int(round(d * M)))]); E = []
    for k in ks:
        if E and E[-1][1] == fmpq(k, M): E[-1] = (E[-1][0], fmpq(k + 1, M))
        else: E.append((fmpq(k, M), fmpq(k + 1, M)))
    return E


def part3(trials, rng):
    worst = {}
    for t in range(trials):
        E = rand_E(rng); L = rng.choice([0.3, 2, 6, 15, 40]); lam = [acb(arb(0)), acb(arb(rat(L * (0.2 + rng.random()))))]
        for x in (fmpq(0), fmpq(rng.randint(1, 359), 360)):
            F = E
            for it in range(6):
                d = sum((b - a for a, b in F), fmpq(0))
                K, c = Kx(lam, gram_exp(lam, F), x)
                r = K * arb(d) / Sarb(2, 2 / arb(d) - 1)
                key = 'x=0' if x == 0 else 'inside'
                if key not in worst or r > worst[key][0]: worst[key] = (r, float(fr(d)), float(lam[1].real.mid()), len(F))
                F = sublevel(lam, c, float(fr(d)))
    for k, v in worst.items(): print('(3) n=2 exponentials, E adversarial, %s: max ratio = %.9f (1-max = %s) at density %.3f, gap*T = %.3f, %d intervals' % (k, float(v[0].mid()), (1 - v[0]).str(3), v[1], v[2], v[3]))


def part4(trials, rng):
    worst = {}
    for t in range(trials):
        n = rng.randint(2, 5); m = rng.randint(1, 6)
        pts = [0] + sorted(rng.sample(range(1, 360), m - 1)) + [360]
        cells = [(fmpq(pts[i], 360), fmpq(pts[i + 1], 360)) for i in range(m)]
        rho = [rat(x) for x in sorted(rng.random()**rng.choice([0.2, 1, 5]) for _ in range(m))]
        if rng.random() < 0.3: rho[0] = fmpq(0)
        if all(r == 0 for r in rho): continue
        d = sum(((b - a) * r for (a, b), r in zip(cells, rho)), fmpq(0))
        sc = rng.choice([0.3, 2, 8, 25]); typ = rng.choice(['real', 'complex'])
        re = rng.sample(range(-4000, 4001), n)
        lam = [acb(arb(rat(x / 4000 * sc, 2**20)), arb(rat(-rng.random() * sc, 2**20)) if typ == 'complex' else arb(0)) for x in re]
        K, _ = Kx(lam, gram_exp(lam, cells, rho), fmpq(0))
        r = K * arb(d) / Sarb(n, 2 / arb(d) - 1)
        key = (typ, n)
        if key not in worst or r > worst[key]: worst[key] = r
    print('(4) Theorem 6(d), nondecreasing weights: max ratios', {k: round(float(v.mid()), 6) for k, v in sorted(worst.items())}, 'all < 1:', all(v < 1 for v in worst.values()))


def part5(nmax):
    ok = True
    for n in range(2, nmax + 1):
        P = legendre_shift(n)
        two = fmpq_poly([0, 2])                      # x = R-1 = 2(r-1) = 2 y
        lhs = fmpq_poly([0])
        for k in range(n):
            q = P[k](two); lhs += (2 * k + 1) * q * q
        rhs = fmpq(49, 60) * fmpq_poly([4, 4])**(2 * (n - 1))
        ok = ok and all(c >= 0 for c in (rhs - lhs).coeffs())
    print('(5) (49/60)(4r)^{2(n-1)} - sum(2k+1)P_k(2r-1)^2 has nonnegative coefficients in y = r-1 for n = 2..%d: %s' % (nmax, ok))
    print('    A_n bounds: ', [(n, round(4 * 2**(-1 / (n - 1)), 4), round(4 * (49 / 60)**(1 / (2 * (n - 1))), 4)) for n in (2, 3, 4, 10, 100, 1000)])


def part6(trials, rng):
    """n = 2, real frequencies, I=[0,1]: maximise max_I|p| / sup_E|p| * 1/(2/d-1)"""
    import cmath
    worst = 0
    M = 1000
    for t in range(trials):
        L = rng.choice([0.05, 0.5, 2, 6, 15, 40]) * (0.3 + rng.random()); b = complex(rng.gauss(0, 1), rng.gauss(0, 1)) * rng.choice([0.3, 1, 1]) - 1
        v = [abs(1 + b * cmath.exp(1j * L * k / M)) for k in range(M + 1)] if rng.random() < .5 else [abs(cmath.cos(L * k / M / 2) + b * cmath.sin(L * k / M / 2)) for k in range(M + 1)]
        mx = max(v); s = sorted(v)
        for d in (0.05, 0.2, 0.5, 0.8, 0.95):
            c = s[min(M, int(d * M) + 1)]           # sup over the best E of measure about d (rounded so that |E| >= d)
            worst = max(worst, mx / c / (2 / d - 1))
    print('(6) Corollary 7: max of (max_I|p|/sup_E|p|)/(2|I|/|E|-1) over random p and optimal E: %.6f (<= 1 up to the mesh 1e-3)' % worst)


if __name__ == '__main__':
    tr = int(sys.argv[1]); rng = random.Random(int(sys.argv[2]))
    part1(25); sys.stdout.flush()
    part5(25); sys.stdout.flush()
    part2(tr, rng); sys.stdout.flush()
    part3(tr // 4, rng); sys.stdout.flush()
    part4(tr, rng); sys.stdout.flush()
    part6(tr, rng)
