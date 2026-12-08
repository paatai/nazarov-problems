"""Hostile audit B (evidence only): independent checks of the elementary lemmas and constants of constructor_B.md.

Sections (run: python3 lemma_checks.py [section ...]; default = all):
  mh      Lemma 1.1: F_{n,j}(sin^2(y/2n)) -> Lambda_j(y) on [0, c], c < j_{j,1}; monotonicity of Lambda_j.
  erf     Lemma 1.2 (i)-(iii) on random complex arguments (mpmath, 40 digits).
  const   Lemma 2.1: the numerical constants 0.163, 1.710, 0.782, 8.53, 0.88, 4.9, 1.3255, 2.2 and |chi'| <= 1 for an explicit chi.
  s1s2    (S1)/(S2) for the erf part s (without the dbar correction) on a grid, several A.
  geom    Lemma 4.1 (i)-(iii) on random points, k = 2..8; product-of-sines and sign identities; symmetry of S_k (surrogate).
  s4      (S4) for the surrogate s: |s_j| versus (27/(16 log j))^j, and the Cauchy-bound threshold j_1(k, A).
  lemma52 counterexample to Lemma 5.2 / Proposition 5.3 as stated with only n > c/pi (rigorous elementary bounds).
Single-threaded.
"""
import math
import random
import sys

import mpmath as mp

mp.mp.dps = 40


def Lam(j, y):
    return mp.factorial(j) * (2 / mp.mpf(y)) ** j * mp.besselj(j, y) if y != 0 else mp.mpf(1)


def F(n, j, x):
    # 2F1(-n, n+1; 1+j; x) as a finite sum
    tot, term = mp.mpf(1), mp.mpf(1)
    for k in range(n):
        term *= mp.mpf(k - n) * (n + 1 + k) * x / ((k + 1) * (1 + j + k))
        tot += term
    return tot


def sec_mh():
    print("== Lemma 1.1 (Mehler-Heine for F_{n,j}) ==")
    for j in range(0, 5):
        jj = mp.besseljzero(j, 1)
        c = float(jj) - 0.01
        ys = [c * i / 40 for i in range(41)]
        # monotonicity of Lambda_j on [0, j_{j,1}]
        vals = [Lam(j, y) for y in ys]
        mono = all(vals[i + 1] < vals[i] for i in range(40))
        for n in (100, 1000, 5000):
            err = max(abs(F(n, j, mp.sin(y / (2 * n)) ** 2) - Lam(j, y)) for y in ys)
            print(f"  j={j} c={c:.4f}  n={n:5d}: max |F - Lambda| on [0,c] = {float(err):.2e}")
        print(f"  j={j}: Lambda_j strictly decreasing on grid of [0, j_(j,1)-0.01]: {mono}; Lambda_j(c) = {float(vals[-1]):.4e}")


def sec_erf():
    print("== Lemma 1.2 ==")
    random.seed(1)
    worst_i, worst_ii = 0.0, 0.0
    for _ in range(4000):
        a = 10 ** random.uniform(-3, 1.3)
        b = random.uniform(-1, 1) * 10 ** random.uniform(-3, 1.3)
        Z = mp.mpc(a, b)
        lhs = abs(mp.erfc(Z))
        rhs = mp.e ** (-mp.re(Z * Z)) * min(1, 1 / (mp.sqrt(mp.pi) * a))
        worst_i = max(worst_i, float(lhs / rhs))
        Z2 = mp.mpc(random.uniform(-6, 6), random.uniform(-6, 6))
        lhs2 = abs(mp.erf(Z2))
        rhs2 = 2 / mp.sqrt(mp.pi) * abs(Z2) * mp.e ** (abs(Z2) ** 2)
        worst_ii = max(worst_ii, float(lhs2 / rhs2))
    print(f"  (i)  max |erfc Z| / (e^(-Re Z^2) min(1, 1/(sqrt(pi) Re Z))) over 4000 random Z, Re Z > 0: {worst_i:.6f}  (must be <= 1)")
    print(f"  (ii) max |erf Z| / ((2/sqrt(pi))|Z| e^|Z|^2) over 4000 random Z: {worst_ii:.6f}  (must be <= 1)")
    I3 = mp.quad(lambda u: u * mp.erfc(u), [0, mp.inf])
    print(f"  (iii) int_0^inf u erfc(u) du = {mp.nstr(I3, 20)}  (claimed 1/4)")


