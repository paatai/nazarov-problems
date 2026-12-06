"""
AB1 numerics (evidence only, not proof).

Q_c = time-frequency limiting operator on L^2(-1,1), kernel sin(c(s-u))/(pi(s-u)).
lambda_0(c) = ||Q_c||.  For E=[-a,a], Sigma=[-b,b] with fhat(l)=int f e^{-2 pi i l x} dx,
||P_E P_Sigma||^2 = lambda_0(2 pi a b).

Checks:
 1. lambda_0(c) by Gauss-Legendre Nystrom on the even subspace (high precision), convergence in N.
 2. Scaling check: Nystrom directly on [-a,a] with kernel sin(2 pi b (x-y))/(pi (x-y)).
 3. Kaiser-Bessel window g(t)=I_0(c sqrt(1-t^2)): Fourier transform identity, Rayleigh quotient,
    proven bounds, comparison with 1-lambda_0 and with Slepian's asymptotics 4 sqrt(pi) c^{1/2} e^{-2c}.
 4. Harmonic-measure density of C minus the two rays |t|>=r at a real point x (total mass, reproduction
    of a bounded harmonic function).
 5. Lower bound 1-lambda_0 >= 1/(1+M(c)).
 6. C = 1/(1-sqrt(lambda_0)), C' = lambda_0/(1-lambda_0), log C/(|E||Sigma|) versus pi.
"""
import sys
import time
import mpmath as mp

mp.mp.dps = 80


def gauss_legendre(n):
    """Nodes/weights on [-1,1] by Newton iteration at current precision."""
    xs, ws = [], []
    for i in range(1, n + 1):
        x = mp.cos(mp.pi * (i - mp.mpf(1) / 4) / (n + mp.mpf(1) / 2))
        for _ in range(100):
            p0, p1 = mp.mpf(1), x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1)
            dx = p1 / dp
            x -= dx
            if abs(dx) < mp.mpf(10) ** (-mp.mp.dps + 5):
                break
        p0, p1 = mp.mpf(1), x
        for k in range(2, n + 1):
            p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
        dp = n * (x * p1 - p0) / (x * x - 1)
        xs.append(x)
        ws.append(2 / ((1 - x * x) * dp * dp))
    return xs, ws


def sinc_kernel(c, v):
    if v == 0:
        return c / mp.pi
    return mp.sin(c * v) / (mp.pi * v)


def lambda0_even(c, n):
    """Top eigenvalue of Q_c on even functions = lambda_0(c); n GL nodes on [0,1]."""
    c = mp.mpf(c)
    xs, ws = gauss_legendre(n)
    xs = [(x + 1) / 2 for x in xs]
    ws = [w / 2 for w in ws]
    A = mp.matrix(n, n)
    for i in range(n):
        for j in range(i, n):
            val = mp.sqrt(ws[i] * ws[j]) * (sinc_kernel(c, xs[i] - xs[j]) + sinc_kernel(c, xs[i] + xs[j]))
            A[i, j] = val
            A[j, i] = val
    ev = mp.eigsy(A, eigvals_only=True)
    return max(ev)


def lambda0_direct(a, b, n):
    """Top eigenvalue of P_E P_Sigma P_E on L^2(-a,a), kernel sin(2 pi b(x-y))/(pi(x-y)), no rescaling."""
    a, b = mp.mpf(a), mp.mpf(b)
    xs, ws = gauss_legendre(n)
    xs = [a * x for x in xs]
    ws = [a * w for w in ws]
    A = mp.matrix(n, n)
    for i in range(n):
        for j in range(i, n):
            v = xs[i] - xs[j]
            k = 2 * b if v == 0 else mp.sin(2 * mp.pi * b * v) / (mp.pi * v)
            val = mp.sqrt(ws[i] * ws[j]) * k
            A[i, j] = val
            A[j, i] = val
    ev = mp.eigsy(A, eigvals_only=True)
    return max(ev)


# ---------- Kaiser-Bessel window ----------
def kb_ft_numeric(c, xi):
    c, xi = mp.mpf(c), mp.mpf(xi)
    return 2 * mp.quad(lambda t: mp.besseli(0, c * mp.sqrt(1 - t * t)) * mp.cos(xi * t), [0, 0.5, 1])


def kb_ft_closed(c, xi):
    c, xi = mp.mpf(c), mp.mpf(xi)
    u = c * c - xi * xi
    if u > 0:
        w = mp.sqrt(u)
        return 2 * mp.sinh(w) / w
    if u < 0:
        w = mp.sqrt(-u)
        return 2 * mp.sin(w) / w
    return mp.mpf(2)


