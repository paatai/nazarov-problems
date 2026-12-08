"""Checks of Lemmas 3.3, 3.5 and 3.8 of main.tex (the map T_n, the integral formula and the kernel bound).

Stereographic coordinate z = tan(theta/2) e^{i phi} (theta = polar angle from the north pole),
metric 4|dz|^2/(1+|z|^2)^2, Laplace-Beltrami = (1+|z|^2)^2/4 * Euclidean Laplacian.

T_n[t^j](z) := 2 Re( z^j 2F1(-n, n+1; 1+j; |z|^2/(1+|z|^2)) ),  T_n[1] := P_n(cos theta).

Checks:
 (1) T_n[a t^j] = 2 j! Re(a e^{ij phi}) P_n^{-j}(cos theta)  (Ferrers function, DLMF 14.3.1);
 (2) T_n[a t^j] solves Delta u + n(n+1) u = 0 (finite differences);
 (3) integral identity T_n[p](z) = 2Re p(z) - p(0) P_n(cos theta) - 2 Re int_gamma dR_z/dt (t) p(t) dt
     along the straight segment and along a deformed (two-segment) path;
 (4) kernel bound |P_n'(1-w)| <= n(n+1)/2 * I_0(2 sqrt(n(n+1)|w|/2)) for complex w.
Single-threaded, mpmath.
"""
import random
import mpmath as mp

mp.mp.dps = 40


def F(n, j, x):
    return mp.hyp2f1(-n, n + 1, 1 + j, x)


def T_mono(n, j, a, z):
    """T_n[a t^j](z) for j >= 1, or a*P_n(cos theta) for j = 0 (a real)."""
    z = mp.mpc(z)
    x = abs(z) ** 2 / (1 + abs(z) ** 2)
    if j == 0:
        return mp.re(a) * mp.legendre(n, (1 - abs(z) ** 2) / (1 + abs(z) ** 2))
    return 2 * mp.re(a * z ** j * F(n, j, x))


def T_poly(n, coeffs, z):
    return sum(T_mono(n, j, a, z) for j, a in enumerate(coeffs))


def p_eval(coeffs, t):
    return sum(a * t ** j for j, a in enumerate(coeffs))


def kernel_dR(n, z, t):
    """d/dt of R_z(t) = P_n((1-|z|^2+2 t conj(z))/(1+|z|^2))."""
    z = mp.mpc(z)
    s = 1 + abs(z) ** 2
    arg = (1 - abs(z) ** 2 + 2 * t * mp.conj(z)) / s
    return mp.diff(lambda y: mp.legendre(n, y), arg) * 2 * mp.conj(z) / s if False else \
        legendre_deriv(n, arg) * 2 * mp.conj(z) / s


def legendre_deriv(n, y):
    # P_n'(y) via the explicit sum P_n'(y) = sum_k P_n^{(k+1)}(1) (y-1)^k / k!,  P_n^{(m)}(1) = (n+m)!/(2^m m! (n-m)!)
    tot = mp.mpc(0)
    for k in range(0, n):
        m = k + 1
        c = mp.factorial(n + m) / (2 ** m * mp.factorial(m) * mp.factorial(n - m))
        tot += c * (y - 1) ** k / mp.factorial(k)
    return tot


def path_integral(n, coeffs, z, path):
    """int along polygonal path (list of complex vertices from 0 to z) of dR_z/dt * p(t) dt."""
    tot = mp.mpc(0)
    for A, B in zip(path[:-1], path[1:]):
        A, B = mp.mpc(A), mp.mpc(B)
        f = lambda s: kernel_dR(n, z, A + s * (B - A)) * p_eval(coeffs, A + s * (B - A)) * (B - A)
        tot += mp.quad(f, [0, 1])
    return tot


def check1_and_2():
    print("(1),(2) Ferrers identity and eigen-equation")
    for (n, j) in [(5, 2), (9, 4), (12, 12), (30, 7)]:
        a = mp.mpc(0.3, -0.7)
        z = mp.mpc(0.21, 0.13)
        th = 2 * mp.atan(abs(z))
        ph = mp.arg(z)
        lhs = T_mono(n, j, a, z)
        rhs = 2 * mp.factorial(j) * mp.re(a * mp.exp(1j * j * ph)) * mp.legenp(n, -j, mp.cos(th), type=2)
        # finite-difference Laplace-Beltrami
        h = mp.mpf('1e-8')
        u = lambda x, y: T_mono(n, j, a, mp.mpc(x, y))
        x0, y0 = mp.re(z), mp.im(z)
        lap = (u(x0 + h, y0) + u(x0 - h, y0) + u(x0, y0 + h) + u(x0, y0 - h) - 4 * u(x0, y0)) / h ** 2
        LB = (1 + abs(z) ** 2) ** 2 / 4 * lap
        res = LB + n * (n + 1) * u(x0, y0)
        print(f"  n={n:3d} j={j:3d}  T={mp.nstr(lhs, 12):>20s}  Ferrers={mp.nstr(rhs, 12):>20s}  "
              f"|LB u + lam u|/|lam u| = {mp.nstr(abs(res) / abs(n * (n + 1) * lhs), 3)}")


def check3():
    print("(3) integral identity, straight vs deformed path")
    random.seed(1)
    for n in [6, 15, 40]:
        deg = min(n, 8)
        coeffs = [mp.mpf(random.uniform(-1, 1))] + [mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1))
                                                    for _ in range(deg)]
        for z in [mp.mpc(0.3, 0.2), mp.mpc(-0.15, 0.4)]:
            T = T_poly(n, coeffs, z)
            base = 2 * mp.re(p_eval(coeffs, z)) - coeffs[0] * mp.legendre(n, (1 - abs(z) ** 2) / (1 + abs(z) ** 2))
            I1 = path_integral(n, coeffs, z, [0, z])
            I2 = path_integral(n, coeffs, z, [0, 1j * mp.im(z) + 0.1j, z])
            print(f"  n={n:3d} z={mp.nstr(z, 3)}: T={mp.nstr(T, 15)}  straight={mp.nstr(base - 2 * mp.re(I1), 15)}"
                  f"  deformed={mp.nstr(base - 2 * mp.re(I2), 15)}")


def check4():
    print("(4) kernel bound |P_n'(1-w)| <= n(n+1)/2 I_0(2 sqrt(n(n+1)|w|/2))")
    random.seed(2)
    worst = 0
    for _ in range(300):
        n = random.randint(1, 80)
        r = random.uniform(0, 10) / n ** 2
        w = mp.mpc(r * mp.cos(random.uniform(0, 6.3)), r * mp.sin(random.uniform(0, 6.3)))
        lhs = abs(legendre_deriv(n, 1 - w))
        rhs = n * (n + 1) / mp.mpf(2) * mp.besseli(0, 2 * mp.sqrt(n * (n + 1) * abs(w) / 2))
        worst = max(worst, lhs / rhs)
    print(f"  max ratio lhs/rhs over 300 random samples = {mp.nstr(worst, 6)} (must be <= 1)")


if __name__ == "__main__":
    check1_and_2()
    check3()
    check4()
