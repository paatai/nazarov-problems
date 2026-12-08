"""Rigorous ball-arithmetic enclosures (python-flint / Arb) for the explicit real polynomial
g(z) = sum_{k<K} c_k z^k, c_k the IEEE doubles stored in g125_coeffs.txt (exact dyadic rationals).

For a disk Q = D(c, rho) (c an exact dyadic point, rho > 0):
  t_j = g^{(j)}(c)/j!  (Arb balls),  lam = t_1/t_0 = L(c),
  phi(h) = e^{-lam h} g(c+h) = sum_j phi_j h^j,  phi_j = sum_{i<=j} t_i (-lam)^{j-i}/(j-i)!   (phi_1 = 0),
  remainder: |phi_j| <= Mphi R^{-j} with Mphi = e^{|lam| R} * Pabs(|c| + R)  (Cauchy on |h| = R; Pabs(t) = sum|c_k| t^k).
Then on Q:  phi in B(phi_0, e0),  phi' in B(0, e1),  phi'' in B(2 phi_2, e2), and
  G = L - conj(z) = conj(grad U)  lies in  B(G(c), e1/m0 + rho),   m0 = |phi_0| - e0 > 0  (then g != 0 on Q),
  w = L' = (phi'' phi - phi'^2)/phi^2  lies in  B(w(c), ew),  ew = (e2 |phi_0| + 2|phi_2| e0)/(|phi_0| m0) + (e1/m0)^2,
since L(c+h) = lam + phi'(h)/phi(h) and w(c) = 2 phi_2/phi_0.  Near zeros of g the plain form is used:
  g in B(t_0, eg0), g' in B(t_1, eg1), g'' in B(2 t_2, eg2) with eg_i = sum_{j>=1} (i+j)!/(j! i!)... (see plain()).
All bounds are upper bounds computed in Arb (outward rounding)."""
import math
import flint
from flint import arb, acb, acb_poly, arb_poly

flint.ctx.prec = 128
J = 12          # Taylor order
RC = 1.0        # Cauchy radius for the remainder

_coef = None
DN = None       # DN[j] = g^{(j)}/j! as acb_poly
PABS = None


def load(path):
    global _coef, DN, PABS
    with open(path) as fh:
        _coef = [float(x) for x in fh.read().split()]
    P = acb_poly([acb(x) for x in _coef])
    DN = [P]
    d = P
    for j in range(1, J + 3):
        d = d.derivative()
        DN.append(d * (acb(1) / acb(math.factorial(j))))
    PABS = arb_poly([arb(abs(x)) for x in _coef])
    return _coef


def up(x):
    """exact upper bound of an arb ball."""
    return x.upper()


def absup(z):
    return up(abs(z))


def taylor(c):
    cz = acb(c)
    return [DN[j](cz) for j in range(J + 3)]


def tail_sums(x, J0, kind):
    """upper bounds for sum_{j>J0} x^j (kind 0), sum_{j>J0} j x^{j-1} (1), sum_{j>J0} j(j-1) x^{j-2} (2); 0<x<1."""
    s = arb(0)
    xa = arb(x)
    # explicit closed forms
    if kind == 0:
        s = xa ** (J0 + 1) / (1 - xa)
    elif kind == 1:
        s = ((J0 + 1) * xa ** J0 * (1 - xa) + xa ** (J0 + 1)) / (1 - xa) ** 2
    else:
        # d/dx of kind 1 expression
        n = J0 + 1
        # sum_{j>=n} j(j-1)x^{j-2} = second derivative of x^n/(1-x)
        s = (n * (n - 1) * xa ** (n - 2) * (1 - xa) ** 2 + 2 * n * xa ** (n - 1) * (1 - xa) + 2 * xa ** n) / (1 - xa) ** 3
    return up(s)