def kb_in(c):
    """int_{-c}^{c} |F|^2 dxi = 8 int_0^c sinh(w)^2/(w sqrt(c^2-w^2)) dw."""
    c = mp.mpf(c)
    # substitute w = c - s^2 to remove the endpoint singularity
    f = lambda s: 8 * mp.sinh(c - s * s) ** 2 / ((c - s * s) * mp.sqrt(2 * c - s * s)) * 2
    return mp.quad(f, mp.linspace(0, mp.sqrt(c), 8))


def kb_out(c):
    """int_{|xi|>c} |F|^2 dxi = 8 int_0^inf sin(v)^2/(v sqrt(c^2+v^2)) dv."""
    c = mp.mpf(c)
    V = 40 * mp.pi
    f = lambda v: mp.sin(v) ** 2 / (v * mp.sqrt(c * c + v * v)) if v != 0 else mp.mpf(0)
    head = mp.quad(f, mp.linspace(0, V, 81))
    # tail: sin^2 = (1 - cos 2v)/2; int_V^inf dv/(v sqrt(c^2+v^2)) = asinh(c/V)/c
    tail_mono = mp.asinh(c / V) / (2 * c)
    tail_osc = mp.quadosc(lambda v: mp.cos(2 * v) / (v * mp.sqrt(c * c + v * v)), [V, mp.inf], omega=2) / 2
    return 8 * (head + tail_mono - tail_osc)


def kb_total_direct(c):
    """2 pi int_{-1}^{1} I_0(c sqrt(1-t^2))^2 dt (Plancherel check of In+Out)."""
    c = mp.mpf(c)
    return 2 * mp.pi * 2 * mp.quad(lambda t: mp.besseli(0, c * mp.sqrt(1 - t * t)) ** 2, [0, 0.25, 0.5, 0.75, 1])


def bound_kb_explicit(c):
    """Proven: 1-lambda_0 <= (8/sqrt(pi)) (log c + 3/2) c^{1/2} e^{-2c} / ((1-e^{-c})^2 erf(sqrt c)), c>=1."""
    c = mp.mpf(c)
    return 8 / mp.sqrt(mp.pi) * (mp.log(c) + mp.mpf(3) / 2) * mp.sqrt(c) * mp.exp(-2 * c) / (
        (1 - mp.exp(-c)) ** 2 * mp.erf(mp.sqrt(c)))


def M_of_c(c):
    """Proven: 1-lambda_0 >= 1/(1+M(c)), M(c) = (4/sqrt(pi)) (c+1)^{3/2} (c+1/2)^{-1/2} e^{2c+2}."""
    c = mp.mpf(c)
    return 4 / mp.sqrt(mp.pi) * (c + 1) ** mp.mpf(1.5) / mp.sqrt(c + mp.mpf(1) / 2) * mp.exp(2 * c + 2)


# ---------- harmonic measure of C minus {|t|>=r} ----------
def hm_density(r, x, t):
    r, x, t = mp.mpf(r), mp.mpf(x), mp.mpf(t)
    return mp.sqrt(r * r - x * x) / (mp.pi * abs(t - x) * mp.sqrt(t * t - r * r))


def hm_checks():
    out = []
    for r, x in [(1, 0), (1, 0.3), (2, -1.7), (5, 4.9)]:
        r, x = mp.mpf(r), mp.mpf(x)
        # t = sgn*(r + s^2): rho(x,t) dt = (2/pi) sqrt(r^2-x^2) / (|t-x| sqrt(2r+s^2)) ds  (no singularity)
        def dens(s, sgn):
            t = sgn * (r + s * s)
            return 2 * mp.sqrt(r * r - x * x) / (mp.pi * abs(t - x) * mp.sqrt(2 * r + s * s))
        # consistency of the closed-form density with this substitution at one point
        s0 = mp.mpf('0.37')
        t0 = r + s0 * s0
        assert abs(hm_density(r, x, t0) * 2 * s0 - dens(s0, 1)) < mp.mpf(10) ** (-60)
        mass = mp.quad(lambda s: dens(s, 1), [0, 1, 5, mp.inf]) + mp.quad(lambda s: dens(s, -1), [0, 1, 5, mp.inf])
        # bounded harmonic test function u(z) = Re 1/(arcsin(z/r) - 2); on the slits arcsin(t/r) = +-pi/2 +- i arccosh(|t|/r)
        bR = lambda s: mp.re(1 / (mp.pi / 2 + 1j * mp.acosh(1 + s * s / r) - 2))
        bL = lambda s: mp.re(1 / (-mp.pi / 2 + 1j * mp.acosh(1 + s * s / r) - 2))
        poisson = mp.quad(lambda s: dens(s, 1) * bR(s), [0, 1, 5, mp.inf]) + mp.quad(
            lambda s: dens(s, -1) * bL(s), [0, 1, 5, mp.inf])
        exact = mp.re(1 / (mp.asin(x / r) - 2))
        out.append((float(r), float(x), mp.nstr(mass, 20), mp.nstr(poisson, 20), mp.nstr(exact, 20)))
    return out


