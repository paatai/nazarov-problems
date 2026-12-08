"""Constants of constructor_B.md (single-threaded, a few seconds).

Functional: Phi(z) = phi(|z|), phi'' = omega(r) = (1 + r^2/s^2)^(-alpha), 1/2 < alpha < 1, scale s > 0.
Normalized profile (s = 1):  p(x) = int_0^x (1+t^2)^(-alpha) dt = x 2F1(1/2, alpha; 3/2; -x^2),
q(1) = int_0^1 (1-t)(1+t^2)^(-alpha) dt,  m = p(inf) = (sqrt(pi)/2) G(alpha-1/2)/G(alpha).
Psi(x) = (1+x^2)^alpha - 1,  Psi''(x) = 2 alpha (1+x^2)^(alpha-2) (1 + (2 alpha - 1) x^2).

sigma(alpha) = (2^a - 1) A1 + (1 - (1-a) 2^a) min(A1, B1) + int_1^inf Psi''(x) b(x) dx,
   A1 = 1/(2 q(1)),  b(x) = 2 m^2/(p(x)^2 x),  B1 = b(1).
Theorem B.3: C_*(beta) <= C(alpha, s) beta^-2,  C(alpha, s) = s m (1 + 2 sigma/s^2);  optimum s^2 = 2 sigma, C = 2 m sqrt(2 sigma).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import mpmath as mp

mp.mp.dps = 25


def p_fun(a):
    return lambda x: x * mp.hyp2f1(mp.mpf(1) / 2, a, mp.mpf(3) / 2, -x * x)


def sigma(a):
    a = mp.mpf(a)
    m = mp.sqrt(mp.pi) / 2 * mp.gamma(a - mp.mpf(1) / 2) / mp.gamma(a)
    p = p_fun(a)
    q1 = mp.quad(lambda t: (1 - t) * (1 + t * t) ** (-a), [0, 1])
    A1 = 1 / (2 * q1)
    b = lambda x: 2 * m ** 2 / (p(x) ** 2 * x)
    B1 = b(mp.mpf(1))
    Psi2 = lambda x: 2 * a * (1 + x * x) ** (a - 2) * (1 + (2 * a - 1) * x * x)
    integral = mp.quad(lambda x: Psi2(x) * b(x), [1, 3, 10, 100, 1e4, 1e8, mp.inf])
    sig = (2 ** a - 1) * A1 + (1 - (1 - a) * 2 ** a) * min(A1, B1) + integral
    return sig, m, p(mp.mpf(1)), q1, A1, B1, integral


def C_of(a):
    sig, m = sigma(a)[:2]
    return 2 * m * mp.sqrt(2 * sig)


def main():
    # sanity check of the closed form of p against quadrature
    a = mp.mpf(3) / 4
    for x in [0.5, 1, 3, 20]:
        x = mp.mpf(x)
        assert abs(p_fun(a)(x) - mp.quad(lambda t: (1 + t * t) ** (-a), [0, x])) < mp.mpf(10) ** -15
    print("alpha    m_alpha   p(1)     q(1)     A1      B1       int      sigma    C=2m sqrt(2 sigma)   s_opt")
    best = None
    for k in range(54, 100, 3):
        a = mp.mpf(k) / 100
        sig, m, p1, q1, A1, B1, integral = sigma(a)
        C = 2 * m * mp.sqrt(2 * sig)
        if best is None or C < best[0]:
            best = (C, a)
        print(f"{float(a):.2f}  {float(m):8.4f}  {float(p1):.4f}  {float(q1):.4f}  {float(A1):.4f}  {float(B1):7.3f}  "
              f"{float(integral):8.3f}  {float(sig):8.3f}  {float(C):10.3f}  {float(mp.sqrt(2*sig)):8.3f}")
    C, a = best
    lo, hi = a - mp.mpf(3) / 100, a + mp.mpf(3) / 100
    for _ in range(30):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if C_of(m1) < C_of(m2):
            hi = m2
        else:
            lo = m1
    a_opt = (lo + hi) / 2
    sig, m, p1, q1, A1, B1, integral = sigma(a_opt)
    print(f"\nrefined optimum: alpha = {float(a_opt):.5f}, sigma = {float(sig):.5f}, m = {float(m):.5f}, "
          f"s_opt = {float(mp.sqrt(2*sig)):.5f}, C = {float(2*m*mp.sqrt(2*sig)):.5f}")
    sig, m, p1, q1, A1, B1, integral = sigma(mp.mpf(3) / 4)
    print(f"alpha = 3/4: m = {float(m):.6f}, p(1) = {float(p1):.6f}, q(1) = {float(q1):.6f}, A1 = {float(A1):.6f}, "
          f"B1 = {float(B1):.6f}, integral = {float(integral):.6f}, sigma = {float(sig):.6f}, "
          f"s_opt = {float(mp.sqrt(2*sig)):.6f}, C = {float(2*m*mp.sqrt(2*sig)):.6f}")
    print(f"arctan functional: pi^2/(2 arctan(1)^2) = {float(mp.pi**2/(2*mp.atan(1)**2)):.6f}")


if __name__ == "__main__":
    main()
