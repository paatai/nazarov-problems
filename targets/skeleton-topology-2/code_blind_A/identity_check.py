"""Independent check of the identity behind Theorem 1.

Claim (I).  Phi(w) = sum a_n w^n analytic in the disc with finite Dirichlet integral,
v the solution of   Lap v = -2|Phi'|^2,  dv/dn = -2 A delta_{s0}   (A = int |Phi'|^2),
c_m = b_m - b_{m-1},  b_m = a_m s0^m (m >= 1), b_0 = 0.  Then

     - d/dt v(t s0)|_{t=0} = sum_{m>=1} (m - 1/2) |c_m|^2 .

v is computed here WITHOUT the formula, for polynomials Phi, by solving the Neumann
problem mode by mode:  v = -|Phi|^2/2 + (2A/pi) log|zeta - s0| + Re H(zeta), where the
Fourier coefficients of H come from the boundary condition.  Then
 (1) the derivative at 0 is compared with (I);
 (2) at random points zeta0 the derivative of v along the hyperbolic geodesic to s0 is
     compared with (I) for Phi o T, T the disc automorphism with T(0)=zeta0,
     T(1)=s0 (Taylor coefficients of Phi o T by FFT);
 (3) the weak form is tested against a few test functions by quadrature.
The polynomials are random and in general NOT univalent (the identity does not need it).
"""
import numpy as np

rng = np.random.default_rng(7)


def make(a, s0):
    """a[0..N]; returns grad v as a complex function  g = v_x - i v_y = 2 dv/dzeta"""
    N = len(a) - 1
    n = np.arange(N + 1)
    A = np.pi * np.sum(n * abs(a) ** 2)
    # d/dr |Phi|^2/2 = Re( zeta Phi' conj(Phi) ) on the circle, Fourier modes k = m-n
    p = n * a
    h = np.zeros(N + 1, complex)          # H = sum_{k>=1} h_k zeta^k
    for k in range(1, N + 1):
        ck = np.sum(p[k:] * np.conj(a[:N + 1 - k]))       # mode +k of zeta Phi' conj Phi
        cmk = np.sum(p[:N + 1 - k] * np.conj(a[k:]))      # mode -k
        # Re(sum) has the k-part  Re( (ck + conj(cmk)) e^{ik th} );  d/dr Re H = Re sum k h_k e^{ik th}
        h[k] = (ck + np.conj(cmk)) / k
    dH = np.polynomial.Polynomial(h * n)   # zeta H'
    P = np.polynomial.Polynomial(a)
    dP = P.deriv()

    def g(z):
        z = np.asarray(z, complex)
        return -dP(z) * np.conj(P(z)) + (2 * A / np.pi) / (z - s0) + np.polynomial.Polynomial((h * n)[1:])(z)

    return g, A, P


def rhs(a, s0):
    b = a * s0 ** np.arange(len(a))
    b[0] = 0
    c = np.diff(np.append(b, 0))
    m = np.arange(1, len(c) + 1)
    return np.sum((m - .5) * abs(c) ** 2)


e1 = e2 = 0
for t in range(200):
    N = rng.integers(1, 12)
    a = (rng.normal(size=N + 1) + 1j * rng.normal(size=N + 1)) * rng.uniform(.3, 1.2) ** np.arange(N + 1)
    s0 = np.exp(2j * np.pi * rng.random())
    g, A, P = make(a, s0)
    lhs = -(g(0) * s0).real
    e1 = max(e1, abs(lhs - rhs(a, s0)) / rhs(a, s0))
    # general point
    z0 = .8 * np.sqrt(rng.random()) * np.exp(2j * np.pi * rng.random())
    # T(w) = (e w + z0)/(1 + conj(z0) e w) with T(1) = s0
    e = (s0 - z0) / (1 - np.conj(z0) * s0)
    M = 4096
    r = 1.0
    w = r * np.exp(2j * np.pi * np.arange(M) / M)
    T = (e * w + z0) / (1 + np.conj(z0) * e * w)
    co = np.fft.fft(P(T)) / M
    b = co[:M // 2]
    # derivative of v(T(t)) at t=0 is Re( g(z0) T'(0) ), T'(0) = e (1-|z0|^2)
    lhs = -(g(z0) * e * (1 - abs(z0) ** 2)).real
    R = rhs(b, 1.0)
    e2 = max(e2, abs(lhs - R) / R)
print("max relative error of (I) at the origin          :", e1)
print("max relative error of (I) at random points zeta0 :", e2)

# (3) weak form:  int grad v . grad eta = 2 int eta |Phi'|^2 - 2 A eta(s0)
a = np.array([0, 1, .35 - .2j, .1j, .12])
s0 = np.exp(.7j)
g, A, P = make(a, s0)
dP = P.deriv()
# polar quadrature centred at s0 (the gradient has a 1/|zeta-s0| singularity there)
nr, nt = 400, 400
xg, wg = np.polynomial.legendre.leggauss(nt)
xr, wr = np.polynomial.legendre.leggauss(nr)
phi = xg * np.pi / 2
L = 2 * np.cos(phi)
S1 = S2 = 0
etas = [(lambda z: z.real, lambda z: np.ones_like(z)),
        (lambda z: z.imag ** 2 * z.real, lambda z: z.imag ** 2 + 2j * z.imag * z.real),
        (lambda z: np.exp(z.real) * np.cos(2 * z.imag), lambda z: np.exp(z.real) * (np.cos(2 * z.imag) - 2j * np.sin(2 * z.imag)))]
for eta, geta in etas:
    I1 = I2 = 0
    for k in range(nt):
        rr = L[k] * (xr + 1) / 2
        z = s0 - s0 * rr * np.exp(1j * phi[k])
        W = wg[k] * np.pi / 2 * wr * L[k] / 2 * rr
        I1 += np.sum(W * (g(z) * geta(z)).real)
        I2 += np.sum(W * eta(z) * abs(dP(z)) ** 2)
    print("weak form: lhs - rhs =", I1 - (2 * I2 - 2 * A * eta(np.array([s0]))[0]), "  (lhs = %.6f)" % I1)