def main():
    t0 = time.time()
    print("== 4. harmonic measure checks: (r, x, total mass, Poisson integral, exact u(x)) ==")
    for row in hm_checks():
        print("  ", row)
    print("== 3a. Kaiser-Bessel FT identity: numeric vs closed form ==")
    for c, xi in [(3, 0), (3, 1.7), (3, 3), (3, 5.2), (10, 2.5), (10, 14)]:
        print("   c=%s xi=%s  %s  %s" % (c, xi, mp.nstr(kb_ft_numeric(c, xi), 25), mp.nstr(kb_ft_closed(c, xi), 25)))
    print("== 3b. Plancherel check In+Out = 2 pi ||g||^2 ==")
    for c in [2, 7]:
        print("   c=%s  In+Out=%s  direct=%s" % (c, mp.nstr(kb_in(c) + kb_out(c), 25), mp.nstr(kb_total_direct(c), 25)))
    sys.stdout.flush()

    print("== 2. scaling check: direct Nystrom on [-a,a], kernel sin(2 pi b(x-y))/(pi(x-y)) vs lambda_0(2 pi a b) ==")
    for a, b in [(0.5, 0.5), (1.0, 0.7), (1.5, 1.5)]:
        c = 2 * mp.pi * a * b
        ld = lambda0_direct(a, b, 70)
        le = lambda0_even(c, 40)
        print("   a=%s b=%s c=%s  1-lam(direct)=%s  1-lam0(c)=%s" % (a, b, mp.nstr(c, 8), mp.nstr(1 - ld, 15), mp.nstr(1 - le, 15)))
    sys.stdout.flush()

    print("== 1. convergence of 1-lambda_0(c) in N (even subspace) ==")
    for c in [10, 30]:
        for n in [30, 40, 50]:
            print("   c=%s N=%s  1-lam0=%s" % (c, n, mp.nstr(1 - lambda0_even(c, n), 20)))
    sys.stdout.flush()

    print("== 5/6. table ==")
    hdr = "   c | L=|E||S| | 1-lam0 | 4sqrt(pi)c^.5e^-2c | KB Rayleigh 1-RQ | KB proven bound | 10c e^-2c | 1/(1+M) | C | C' | logC/L | Gauss: logC_G/L"
    print(hdr)
    rows = []
    for c in [1, 2, 3, 5, 8, 10, 14.137166941154069, 20, 25, 30]:
        c = mp.mpf(c)
        lam = lambda0_even(c, 50)
        one_m = 1 - lam
        asym = 4 * mp.sqrt(mp.pi) * mp.sqrt(c) * mp.exp(-2 * c)
        In, Out = kb_in(c), kb_out(c)
        kb_ray = Out / (In + Out)
        kbb = bound_kb_explicit(c) if c >= 1 else mp.inf
        b10 = 10 * c * mp.exp(-2 * c)
        low = 1 / (1 + M_of_c(c))
        C = 1 / (1 - mp.sqrt(lam))
        Cp = lam / (1 - lam)
        L = 2 * c / mp.pi
        # Gaussian f=e^{-pi x^2}, E=Sigma=[-a,a] with 4a^2=L: C >= ||f||^2 / (2 int_{|x|>a} e^{-2 pi x^2})
        a = mp.sqrt(L) / 2
        gC = (1 / mp.sqrt(2)) / (2 * mp.erfc(mp.sqrt(2 * mp.pi) * a) / mp.sqrt(2))
        rows.append((c, L, one_m, asym, kb_ray, kbb, b10, low, C, Cp))
        print("   %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s" % (
            mp.nstr(c, 6), mp.nstr(L, 6), mp.nstr(one_m, 8), mp.nstr(asym, 8), mp.nstr(kb_ray, 8), mp.nstr(kbb, 6),
            mp.nstr(b10, 6), mp.nstr(low, 6), mp.nstr(C, 8), mp.nstr(Cp, 8), mp.nstr(mp.log(C) / L, 6),
            mp.nstr(mp.log(gC) / L, 6)))
        sys.stdout.flush()
        assert low <= one_m <= kb_ray, "bound violated"
        if c >= 1:
            assert kb_ray <= kbb
        if c >= 2:
            assert kbb <= b10
    print("all inequalities  1/(1+M) <= 1-lam0 <= KB Rayleigh <= KB proven bound (<= 10 c e^{-2c} for c>=2) hold")
    print("elapsed %.1f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