class PhiBox:
    """phi-form enclosures on the disk D(c, rho)."""

    def __init__(self, c, rho):
        self.c = complex(c)
        cz = acb(self.c)
        rho = arb(rho)
        t = taylor(self.c)
        self.t = t
        lam = t[1] / t[0]
        self.lam = lam
        E = [acb(1)]
        for k in range(1, J + 1):
            E.append(E[-1] * (-lam) / k)
        phi = []
        for j in range(J + 1):
            s = acb(0)
            for i in range(j + 1):
                s += t[i] * E[j - i]
            phi.append(s)
        self.phi = phi
        R = arb(RC)
        Mphi = up((abs(lam) * R).exp() * PABS(abs(cz) + R))
        x = up(rho / R)
        if x.mid() >= 0.5:
            raise ValueError("rho too large")
        r0 = Mphi * tail_sums(x, J, 0)
        r1 = Mphi / R * tail_sums(x, J, 1)
        r2 = Mphi / (R * R) * tail_sums(x, J, 2)
        e0 = arb(0); e1 = arb(0); e2 = arb(0)
        for j in range(1, J + 1):
            a = absup(phi[j])
            e0 += a * rho ** j
            e1 += j * a * rho ** (j - 1)
            if j >= 3:
                e2 += j * (j - 1) * a * rho ** (j - 2)
        self.e0 = up(e0 + r0)
        self.e1 = up(e1 + r1)
        self.e2 = up(e2 + r2)
        a0 = abs(phi[0])
        self.m0 = a0 - self.e0          # lower bound for |phi| on Q is m0.lower()
        self.G0 = lam - acb(self.c).conjugate()
        self.rho = rho
        self.ok = self.m0.lower() > 0

    def zero_free(self):
        return self.ok

    def G_ball(self):
        """(G(c) ball, radius bound) with G(Q) in B(G(c), rad)."""
        if not self.ok:
            return None
        m0 = arb(self.m0.lower())
        rad = up(self.e1 / m0 + self.rho)
        return self.G0, rad

    def w_ball(self):
        if not self.ok:
            return None
        m0 = arb(self.m0.lower())
        a0 = absup(self.phi[0])
        a0l = arb(abs(self.phi[0]).lower())
        a2 = absup(self.phi[2])
        ew = up((self.e2 * a0 + 2 * a2 * self.e0) / (a0l * m0) + (self.e1 / m0) ** 2)
        wc = 2 * self.phi[2] / self.phi[0]
        return wc, ew


class PlainBox:
    """plain Taylor enclosures of g, g', g'' on D(c, rho) (used near zeros of g)."""

    def __init__(self, c, rho):
        self.c = complex(c)
        cz = acb(self.c)
        rho = arb(rho)
        t = taylor(self.c)
        self.t = t
        R = arb(RC)
        M = up(PABS(abs(cz) + R))
        x = up(rho / R)
        # g^{(i)}(c+h)/i! = sum_j C(i+j, i) t_{i+j} h^j ; tail j > J - i bounded via Cauchy
        self.e = []
        for i in range(3):
            s = arb(0)
            for j in range(1, J + 1 - i):
                s += math.comb(i + j, i) * absup(t[i + j]) * rho ** j
            # tail: |t_{i+j}| <= M R^{-(i+j)}; C(i+j,i) <= (i+j)^i
            tail = arb(0)
            jj = J + 1 - i
            # crude: sum_{j>=jj} (i+j)^i x^j / R^i  <= for i<=2 use kind sums
            if i == 0:
                tail = tail_sums(x, jj - 1, 0)
            elif i == 1:
                tail = tail_sums(x, jj - 1, 1) * x + tail_sums(x, jj - 1, 0)   # (j+1) x^j
            else:
                tail = (tail_sums(x, jj - 1, 2) * x * x + 4 * tail_sums(x, jj - 1, 1) * x
                        + 2 * tail_sums(x, jj - 1, 0))                         # (j+2)(j+1)/2*2.. bound by (j^2+3j+2)
            self.e.append(up(s + M / R ** i * tail))
        self.rho = rho

    def H_excl(self):
        """True if H = g' - conj(z) g has no zero on Q."""
        cz = acb(self.c)
        t = self.t
        H0 = t[1] - cz.conjugate() * t[0]
        # |H(z) - H(c)| <= |g'(z)-g'(c)| + |conj(z)| |g(z)-g(c)| + |conj(z)-conj(c)| |g(c)|
        rad = self.e[1] + (absup(cz) + self.rho) * self.e[0] + self.rho * absup(t[0])
        return abs(H0).lower() > up(rad)

    def g_excl(self):
        return abs(self.t[0]).lower() > self.e[0]

    def gprime_ball(self):
        return self.t[1], self.e[1]
