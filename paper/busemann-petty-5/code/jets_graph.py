"""Hostile audit B: independent check of Theorem 3.2 of constructor_B.md (formal jet space of (BP5) bodies of
revolution in R^n, n = 2k+2).

Independent of code_B/jets_even.py in three respects:
  * unknowns are the coefficients of the two MERIDIAN GRAPHS, X(y) = R + sum a_j y^{2j} near the equator and
    Y(x) = Z + sum b_j x^{2j} near the pole (not the support-function coefficients);
  * the Legendre maps are computed from the graphs (normal slope tau = -F'(v), support (F + v tau)/sqrt(1+tau^2),
    radial (F^2+v^2)^{(n-1)/2} at sin(angle) = v/sqrt(F^2+v^2)), by re-expansion in powers of the new variable
    (no series reversion);
  * relation (ii) is taken in the D_k form  (k-1)! g = C' D_k[s^{2k-1}/H],  D_k = 2 s (d/dt)^k, t = s^2 = 1 - q,
    i.e. (k-1)! p_m = [ 2 C' (-1)^k sqrt(1-q) (d/dq)^k ((1-q)^{k-1/2} / H_eq(q)) ]_{q^m},
    not through the Euler operator P_k(delta); relation (i) uses B_j = int_0^1 x^{2j}(1-x^2)^{k-1} dx directly:
    e_j B_j = C' [1/H_pole]_{s^{2j}}.
Each new unknown is found from two evaluations of the relation and checked to enter affinely (third evaluation).
Run: python3 jets_graph.py > jets_graph.txt
"""
from fractions import Fraction as F
import math


def mul(a, b, M):
    r = [F(0)] * (M + 1)
    for i, x in enumerate(a[:M + 1]):
        if x:
            for j in range(0, min(M - i, len(b) - 1) + 1):
                if b[j]:
                    r[i + j] += x * b[j]
    return r


def add(a, b, M):
    return [(a[i] if i < len(a) else F(0)) + (b[i] if i < len(b) else F(0)) for i in range(M + 1)]


def scal(c, a, M):
    return [c * (a[i] if i < len(a) else F(0)) for i in range(M + 1)]


def inv(a, M):
    b = [F(0)] * (M + 1)
    b[0] = 1 / a[0]
    for i in range(1, M + 1):
        s = F(0)
        for j in range(1, min(i, len(a) - 1) + 1):
            s += a[j] * b[i - j]
        b[i] = -s / a[0]
    return b


def qsqrt(x):
    n, d = x.numerator, x.denominator
    rn, rd = math.isqrt(n), math.isqrt(d)
    assert rn * rn == n and rd * rd == d, "leading coefficient must be a rational square"
    return F(rn, rd)


def powr(a, r, M):
    """a^r for r in (1/2)Z, a[0] a positive rational square; J.C.P. Miller recurrence"""
    a0 = a[0]
    if r.denominator == 1:
        b0 = a0 ** r.numerator
    else:
        assert r.denominator == 2
        b0 = qsqrt(a0) ** r.numerator
    b = [F(0)] * (M + 1)
    b[0] = b0
    for i in range(1, M + 1):
        s = F(0)
        for j in range(1, min(i, len(a) - 1) + 1):
            if a[j]:
                s += (r * j - (i - j)) * a[j] * b[i - j]
        b[i] = s / (i * a0)
    return b


def deriv(a):
    return [F(i) * a[i] for i in range(1, len(a))] + [F(0)]


def reexpand(f, sig, M):
    """coefficients c_i with f(v) = sum_i c_i sig(v)^i, sig = c v + ..., c != 0"""
    c1 = sig[1]
    assert c1 != 0
    pw = [F(1)] + [F(0)] * M
    res = list(f[:M + 1]) + [F(0)] * (M + 1 - len(f))
    out = []
    for i in range(M + 1):
        ci = res[i] / (c1 ** i)
        out.append(ci)
        res = add(res, scal(-ci, pw, M), M)
        pw = mul(pw, sig, M)
    return out


def legendre(graph, n, M):
    """graph F(v) (even series, F(0) > 0): returns (support coefficients in sin(normal angle),
    coefficients of rho^{n-1} in sin(radial angle)), angles measured from the graph's symmetry axis"""
    Fg = list(graph) + [F(0)] * (M + 2 - len(graph))
    tau = [-c for c in deriv(Fg)][:M + 1]
    v = [F(0), F(1)] + [F(0)] * (M - 1)
    isq = powr(add([F(1)], mul(tau, tau, M), M), F(-1, 2), M)
    sinN = mul(tau, isq, M)
    h = mul(add(Fg[:M + 1], mul(v, tau, M), M), isq, M)
    support = reexpand(h, sinN, M)
    rho2 = add(mul(Fg[:M + 1], Fg[:M + 1], M), mul(v, v, M), M)
    radsin = mul(v, powr(rho2, F(-1, 2), M), M)
    g = powr(rho2, F(n - 1, 2), M)
    radial = reexpand(g, radsin, M)
    return support, radial


