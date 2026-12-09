"""Own certification code (blind reconstruction, phase 2).

Body: rho(phi) = sum_k c_k cos(k phi), k even (radial function in the polar angle phi).
Chord function (first-pass definition): L_theta = {<x,u(theta)> = 1}, l(theta) = r(theta) + rt(theta), the clockwise and
counterclockwise distances from u(theta) to the boundary along L_theta.
Boundary point rho(phi) e^{i phi} lies on L_theta iff theta = phi + a(phi) (clockwise end) or theta = phi - a(phi)
(counterclockwise end), a = arccos(1/rho) = atan(sqrt(rho^2-1)); its distance to u(theta) is sqrt(rho^2-1).
With g = id + a and Phi = g^{-1}:  r(theta) = sqrt(rho(Phi(theta))^2 - 1),  rt(theta) = r(-theta) (rho even).
Defect: D(theta) = l(theta) - l(theta + pi/2)  (= l_K - l_{R_{pi/2}K}, using pi-periodicity of l).
"""
import re
from flint import arb, arb_series, ctx


def load_coeffs(path):
    """Return dict k -> decimal string, read either from plain 'k c_k' lines (the data files in ../data/) or from the
    '#  k c_k' header lines of a certificate log; the two formats are not mixed within one file."""
    plain, header = {}, {}
    pat_h = re.compile(r"^#\s+(\d+)\s+([-+0-9.eE]+)\s*$")
    pat_p = re.compile(r"^(\d+)\s+([-+0-9.eE]+)\s*$")
    with open(path) as f:
        for line in f:
            m = pat_h.match(line)
            if m:
                header[int(m.group(1))] = m.group(2)
                continue
            m = pat_p.match(line)
            if m:
                plain[int(m.group(1))] = m.group(2)
    if plain and header:
        raise ValueError("mixed coefficient formats in " + path)
    return plain or header


class Body:
    def __init__(self, coeff_strings):
        self.ks = sorted(coeff_strings)
        assert all(k % 2 == 0 for k in self.ks)
        self.cstr = coeff_strings
        self.refresh()

    def refresh(self):
        # decimal strings -> balls containing the exact decimal values at the current precision
        self.c = [arb(self.cstr[k]) for k in self.ks]

    # ---- rho and its Taylor coefficients ----
    def rho_taylor(self, phi, n):
        """Taylor coefficients rho^{(m)}(phi)/m!, m = 0..n-1, valid for every point of the ball phi."""
        cs = [arb(0)] * n
        sums = [arb(0) for _ in range(n)]
        for k, c in zip(self.ks, self.c):
            if k == 0:
                sums[0] += c
                continue
            co = (k * phi).cos()
            si = (k * phi).sin()
            fac = arb(1)
            kk = arb(k)
            for m in range(n):
                if m > 0:
                    fac = fac * kk / m
                q = m % 4
                t = co if q == 0 else (-si if q == 1 else (-co if q == 2 else si))
                sums[m] += c * fac * t
        return sums

    def rho(self, phi):
        return self.rho_taylor(phi, 1)[0]

    def g(self, phi):
        p = self.rho(phi)
        return phi + (p * p - 1).sqrt().atan()

    def abs_sum_kc(self, power):
        s = arb(0)
        for k, c in zip(self.ks, self.c):
            s += abs(c) * arb(k) ** power
        return s

    # ---- root of g(phi) = psi ----
    def phi_of(self, psi, guess=None, iters=80):
        """Enclosure of Phi(psi) = g^{-1}(psi), valid for every point of the ball psi.
        Uses strict monotonicity of g (certified separately): if g(lo) < psi_min and g(hi) > psi_max then the root is in [lo,hi]."""
        x = psi.mid() if guess is None else guess
        # non-rigorous Newton on the midpoint
        pm = psi.mid()
        for _ in range(iters):
            t = self.rho_taylor(x, 2)
            p, dp = t[0], t[1]
            R = (p * p - 1).sqrt()
            gx = x + R.atan()
            gp = 1 + dp / (p * R)
            dx = ((gx - pm) / gp).mid()
            x = (x - dx).mid()
            if dx == 0 or abs(dx) < arb(2) ** (-(ctx.prec + 8)):
                break
        rad = psi.rad()
        delta = arb(rad) * arb("1.25") + arb(2) ** (-(ctx.prec - 20))
        delta = arb(delta.upper())
        lo = x - delta
        hi = x + delta
        glo = self.g(lo)
        ghi = self.g(hi)
        psi_lo = arb(psi.lower())
        psi_hi = arb(psi.upper())
        ok = bool(glo < psi_lo) and bool(ghi > psi_hi)
        if not ok:
            raise RuntimeError("root bracket failed")
        return arb(x, delta), x

    # ---- Taylor series of r at psi ----
    def r_series(self, psi, n, guess=None):
        """Taylor coefficients r^{(m)}(psi)/m!, m = 0..n-1, valid for every point of the ball psi."""
        phi0, xm = self.phi_of(psi, guess)
        nn = n
        n = max(n, 3)
        old = ctx.cap
        ctx.cap = n
        rt = self.rho_taylor(phi0, n)
        P = arb_series(rt)
        R = (P * P - 1).sqrt()
        A = R.atan()
        ac = A.coeffs()
        Gc = [arb(0), 1 + ac[1]] + ac[2:]
        G = arb_series(Gc)
        T = G.reversion()
        Rt = R(T)
        out = Rt.coeffs()
        ctx.cap = old
        while len(out) < n:
            out.append(arb(0))
        return out[:nn], xm

    def D_series(self, theta, n, guesses=None):
        """Taylor coefficients of D(theta + t) = r(theta+t) + r(-theta-t) - r(theta+pi/2+t) - r(-theta-pi/2-t)."""
        hp = arb.pi() / 2
        args = [theta, -theta, theta + hp, -theta - hp]
        sgn = [1, -1, 1, -1]  # inner sign of t
        outer = [1, 1, -1, -1]
        tot = [arb(0)] * n
        parts = []
        xs = []
        for i, psi in enumerate(args):
            g0 = None if guesses is None else guesses[i]
            co, xm = self.r_series(psi, n, g0)
            xs.append(xm)
            parts.append(co)
            for m in range(n):
                term = co[m] if (sgn[i] == 1 or m % 2 == 0) else -co[m]
                tot[m] = tot[m] + outer[i] * term
        return tot, parts, xs
