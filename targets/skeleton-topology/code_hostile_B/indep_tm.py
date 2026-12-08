"""Independent enclosures for g (hostile audit B). Written without using ballg.py.

Method (different from the constructor's phi-form with Cauchy tail):
  * D_j = g^{(j)}/j! has coefficients c_k * binom(k, j), formed exactly from the doubles c_k and integer binomials.
  * On a disk D(c, rho): g^{(i)}(c+h)/i! = sum_{j <= J-i} binom(i+j, i) t_{i+j} h^j + R_i, t_j = D_j(c) (point balls),
    with the Lagrange/Taylor remainder |R_i| <= Pabs^{(J+1)}(|c|+rho) rho^{J+1-i} / (i! (J+1-i)!),
    where Pabs(x) = sum |c_k| x^k (all derivatives of Pabs are increasing on [0, inf)).
  * G(c+h) = G(c) + w_av h - conj(h), w_av an average of w = L' over [c, c+h], so
    |G(c+h) - G(c)| <= (W + 1) rho with W = sup |w| on the disk, W from the ball enclosures of g, g', g''.
All ball arithmetic is Arb (python-flint); comparisons of balls are 'certainly true' comparisons."""
import math
from flint import arb, acb, acb_poly, arb_poly, ctx

ctx.prec = 192
J = 12
JMAX = 24

COEF = [float(x) for x in open('g125_coeffs.txt').read().split()]
K = len(COEF)
D = [acb_poly([acb(arb(COEF[k]) * math.comb(k, j)) for k in range(j, K)]) for j in range(JMAX + 1)]
PABS = arb_poly([arb(abs(c)) for c in COEF])
PABS_DER = [PABS]
for _ in range(JMAX + 1):
    PABS_DER.append(PABS_DER[-1].derivative())          # PABS_DER[m] = Pabs^{(m)}


def disk_ball(r):
    """complex ball (square) containing the closed disk |h| <= r."""
    return acb(arb(0, r), arb(0, r))


class TM:
    """Taylor-model enclosures on the closed disk D(c, rho); c an exact complex double, rho an exact double."""

    def __init__(self, c, rho, J=J):
        self.c = complex(c)
        cz = acb(self.c)
        self.rho = arb(rho)
        r = self.rho
        t = [D[j](cz) for j in range(J + 1)]
        self.t = t
        M = PABS_DER[J + 1](abs(cz) + r).upper()
        enc = []
        self.rad = []
        for i in range(3):
            s = arb(0)
            for j in range(1, J - i + 1):
                s += math.comb(i + j, i) * abs(t[i + j]).upper() * r ** j
            rem = M * r ** (J + 1 - i) / (math.factorial(i) * math.factorial(J + 1 - i))
            rad = (s + rem).upper()
            self.rad.append(rad)                    # |g^{(i)}(c+h)/i! - t_i| <= rad on the disk
            enc.append(t[i] + disk_ball(rad))
        self.g0, self.g1, g2h = enc
        self.g2 = 2 * g2h
        # Arb's abs() of a wide box loses the lower bound, so use the disk form |g| >= |t0| - rad0
        self.gmin = (abs(t[0]) - self.rad[0]).lower()
        self.g1max = (abs(t[1]) + self.rad[1]).upper()
        self.gfree = self.gmin > 0                  # g != 0 on the disk
        self.Gc = t[1] / t[0] - cz.conjugate()      # G at the centre (t0 != 0 assumed when used)

    def W(self):
        w = self.g2 / self.g0 - (self.g1 / self.g0) ** 2
        return w

    def G_rad(self):
        """radius r with G(disk) in B(G(c), r); requires g != 0 on the disk."""
        return ((abs(self.W()).upper() + 1) * self.rho).upper()

    def H_ball(self):
        """H = g' - conj(z) g on the disk (plain enclosure)."""
        cz = acb(self.c)
        zb = cz + disk_ball(self.rho.upper())
        return self.g1 - zb.conjugate() * self.g0


NL = 16


class LS:
    """Taylor series of L = g'/g at c (exact ball recurrence), with the Cauchy bound |l_j| <= M_L R^{-j},
    M_L = sup_{|h| <= R} |g'| / inf_{|h| <= R} |g| from the Lagrange model TM(c, R).  Valid on D(c, rho), rho < R."""

    def __init__(self, c, R=0.05, JR=22):
        self.c = complex(c)
        cz = acb(self.c)
        self.R = arb(R)
        TMR = TM(c, R, JR)
        self.ok = TMR.gfree
        if not self.ok:
            return
        self.ML = (TMR.g1max / TMR.gmin).upper()
        t = TMR.t[:NL + 2]                       # t_j = g^{(j)}(c)/j!, j = 0..NL+1
        u = [(j + 1) * t[j + 1] for j in range(NL + 1)]
        l = []
        for j in range(NL + 1):
            s = u[j]
            for i in range(1, j + 1):
                s -= t[i] * l[j - i]
            l.append(s / t[0])
        self.l = l
        self.G0 = l[0] - cz.conjugate()
        self.w0 = l[1]

    def _x(self, rho):
        x = (arb(rho) / self.R).upper()
        assert x < 0.5
        return x

    def G_rad(self, rho):
        """G(D(c, rho)) in B(G(c), rad)."""
        x = self._x(rho); r = arb(rho)
        s = sum((abs(self.l[j]).upper() * r ** j for j in range(1, NL + 1)), arb(0))
        tail = self.ML * x ** (NL + 1) / (1 - x)
        return (s + tail + r).upper()

    def w_rad(self, rho):
        """w(D(c, rho)) in B(w(c), rad), w(c+h) = sum_j (j+1) l_{j+1} h^j."""
        x = self._x(rho); r = arb(rho)
        s = sum(((j + 1) * abs(self.l[j + 1]).upper() * r ** j for j in range(1, NL)), arb(0))
        N = NL
        tail = self.ML / self.R * ((N + 1) * x ** N * (1 - x) + x ** (N + 1)) / (1 - x) ** 2
        return (s + tail).upper()