def Bj(k, j):
    return sum(F(math.comb(k - 1, i) * (-1) ** i, 2 * j + 2 * i + 1) for i in range(k))


class System:
    def __init__(self, k, R, Z, J):
        self.k, self.R, self.Z, self.J = k, R, Z, J
        self.n = 2 * k + 2
        self.L = J + k + 1                      # q-series length needed
        self.M = 2 * self.L + 1                 # v-series degree
        self.Cp = Bj(k, 0) * R ** (self.n - 1) * Z
        self.a = [R] + [F(0)] * self.L           # a[j]: coefficient of y^{2j} in X(y)
        self.b = [Z] + [F(0)] * self.L           # b[j]: coefficient of x^{2j} in Y(x)
        # placeholder curvature coefficients (overwritten before any relation that depends on them is used);
        # the Legendre maps need a nonzero curvature at both endpoints
        self.a[1] = F(-1, 2)
        self.b[1] = F(-1, 2)

    def graph(self, c):
        g = [F(0)] * (self.M + 1)
        for j, x in enumerate(c):
            if 2 * j <= self.M:
                g[2 * j] = x
        return g

    def germs(self):
        sE, rE = legendre(self.graph(self.a), self.n, self.M)
        sP, rP = legendre(self.graph(self.b), self.n, self.M)
        E = [sE[2 * j] for j in range(self.L)]
        e = [rE[2 * j] for j in range(self.L)]
        P = [sP[2 * j] for j in range(self.L)]
        p = [rP[2 * j] for j in range(self.L)]
        return E, e, P, p

    def rel_i(self, j, germs=None):
        E, e, P, p = germs or self.germs()
        return e[j] * Bj(self.k, j) - self.Cp * inv(P, self.L - 1)[j]

    def rel_ii(self, m, germs=None):
        E, e, P, p = germs or self.germs()
        k, L = self.k, self.L - 1
        one_minus_q = [F(1), F(-1)] + [F(0)] * (L - 1)
        w = mul(powr(one_minus_q, F(2 * k - 1, 2), L), inv(E, L), L)
        for _ in range(k):
            w = deriv(w)
        w = mul(powr(one_minus_q, F(1, 2), L), w, L)
        rhs = 2 * self.Cp * (-1) ** k * w[m]
        return math.factorial(k - 1) * p[m] - rhs


def solve_affine(f, x0, x1, x2):
    f0, f1, f2 = f(x0), f(x1), f(x2)
    affine = (f2 - f1) * (x1 - x0) == (f1 - f0) * (x2 - x1)
    slope = (f1 - f0) / (x1 - x0)
    assert slope != 0, "zero pivot"
    x = x0 - f0 / slope
    assert f(x) == 0
    return x, slope, affine


def run(k, R, Z, Efree, J):
    S = System(k, R, Z, J)
    log = {"affine": True, "pivots": []}

    def set_a(j, val):
        S.a[j] = val

    def set_b(j, val):
        S.b[j] = val

    # free data: E_1 through the equatorial curvature radius r_e = R + 2E_1 (a_1 = -1/(2 r_e)), then E_2..E_{k-1}
    if k >= 2:
        re = R + 2 * Efree[0]
        S.a[1] = F(-1) / (2 * re)
        for j in range(2, k):
            def fE(x, j=j):
                set_a(j, x)
                return S.germs()[0][j] - Efree[j - 1]
            x, sl, af = solve_affine(fE, F(0), F(1), F(2))
            set_a(j, x)
            log["affine"] &= af

    def solve_b(j):
        if j == 1:
            def f(rp):
                set_b(1, F(-1) / (2 * rp))
                return S.rel_i(1)
            rp, sl, af = solve_affine(f, F(1), F(2), F(3))
            set_b(1, F(-1) / (2 * rp))
        else:
            def f(x):
                set_b(j, x)
                return S.rel_i(j)
            x, sl, af = solve_affine(f, F(0), F(1), F(2))
            set_b(j, x)
        log["affine"] &= af
        log["pivots"].append(("(i)", j, sl))

    def solve_a(m):
        j = m + k
        if j == 1:
            def f(re):
                set_a(1, F(-1) / (2 * re))
                return S.rel_ii(m)
            re, sl, af = solve_affine(f, F(1), F(2), F(3))
            set_a(1, F(-1) / (2 * re))
        else:
            def f(x):
                set_a(j, x)
                return S.rel_ii(m)
            x, sl, af = solve_affine(f, F(0), F(1), F(2))
            set_a(j, x)
        log["affine"] &= af
        log["pivots"].append(("(ii)", m, sl))

    for j in range(1, k):
        solve_b(j)
    for m in range(0, J - k + 1):
        solve_a(m)
        solve_b(m + k)
    G = S.germs()
    # residuals of all relations used (must vanish) and triangularity: perturb the highest graph coefficients
    res_ok = all(S.rel_i(j, G) == 0 for j in range(0, J + 1)) and all(S.rel_ii(m, G) == 0 for m in range(0, J - k + 1))
    a_save, b_save = list(S.a), list(S.b)
    S.a[J + 1] += F(1, 7)
    S.b[J + 1] += F(1, 11)
    G2 = S.germs()
    tri_ok = all(S.rel_i(j, G2) == 0 for j in range(0, J + 1)) and all(S.rel_ii(m, G2) == 0 for m in range(0, J - k))
    S.a, S.b = a_save, b_save
    return S, G, log, res_ok, tri_ok


