"""Independent numerical checks for paper audit 2 of paper/rough-burgers (evidence only, not proof).

Single-threaded; mpmath + numpy. Run: python3 audit2_checks.py > audit2_checks.txt

(A) Remark 5.1(a): u_a = Im q(I(e^{2 pi i x})), I(z) = (z - a)/(1 - a z), compared with V(x') (tan pi x' = (1+a)/(1-a) tan pi x)
    and with -phi_x of Joulin-Denet eq. (35) (arXiv:0806.4338), xi computed directly from tan(pi x) = A sinh(xi), A = (1-a)/(1+a).
(B) Theorem 1.4 / Remark 5.1(a): Fourier coefficients of f = u^2/2 + Ht u vanish for k != 0, tested as
    (u^2/2)^(k) = i sgn(k) u^(k)  [since (Ht u)^(k) = -i sgn(k) u^(k)], with u^(k), (u^2)^(k) computed by quadrature
    (no principal-value integrals); and int u = Im q(-a), (1/2)||u||_2^2 = Re q(-a) - 1/2.
(C) Theorem 3.3: V has ||V||_2 = 1 and the sine coefficients b_k of V, computed by quadrature.
(D) Remark 6.3: ratio ||K f||^2/||f||^2 for f = e^{2 pi i k x} 1_(0,T), and the per-mode operator norm of the Volterra
    convolution with e^{-s} on L^2(0, L) (discretized, largest singular value), compared with 1 - e^{-L} and sqrt(ratio).
(E) Theorem 1.3(c)/(P5): the KNS evolution of the datum V (pseudo-spectral, coarse) has ||S(t)V||_inf <= 1/(2t);
    and Remark 6.4(c)/comment after Cor. 6.2: osc S(t)u0 for a bounded datum tends to osc u0 as t -> 0.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30
pi = mp.pi


def q(z):
    return 1 + 8 / pi**2 * mp.atanh(mp.sqrt(z))**2


def V(x):
    x = mp.mpf(x) % 1
    return 2 / pi * mp.log(mp.cot(pi * x / 2))


def u_mob(x, a):
    z = mp.expjpi(2 * mp.mpf(x))
    w = (z - a) / (1 - a * z)
    return mp.im(q(w))


def jd_phix(X, A):
    """Joulin-Denet eq. (35): phi_x(X) = -(1/pi) sign(xi) log((cosh xi + 1)/(cosh xi - 1)), tan(X/2) = A sinh xi, |X| < pi."""
    xi = mp.asinh(mp.tan(X / 2) / A)
    return -1 / pi * mp.sign(xi) * mp.log((mp.cosh(xi) + 1) / (mp.cosh(xi) - 1))


def check_A():
    print("(A) Moebius members vs V(x') and vs Joulin-Denet eq. (35)")
    worst1 = worst2 = mp.mpf(0)
    for a in [mp.mpf(0), mp.mpf('0.05'), mp.mpf('0.4'), mp.mpf('0.8'), mp.mpf('0.97')]:
        A = (1 - a) / (1 + a)
        for x in [mp.mpf('-0.43'), mp.mpf('-0.2'), mp.mpf('-0.01'), mp.mpf('0.003'), mp.mpf('0.17'), mp.mpf('0.31'), mp.mpf('0.49')]:
            u = u_mob(x, a)
            xp = mp.atan((1 + a) / (1 - a) * mp.tan(pi * x)) / pi
            e1 = abs(u - V(xp))
            e2 = abs(-u - jd_phix(2 * pi * x, A))
            worst1, worst2 = max(worst1, e1), max(worst2, e2)
        print(f"   a={mp.nstr(a, 3):>5}  A={mp.nstr(A, 6):>9}  max|u-V(x')|={mp.nstr(worst1, 3)}  max|-u - JD35|={mp.nstr(worst2, 3)}")
    # a < 0 gives A > 1, outside JD's range 0 < A <= 1 (A = tanh(B_max/2)); the formula still matches formally:
    a = mp.mpf('-0.5'); A = (1 - a) / (1 + a); x = mp.mpf('0.21')
    print(f"   a=-0.5 (A={mp.nstr(A, 4)} > 1, outside JD's range): |-u - JD35-formula| = {mp.nstr(abs(-u_mob(x, a) - jd_phix(2 * pi * x, A)), 3)}")
    # orientation: with I(z) = (z + a)/(1 + a z) the factor would be inverted
    a = mp.mpf('0.4'); x = mp.mpf('0.21')
    z = mp.expjpi(2 * x); w = (z + a) / (1 + a * z)
    xp_inv = mp.atan((1 - a) / (1 + a) * mp.tan(pi * x)) / pi
    print(f"   convention check, I(z)=(z+a)/(1+az): |Im q(I) - V(x'_inv)| = {mp.nstr(abs(mp.im(q(w)) - V(xp_inv)), 3)}")


def sing_points(a):
    """Points x in [0,1) where u_mob(., a) is singular: I(e^{2 pi i x}) = 1, i.e. e^{2 pi i x} = 1 (x=0) for real a."""
    return [mp.mpf(0)]


def fourier_coeff(f, k, pts):
    """\\hat f(k) = int_0^1 f(x) e^{-2 pi i k x} dx by tanh-sinh quadrature with breakpoints at the log singularities."""
    nodes = sorted(set([mp.mpf(0), mp.mpf(1)] + [p for p in pts if 0 < p < 1]))
    # extra breakpoints help the oscillatory integrand
    fine = []
    for i in range(len(nodes) - 1):
        lo, hi = nodes[i], nodes[i + 1]
        m = max(4, 4 * abs(k))
        fine += [lo + (hi - lo) * j / m for j in range(m)]
    fine.append(nodes[-1])
    return mp.quad(lambda x: f(x) * mp.expjpi(-2 * k * x), fine)


def check_B():
    print("(B) Fourier test of u^2/2 + Ht u = const for Moebius members (no p.v. integrals)")
    mp.mp.dps = 20
    for a in [mp.mpf('0.4'), mp.mpf('-0.3')]:
        f = lambda x: u_mob(x, a)
        f2 = lambda x: u_mob(x, a)**2 / 2
        m0 = fourier_coeff(f, 0, [])
        n2 = 2 * fourier_coeff(f2, 0, [])
        qa = q(-a)
        print(f"   a={mp.nstr(a, 2)}: int u = {mp.nstr(mp.re(m0), 3)} (Im q(-a) = {mp.nstr(mp.im(qa), 3)}); "
              f"||u||^2/2 = {mp.nstr(mp.re(n2) / 2, 12)}, Re q(-a) - 1/2 = {mp.nstr(mp.re(qa) - mp.mpf(1) / 2, 12)}")
        worst = mp.mpf(0)
        for k in [1, 2, 3, -1, 5]:
            uk = fourier_coeff(f, k, [])
            u2k = fourier_coeff(f2, k, [])
            res = abs(u2k - 1j * mp.sign(k) * uk)
            worst = max(worst, res)
        print(f"      max_k |(u^2/2)^(k) - i sgn(k) u^(k)| over k in {{1,2,3,-1,5}} = {mp.nstr(worst, 3)}  (|u^(1)| = {mp.nstr(abs(fourier_coeff(f, 1, [])), 4)})")
    mp.mp.dps = 30


def check_C():
    print("(C) ||V||_2 and sine coefficients of V (V(x) = sum_k b_k sin(2 pi k x))")
    mp.mp.dps = 25
    n2 = mp.quad(lambda x: V(x)**2, [0, mp.mpf(1) / 2, 1])
    print(f"   ||V||_2^2 = {mp.nstr(n2, 20)}")
    for k in [1, 2, 3, 10]:
        bk = 2 * mp.quad(lambda x: V(x) * mp.sin(2 * pi * k * x), [mp.mpf(j) / (4 * k) for j in range(4 * k + 1)])
        print(f"   b_{k} = {mp.nstr(bk, 15)}")
    mp.mp.dps = 30


def check_D():
    print("(D) Remark 6.3: ratio formula and per-mode operator norms")
    for L in [0.5, 2.0, 10.0, 100.0]:
        Lm = mp.mpf(L)
        num = mp.quad(lambda s: (1 - mp.e**(-s))**2, [0, Lm])
        ratio_quad = num / Lm
        ratio_formula = 1 - 2 * (1 - mp.e**(-Lm)) / Lm + (1 - mp.e**(-2 * Lm)) / (2 * Lm)
        # discretized Volterra operator (Kg)(s) = int_0^s e^{-(s-r)} g(r) dr on (0, L), midpoint rule
        n = 1500
        h = L / n
        s = (np.arange(n) + 0.5) * h
        Kmat = np.tril(np.exp(-(s[:, None] - s[None, :])) * h, -1) + np.diag(np.full(n, (1 - np.exp(-h / 2))))
        smax = np.linalg.svd(Kmat, compute_uv=False)[0]
        print(f"   L={L:>6}: ratio quad={mp.nstr(ratio_quad, 12)} formula={mp.nstr(ratio_formula, 12)} "
              f">= 1-2/L={1 - 2 / L:.6f}; norm(disc)={smax:.6f} <= 1-e^-L={1 - np.exp(-L):.6f}; sqrt(ratio)={float(mp.sqrt(ratio_formula)):.6f}")


def kns_evolve(u0, t_end, n, steps):
    """Pseudo-spectral IMEX evolution of u_t + u u_x + Lambda u = 0 on T (Lambda exact via integrating factor, RK4 in the
    nonlinear term). Coarse evidence only."""
    k = np.fft.fftfreq(n, d=1.0 / n)
    lam = 2 * np.pi * np.abs(k)
    ik = 2j * np.pi * k
    dealias = np.abs(k) < n / 3
    uh = np.fft.fft(u0) * dealias
    dt = t_end / steps

    def N(vh):
        v = np.real(np.fft.ifft(vh))
        return -0.5 * ik * np.fft.fft(v * v) * dealias

    E = np.exp(-lam * dt)
    E2 = np.exp(-lam * dt / 2)
    out = []
    for j in range(steps):
        a1 = N(uh)
        a2 = N(E2 * (uh + dt / 2 * a1))
        a3 = N(E2 * uh + dt / 2 * a2)
        a4 = N(E * uh + dt * E2 * a3)
        uh = E * uh + dt / 6 * (E * a1 + 2 * E2 * (a2 + a3) + a4)
        out.append(((j + 1) * dt, np.real(np.fft.ifft(uh))))
    return out


def check_E():
    print("(E) KNS evolution (coarse pseudo-spectral; evidence only)")
    n = 2048
    x = (np.arange(n) + 0.5) / n          # staggered grid avoids x = 0
    v0 = np.array([float(V(xx)) for xx in x])
    out = kns_evolve(v0, 1.0, n, 4000)
    for (t, v) in out:
        if any(abs(t - tt) < 1e-12 for tt in [0.05, 0.1, 0.25, 0.5, 1.0]):
            print(f"   datum V: t={t:.3f}  ||S(t)V||_inf={np.max(np.abs(v)):.5f}  1/(2t)={1 / (2 * t):.5f}  mean={np.mean(v):+.2e}")
    # bounded datum: oscillation tends to osc u0 as t -> 0 (comment after Corollary 6.2)
    u0 = 0.6 * np.sign(np.sin(2 * np.pi * x))   # osc = 1.2 < 2
    out = kns_evolve(u0, 0.2, n, 4000)
    for (t, v) in out:
        if any(abs(t - tt) < 1e-12 for tt in [0.0005, 0.005, 0.05, 0.2]):
            print(f"   datum 0.6 sgn sin: t={t:.4f}  osc S(t)u0={np.max(v) - np.min(v):.4f}  (osc u0 = 1.2; bound 1/t = {1 / t:.1f})")


if __name__ == "__main__":
    check_A()
    check_B()
    check_C()
    check_D()
    check_E()