def chi_explicit(y):
    """Even C^infinity cut-off: 1 on |y| <= 2pi/3, 0 on |y| >= 4pi/3 (standard exp(-1/t) gluing)."""
    t = (4 * mp.pi / 3 - abs(y)) / (2 * mp.pi / 3)
    if t <= 0:
        return mp.mpf(0)
    if t >= 1:
        return mp.mpf(1)
    a, b = mp.e ** (-1 / t), mp.e ** (-1 / (1 - t))
    return a / (a + b)


def sec_const():
    print("== Lemma 2.1 constants ==")
    pi = mp.pi
    k0 = 1 / (2 * mp.sqrt(3 * pi))
    print(f"  ||g||_inf  coefficient 1/(2 sqrt(3pi))                 = {float(k0):.5f}   (claimed <= 0.163)")
    g1 = 4 * pi / 3 * mp.sqrt(2 * pi) * k0
    print(f"  ||g||_1    coefficient (4pi/3) sqrt(2pi)/(2sqrt(3pi))   = {float(g1):.5f}   (claimed 1.710)")
    wginf = k0 * (1 / mp.sqrt(mp.e) + 4 * pi / 3)
    print(f"  ||wg||_inf coefficient (1/sqrt e + 4pi/3)/(2sqrt(3pi))  = {float(wginf):.5f}   (claimed 0.782 <= 0.79)")
    wg1 = 4 * pi / 3 * k0 * (2 + 4 * pi / 3 * mp.sqrt(2 * pi))
    print(f"  ||wg||_1   coefficient (4pi/3) k0 (2 + (4pi/3)sqrt(2pi)) = {float(wg1):.5f}   (claimed 8.53 <= 8.6)")
    vinf = 2 * 0.163 + 1.71 / pi
    print(f"  ||v||_inf  2*0.163 + 1.71/pi                            = {float(vinf):.5f}   (claimed <= 0.88)")
    zv = (1.71 + 8.6) / pi + 2 * 0.79
    print(f"  ||zeta v|| (1.71+8.6)/pi + 2*0.79                       = {float(zv):.5f}   (claimed <= 4.9)")
    umax = mp.findroot(lambda u: u * mp.tanh(u) - 1, 1.2)
    m = umax / mp.cosh(umax)
    print(f"  max u/cosh u = {float(m):.6f} at u = {float(umax):.6f};  2*max = {float(2*m):.5f} (claimed 1.3255)")
    c22 = (2 * m + 4 * pi / 3) / mp.sqrt(2 * pi)
    print(f"  (S1) coefficient (2max + 4pi/3)/sqrt(2pi)               = {float(c22):.6f}   (claimed <= 2.2)")
    # explicit chi: max |chi'|
    hs = [mp.mpf(2 * pi / 3) + (2 * pi / 3) * i / 4000 for i in range(1, 4000)]
    der = max(abs(mp.diff(chi_explicit, y)) for y in hs[::20])
    print(f"  explicit chi (exp(-1/t) gluing over [2pi/3, 4pi/3]): max |chi'| ~ {float(der):.4f}  (need <= 1)")
    # on L: cos y <= -1/2 and sin(|y|/2) >= sqrt3/2 ; on [pi/2, 4pi/3]: cos y <= 0, sin(y/2) >= sin(pi/4)
    ys = [2 * pi / 3 + (2 * pi / 3) * i / 1000 for i in range(1001)]
    print(f"  on L: max cos y = {float(max(mp.cos(y) for y in ys)):.6f} (<= -1/2), min sin(y/2) = {float(min(mp.sin(y/2) for y in ys)):.6f} (>= 0.866025)")
    ys = [pi / 2 + (4 * pi / 3 - pi / 2) * i / 1000 for i in range(1001)]
    print(f"  on [pi/2,4pi/3]: max cos y = {float(max(mp.cos(y) for y in ys)):.2e} (<= 0), min sin(y/2) = {float(min(mp.sin(y/2) for y in ys)):.6f} (>= 0.707107)")


def s_fun(zeta, A):
    Z = -2j * A * mp.sinh(zeta / 2)
    return mp.erf(Z), Z


