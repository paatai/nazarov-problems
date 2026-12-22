"""Curated by Paata Ivanisvili

Independent numerical test of Section 4 (sanity check, not a proof).

 A. Lemma 4.4: W is evaluated from its contour integral for d nu = u^{theta-1} du on [2, oo), 1/2 < theta < 1
    (such a nu satisfies (i) and (ii) of Lemma 4.3).
      A0  two different contours give the same W, and W_tau = -W_yy (differences of W);
      A1  the two-sided estimate (4.12): | log|W(tau,y)/W(tau,y')| + sqrt(r0) Im(y-y') | <= 5 eta sqrt(r0) |y-y'|
          for complex tau in the disc |tau-tau0| <= eta V(r0)/r0 and |y|, |y'| <= 7;
      A2  (W2) for y = Y(x), y' = Y(x^flat), with eta = kappa/80 and c = kappa/6.
 B. Lemmas 4.2(b) and 4.3(iii) for several sequences M, also close to the quasi-analytic border:
      B1  V(r) L(sqrt r) / r^{3/2} >= 1;
      B2  l! (L(sqrt r)/sqrt r)^l exp(-kappa sqrt r/6) <= (2 e^{kappa/6})^l M_l   for all l.
"""
import math
import random
import mpmath as mp
import numpy as np

mp.mp.dps = 50


# ------------------------------------------------------------------ A
class Kernel:
    def __init__(self, theta):
        self.th = mp.mpf(theta)
        self.c = mp.pi / mp.sin(mp.pi * self.th)

    def _tail(self, lam):
        """int_0^2 u^{theta-1}/(u+lam) du for |lam| > 4 (geometric series)."""
        th, s, n, term = self.th, mp.mpf(0), 0, None
        x = -2 / lam
        p = mp.mpf(1)
        while True:
            term = p / (n + th)
            s += term
            if abs(term) < mp.mpf(10) ** (-mp.mp.dps - 5):
                return s * mp.power(2, th) / lam
            p *= x
            n += 1

    def dOmega(self, lam):
        return self.c * mp.power(lam, self.th - 1) - self._tail(lam)

    def Omega(self, lam):
        th = self.th
        return -mp.power(2, th) / th * mp.log(1 + lam / 2) + lam / th * self.dOmega(lam)

    def V(self, r):
        return -r ** 2 * mp.diff(self.dOmega, r)

    def saddle(self, tau, y, r0):
        """critical point of lam*tau + i sqrt(lam) y - Omega(lam) near r0 (Newton); this is r0 (1 + w_*) of the paper."""
        lam = mp.mpc(r0)
        for _ in range(60):
            f = tau + 1j * y / (2 * mp.sqrt(lam)) - self.dOmega(lam)
            df = -1j * y / (4 * mp.power(lam, mp.mpf(3) / 2)) - mp.diff(self.dOmega, lam, h=abs(lam) * mp.mpf(10) ** (-15))
            step = f / df
            lam -= step
            if abs(step) < abs(lam) * mp.mpf(10) ** (-30):
                break
        return lam

    def logW(self, tau, y, r0, V0, delta=None):
        """log W(tau,y); contour lam0 + i sigma e^{i delta sgn sigma} through the critical point lam0."""
        delta = mp.pi / 8 if delta is None else delta
        lam0 = self.saddle(tau, y, r0)
        ref = lam0 * tau + 1j * mp.sqrt(lam0) * y - self.Omega(lam0)
        h = r0 / mp.sqrt(V0)
        tot = mp.mpc(0)
        for sg in (1, -1):
            w = 1j * mp.exp(1j * delta * sg)
            for s, wt in zip(NODES, WEIGHTS):                        # Gauss-Legendre on [0, 15]
                lam = lam0 + sg * s * h * w
                tot += wt * w * mp.exp(lam * tau + 1j * mp.sqrt(lam) * y - self.Omega(lam) - ref)
        return ref + mp.log(tot * h / (2j * mp.pi))


def gauss_legendre(n, b):
    """nodes and weights on [0, b] in multiple precision (Newton from the double precision nodes)."""
    xs, ws = [], []
    for x0 in np.polynomial.legendre.leggauss(n)[0]:
        x = mp.mpf(float(x0))
        for _ in range(4):
            p0, p1 = mp.mpf(1), x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1)
            x -= p1 / dp
        xs.append((x + 1) * b / 2)
        ws.append(b / ((1 - x * x) * dp * dp))
    return xs, ws


NODES, WEIGHTS = gauss_legendre(60, mp.mpf(15))