def ellipse_graph(A, B, L):
    """sqrt-type graph A sqrt(1 - v^2/B^2) as coefficients of v^{2j}"""
    c = [F(0)] * L
    for j in range(L):
        c[j] = A * F(math.comb(2 * j, j), (1 - 2 * j) * 4 ** j) * F(1, B ** (2 * j))
    return c


def main():
    print("Independent jet check of constructor_B Theorem 3.2 (graph parametrization, D_k form of (ii)).")
    ref = {  # values printed in code_B/jets_even.txt
        (2, F(1), F(3, 5)): ["1", "-11/50", "28/625", "13077/125000", "1292511/8750000"],
        (2, F(2), F(7, 3)): ["2", "83/180", "20543/129600", "17789939/46656000", "36955215163/67184640000"],
        (3, F(1), F(3, 5)): ["1", "-11/50", "-32/625", "-25311/250000", "-1927311/10000000", "-381639621/1250000000"],
        (3, F(2), F(7, 3)): ["2", "83/180", "-169/5184", "-14014999/46656000", "-59908133843/67184640000",
                             "-1582627383709/967458816000"],
    }
    for k in (1, 2, 3, 4):
        J = 7 if k <= 3 else 6
        for (R, Z) in ((F(1), F(3, 5)), (F(2), F(7, 3))):
            ellE = [R]
            # ellipse support coefficients at the equator: sqrt(R^2 + (Z^2 - R^2) q)
            sq = powr([R * R, Z * Z - R * R], F(1, 2), J + k + 2)
            ellE = sq[:J + k + 1]
            # (a) ellipse free data
            S, G, log, res_ok, tri_ok = run(k, R, Z, [ellE[j] for j in range(1, k)], J)
            Xe = ellipse_graph(R, Z, J + 1)
            Ye = ellipse_graph(Z, R, J + 1)
            ell_ok = S.a[:J + 1] == Xe[:J + 1] and S.b[:J + 1] == Ye[:J + 1]
            print(f"k={k} n={2*k+2} (R,Z)=({R},{Z}) J={J}: ellipse free data -> graphs of E_(R,Z) reproduced: {ell_ok};"
                  f" all relations up to order {J} hold: {res_ok}; triangularity: {tri_ok}; every unknown affine: {log['affine']};"
                  f" pivots nonzero: {all(p[2] != 0 for p in log['pivots'])}")
            if k >= 2:
                Ef = [ellE[1] + F(1, 10)] + [ellE[j] for j in range(2, k)]
                S2, G2, log2, res2, tri2 = run(k, R, Z, Ef, J)
                E2 = G2[0]
                differs = S2.a[:J + 1] != Xe[:J + 1]
                print(f"    E_1 -> E_1 + 1/10 (other free data elliptic): solvable to order {J} with nonzero pivots:"
                      f" {all(p[2] != 0 for p in log2['pivots'])}, relations hold: {res2}, affine: {log2['affine']},"
                      f" triangularity: {tri2}; meridian differs from the ellipse: {differs}")
                print("    E_0.. =", [str(x) for x in E2[:J + 1]])
                print("    graph X: a_0.. =", [str(x) for x in S2.a[:4]], " graph Y: b_0.. =", [str(x) for x in S2.b[:4]])
                rr = ref.get((k, R, Z))
                if rr:
                    agree = [str(x) for x in E2[:len(rr)]] == rr
                    print(f"    agreement with code_B/jets_even.txt E_0..E_{len(rr)-1}: {agree}")
                re = R + 2 * E2[1]
                rp = Z + 2 * G2[2][1]
                print(f"    r_e = R + 2E_1 = {re}, r_p = Z + 2P_1 = {rp}, r_e r_p = {re*rp} (RZ = {R*Z}): {re*rp == R*Z}")
                if k == 3:
                    Ef3 = [ellE[1] - F(1, 20), ellE[2] + F(3, 100)]
                    S3, G3, log3, res3, tri3 = run(k, R, Z, Ef3, J)
                    print(f"    k=3, both free data perturbed (E_1 - 1/20, E_2 + 3/100): pivots nonzero:"
                          f" {all(p[2] != 0 for p in log3['pivots'])}, relations hold: {res3}, E_0.. ="
                          f" {[str(x) for x in G3[0][:4]]}")


if __name__ == "__main__":
    main()