def s_minus_sign(zeta, A):
    """s(zeta) - sgn(Im zeta), computed without cancellation via erfc."""
    Z = -2j * A * mp.sinh(zeta / 2)
    if mp.im(zeta) > 0:
        return -mp.erfc(Z)
    return mp.erfc(-Z)


def sec_s1s2():
    print("== (S1)/(S2) for the erf part s (no dbar correction) ==")
    pi = mp.pi
    for A in (1, 1.5, 2, 3):
        A = mp.mpf(A)
        worst = 0
        for iy in range(0, 61):
            y = pi / 2 + (4 * pi / 3 - pi / 2) * iy / 60
            for ix in range(-200, 201):
                x = mp.mpf(ix) / 10
                zeta = mp.mpc(x, y)
                val = abs(zeta) * abs(s_minus_sign(zeta, A)) * A * mp.e ** (2 * A * A)
                worst = max(worst, val)
        # (S2): |s(iy) - 1| <= erfc(2Ay/pi)
        w2 = 0
        for iy in range(1, 201):
            y = (pi / 2) * iy / 200
            lhs = abs(s_minus_sign(mp.mpc(0, y), A))
            rhs = mp.erfc(2 * A * y / pi)
            w2 = max(w2, float(lhs / rhs))
        print(f"  A={float(A):3.1f}: max_(pi/2<=y<=4pi/3,|x|<=20) |zeta||s - 1| * A e^(2A^2) = {float(worst):.4f} (claimed <= 2.2); "
              f"max |s(iy)-1|/erfc(2Ay/pi) = {w2:.4f} (<= 1)")


def sec_geom():
    print("== Lemma 4.1 and the sign/symmetry identities ==")
    random.seed(2)
    for k in range(2, 9):
        s0 = (math.pi / 2) / math.sin(math.pi / (2 * k))
        assert k <= s0 <= math.pi * k / 2
        nO = bad_cover = bad_im = bad_sgn = bad_r = 0
        min_ratio = 1e9
        for _ in range(40000):
            R = 10 ** random.uniform(-0.5, 1.6) * k
            th = random.uniform(0, 2 * math.pi)
            zeta = R * complex(math.cos(th), math.sin(th))
            dists = [abs((zeta * complex(math.cos(-math.pi * l / k), math.sin(-math.pi * l / k))).imag) for l in range(k)]
            if min(dists) < math.pi / 2:
                continue
            nO += 1
            js = []
            for j in range(2 * k):
                Pj = s0 * complex(math.cos((j + .5) * math.pi / k), math.sin((j + .5) * math.pi / k))
                w = zeta - Pj
                if w == 0:
                    js.append(j)
                    continue
                a = math.atan2(w.imag, w.real) % (2 * math.pi)
                if j * math.pi / k - 1e-12 <= a <= (j + 1) * math.pi / k + 1e-12:
                    js.append(j)
            if not js:
                bad_cover += 1
                continue
            j = js[0]
            imk = (zeta ** k).imag
            ratio = abs(imk) / (k * abs(zeta) ** (k - 1))
            min_ratio = min(min_ratio, ratio)
            if ratio < 1 - 1e-12:
                bad_im += 1
            if (1 if imk > 0 else -1) != (-1) ** j:
                bad_sgn += 1
            if abs(zeta) < s0 - 1e-12:
                bad_r += 1
        print(f"  k={k}: s0={s0:.4f}; {nO} random points of O: not covered by any T_j: {bad_cover}; |Im z^k| < k r^(k-1): {bad_im} "
              f"(min ratio {min_ratio:.4f}); wrong sign: {bad_sgn}; r < s0: {bad_r}")
    # product identity and sign identity
    worst = 0
    for k in range(1, 9):
        for _ in range(200):
            th = random.uniform(0, 2 * math.pi)
            lhs = math.prod(math.sin(th - math.pi * l / k) for l in range(k))
            rhs = (-1) ** (k - 1) * 2 ** (1 - k) * math.sin(k * th)
            worst = max(worst, abs(lhs - rhs))
    print(f"  prod_l sin(th - pi l/k) = (-1)^(k-1) 2^(1-k) sin(k th): max error {worst:.1e} (k<=8)")
    # symmetry S_k(conj z) = -conj S_k(z) using the surrogate s (same symmetries as S: odd, s(conj z) = -conj s(z))
    A = mp.mpf(1.5)
    worst = 0
    for k in range(1, 6):
        for _ in range(30):
            z = mp.mpc(random.uniform(-2, 2), random.uniform(-2, 2))
            Sk = lambda zz: (-1) ** (k - 1) * mp.fprod(s_fun(mp.e ** (-1j * mp.pi * l / k) * zz, A)[0] for l in range(k))
            worst = max(worst, float(abs(Sk(mp.conj(z)) + mp.conj(Sk(z))) / (1 + abs(Sk(z)))))
    print(f"  S_k(conj z) = -conj S_k(z) (surrogate, k<=5): max rel. error {worst:.1e}")