def part_A():
    random.seed(7)
    for theta, r0, kappa in (("0.75", mp.mpf(10) ** 13, mp.mpf("0.5")), ("0.6", mp.mpf(10) ** 40, mp.mpf("0.9"))):
        K = Kernel(theta)
        V0, tau0 = K.V(r0), K.dOmega(r0)
        eta = kappa / 80
        rad = eta * V0 / r0
        print(f"A   theta={theta}, r0={mp.nstr(r0, 3)}: tau0={mp.nstr(tau0, 5)}, V0/sqrt(r0)={mp.nstr(V0 / mp.sqrt(r0), 5)},"
              f"  V0/(r0 tau0)={mp.nstr(V0 / (r0 * tau0), 5)} (<= 1),  7 sqrt(r0)/V0 = {mp.nstr(7 * mp.sqrt(r0) / V0, 3)}"
              f" (<= eta = {mp.nstr(eta, 3)})")
        # A0: other contour; PDE by differences
        y = mp.mpc("1.3", "0.4")
        a, b = K.logW(tau0, y, r0, V0), K.logW(tau0, y, r0, V0, delta=mp.pi / 12)
        ht, hy = mp.mpf(10) ** (-9) / r0, mp.mpf(10) ** (-9) / mp.sqrt(r0)
        w0 = a
        R = lambda t_, y_: mp.exp(K.logW(t_, y_, r0, V0) - w0)
        wt = (R(tau0 + ht, y) - R(tau0 - ht, y)) / (2 * ht)
        wyy = (R(tau0, y + hy) - 2 + R(tau0, y - hy)) / hy ** 2
        print(f"A0  |W(contour pi/8)/W(contour pi/12) - 1| = {mp.nstr(abs(mp.exp(a - b) - 1), 3)};"
              f"   |W_tau + W_yy|/|W_tau| = {mp.nstr(abs(wt + wyy) / abs(wt), 3)}")
        worst = mp.mpf(0)
        for _ in range(14):
            tau = tau0 + rad * random.choice([1, random.random()]) * mp.expjpi(2 * random.random())
            y1 = 7 * mp.sqrt(random.random()) * mp.expjpi(2 * random.random())
            y2 = 7 * mp.sqrt(random.random()) * mp.expjpi(2 * random.random())
            lhs = abs((K.logW(tau, y1, r0, V0) - K.logW(tau, y2, r0, V0)).real + mp.sqrt(r0) * (y1 - y2).imag)
            worst = max(worst, lhs / (mp.sqrt(r0) * abs(y1 - y2)))
        print(f"A1  max of |log|W/W'| + sqrt(r0) Im(y-y')| / (sqrt(r0)|y-y'|) = {mp.nstr(worst, 4)},  5 eta = {mp.nstr(5 * eta, 4)}")
        ratio = mp.inf
        Y = lambda x: x + 1j * kappa * (1 - mp.cos(x))
        for i in range(1, 9):
            s = mp.pi / 3 * i / 8
            for sign in (1, -1):
                x = sign * (mp.pi / 2 + s)
                xf = sign * (mp.pi / 2 - s)
                tau = tau0 + rad * mp.expjpi(2 * random.random())
                d = (K.logW(tau, Y(x), r0, V0) - K.logW(tau, Y(xf), r0, V0)).real
                ratio = min(ratio, -d / (kappa * mp.sqrt(r0) * s))
        print(f"A2  min of -log|W(Y(x))/W(Y(x^flat))| / (kappa sqrt(r0) s) = {mp.nstr(ratio, 4)}   (must be >= 1)")


# ------------------------------------------------------------------ B
def sequences(n):
    l = np.arange(1, n + 1, dtype=float)
    yield "s=1.05", l ** 1.05
    yield "s=1.2 ", l ** 1.2
    yield "s=1.5 ", l ** 1.5
    yield "s=3   ", l ** 3.0
    yield "log^2 ", l * np.log(l + math.e) ** 2                    # just outside the quasi-analytic classes
    yield "logloglog", l * np.log(l + 20) * np.log(np.log(l + 20)) ** 2
    yield "irregular", l * np.maximum.accumulate(np.where((np.log2(l) % 4) < 2, 1, l ** 0.4))


def part_B():
    n = 4_000_000
    l = np.arange(1, n + 1, dtype=float)
    lgam = np.cumsum(np.log(l))
    print("\nB   sequence   kappa   min of V(r)L(sqrt r)/r^{3/2} (>= 1)   max over l, r of log(quotient in B2)   and of its l-th part, r >= 100 (<= 0)")
    for name, lam in sequences(n):
        assert np.all(np.diff(lam / l) >= -1e-12)
        lam = np.minimum(lam, lam[0] * l ** 1.5)                     # normalization (4.8)
        lam = np.maximum.accumulate(lam)
        logM = np.cumsum(np.log(lam))
        clam = np.log(lam)
        for kappa in (0.9, 0.1):
            # omega at the breakpoints lam_k: k log lam_k - log M_k; between them it is k log mu - log M_k
            om_bp = l * clam - logM

            def L(sig):
                v = kappa * np.asarray(sig) / 6
                k = np.searchsorted(om_bp, v, side="right")          # number of l with omega(lam_l) <= v
                k = np.clip(k, 1, n - 1)
                return np.exp((v + logM[k - 1]) / k)                 # k log mu - log M_k = v

            sig_max = 6 * om_bp[-1] / kappa / 40
            worst1, worst2, worst3 = np.inf, -np.inf, -np.inf
            for r in np.exp(np.linspace(math.log(2), 2 * math.log(sig_max) - 1, 40)):
                u = np.exp(np.linspace(math.log(2.0), math.log(max(r * 1e4, 1e4)), 60001))
                um = np.minimum(u, 2 * sig_max ** 2)                 # beyond the table: density bounded below by the last L
                dens = np.where(u <= 2 * sig_max ** 2, 9 * np.sqrt(u) / L(np.sqrt(um / 2)), 0.0)
                f = (r / (r + u)) ** 2 * dens * u
                V = np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(np.log(u)))   # a lower bound for V(r) up to quadrature error
                Lr = float(L(math.sqrt(r)))
                worst1 = min(worst1, V * Lr / r ** 1.5)
                q = lgam + l * math.log(Lr / math.sqrt(r)) - kappa * math.sqrt(r) / 6 - l * (math.log(2) + kappa / 6) - logM
                worst2 = max(worst2, float(q.max()))
                if r >= 100:
                    worst3 = max(worst3, float((q / l).max()))
            print(f"    {name:10s} {kappa:5.2f} {worst1:22.3f} {worst2:42.4f} {worst3:30.4f}")


if __name__ == "__main__":
    part_A()
    part_B()