def sec_s4():
    print("== (S4) for the surrogate s and the threshold j_1 ==")
    # Cauchy-bound threshold: need r_j >= (2/3) log j and ((5A)^k j^(k/2))^(1/j) e^(1/log j) <= 9/8
    for A in (1.0, 1.5, 3.0):
        for k in (1, 2, 4):
            j = 3
            while True:
                lj = math.log(j)
                rj = lj - math.log(lj) - math.log(4 * k * A * A)
                ok = rj >= 2 * lj / 3 and math.exp((k * math.log(5 * A) + k * lj / 2) / j + 1 / lj) <= 9 / 8
                if ok:
                    break
                j = int(j * 1.05) + 1
            print(f"  A={A}, k={k}: the two sufficient conditions in the proof of (S4) first hold near j ~ {j:.3g} (log j = {math.log(j):.1f})")
    print("  (so n_0 >= j_1 is astronomically large; the 27/(16 log j) bound itself is not testable at accessible j, see s4 in the report)")


def sec_lemma52():
    print("== Lemma 5.2 / Proposition 5.3 with only n > c/pi ==")
    # Lemma 5.2 claims lambda_1^D(U_n) <= n^2 lambda^flat(U) (1 - c^2/(6n^2))^(-2) for U in D(0,c), n > c/pi.
    # Take n = 2, c = 6 (c/n = 3 < pi).  U/n = {2.9 < r < 3, |phi| < d} (annular sector in the tangent plane), U = 2*(U/n).
    n, c = 2, 6.0
    fac = (1 - c * c / (6 * n * n)) ** (-2)
    for d in (0.05, 0.02, 0.01):
        # rigorous lower bound on the sphere: Wirtinger in phi: int |u_phi|^2 dphi >= (pi/(2d))^2 int u^2 dphi, and
        # |grad u|^2 >= u_phi^2 / sin^2 r with sin r <= sin 2.9 on [2.9, 3].
        lam_sphere_lb = (math.pi / (2 * d)) ** 2 / math.sin(2.9) ** 2
        # rigorous upper bound for the flat annular sector via the test function sin(pi(r-2.9)/0.1) cos(pi phi/(2d)):
        lam_flat_ub = (math.pi / 0.1) ** 2 + (math.pi / (2 * d)) ** 2 / 2.9 ** 2
        print(f"  d={d}: lambda_1^D(U_n) >= {lam_sphere_lb:.4g}  >  n^2 lambda^flat(U) (1-c^2/6n^2)^-2 <= {fac * lam_flat_ub:.4g}"
              f"  -> Lemma 5.2 as stated FAILS: {lam_sphere_lb > fac * lam_flat_ub}")
    # Proposition 5.3: n=2, c=6, one diameter (alpha = pi), w = 6.06: every f in H_2 satisfies the hypothesis
    # (every point of D(0,6) is within distance 6 < w of the diameter), but the conclusion reads
    rhs = 6.06 / math.sin(math.pi / 2) + float(mp.besseljzero(1, 1)) / (1 - c * c / (6 * n * n))
    print(f"  Prop 5.3 at n=2, c=6, alpha=pi, w=6.06: conclusion 'c <= {rhs:.3f}' is false for c = 6 (hypothesis holds for every f).")
    print(f"  With n > c/sqrt(6) (i.e. 1 - c^2/(6n^2) > 0) both statements are correct.")


SECTIONS = {"mh": sec_mh, "erf": sec_erf, "const": sec_const, "s1s2": sec_s1s2, "geom": sec_geom, "s4": sec_s4,
            "lemma52": sec_lemma52}

if __name__ == "__main__":
    names = sys.argv[1:] or list(SECTIONS)
    for nm in names:
        SECTIONS[nm]()
