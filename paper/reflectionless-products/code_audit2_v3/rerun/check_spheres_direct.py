#!/usr/bin/env python3
"""Hostile audit C: independent checks of the sphere field (constructor_C §1-§3).
Paper numbering (version 3): Lemmas of Section 9 and Theorem N (Psi = Sigma_lam).  Evidence only.

phi(u) is computed by direct angular quadrature only (no hypergeometric closed forms):
  d=2 : phi(u) = int_0^{2pi} (u-cos th)/(1+u^2-2u cos th)^{(s+1)/2} dth
  d>=3: phi(u) = |S^{d-2}| int_{-1}^{1} (u-t)(1-t^2)^{(d-3)/2}/(1+u^2-2ut)^{(s+1)/2} dt
  phi(1) = PV = (1/2) int |e1-y|^{1-s} dsigma(y)   (absolutely convergent radial part)
Checks:
 (A) signs of phi, phi'(0) = -beta*omega/d, D(rho) = rho^s phi(rho) + phi(1/rho) > 0 (incl. rho near 1),
     symmetric limit phi(u)+phi(1/u) -> 2 phi(1) (Lemma 4.1(c)) and its rate.
 (B) Psi_lam(kappa) by direct summation (direct quadrature for |j|<=J, exact leading-order geometric tails),
     Psi_lam(kappa_H) > 0, root kappa*(lam) vs constructor table, monotonicity in kappa on a grid.
"""
import mpmath as mp

mp.mp.dps = 25


def omega(n):
    return 2 * mp.pi ** (mp.mpf(n) / 2) / mp.gamma(mp.mpf(n) / 2)


class Sphere:
    def __init__(self, d, s):
        self.d, self.s = d, mp.mpf(s)
        self.beta = self.s - d + 1
        self.om = omega(d)
        self.om1 = omega(d - 1)
        self.kH = (self.s + 2 - 2 * d) / 2
        self._cache = {}

    def phi(self, u):
        u = mp.mpf(u)
        key = mp.nstr(u, 22)
        if key in self._cache:
            return self._cache[key]
        d, s = self.d, self.s
        # cancellation-free forms: d=2 with S=sin(th/2): u-cos th = (u-1)+2S^2, |ue1-y|^2=(u-1)^2+4uS^2;
        # d>=3 with v=1-t in (0,2): u-t=(u-1)+v, |ue1-y|^2=(u-1)^2+2uv, 1-t^2=v(2-v)
        # u=1: power substitution removes the algebraic endpoint singularity; u!=1: decade breakpoints
        # around the near-singular scale (delta for theta, delta^2 for v)
        if u == 1:
            if d == 2:
                p = 2 - s                      # th = x^{1/p}: th^{1-s} dth = dx/p
                f = lambda x: (lambda th: (2 * mp.sin(th / 2) / th) ** (1 - s) / 2 / p)(x ** (1 / p))
                val = 2 * mp.quad(f, [0, mp.pi ** p])
            else:
                w = (mp.mpf(d) - 3) / 2
                a = (1 - s) / 2
                p = 1 + a + w                  # v = x^{1/p}: v^{a+w} dv = dx/p, a+w=(d-2-s)/2 in (-1,-1/2)
                f = lambda x: (lambda v: 2 ** a * max(2 - v, mp.mpf(0)) ** w / 2 / p)(x ** (1 / p))
                val = self.om1 * mp.quad(f, [0, 2 ** p])
        else:
            delta = abs(u - 1)
            def decades(scale, top):
                pts, x = [mp.mpf(0)], scale / 10
                while x < top:
                    pts.append(x)
                    x *= 10
                return pts + [top]
            if d == 2:
                f = lambda th: ((u - 1) + 2 * mp.sin(th / 2) ** 2) / ((u - 1) ** 2 + 4 * u * mp.sin(th / 2) ** 2) ** ((s + 1) / 2)
                val = 2 * mp.quad(f, decades(delta, mp.pi))
            else:
                w = (mp.mpf(d) - 3) / 2
                f = lambda v: ((u - 1) + v) * (v * (2 - v)) ** w / ((u - 1) ** 2 + 2 * u * v) ** ((s + 1) / 2)
                val = self.om1 * mp.quad(f, decades(delta ** 2, mp.mpf(2)))
        self._cache[key] = val
        return val

    def D(self, rho):
        return rho ** self.s * self.phi(rho) + self.phi(1 / rho)

    def Psi(self, lam, kap, J=None):
        lam, kap = mp.mpf(lam), mp.mpf(kap)
        b, d = self.beta, self.d
        if J is None:
            # lam^J ~ 1e6: tail asymptotics accurate to O(1e-12), and phi(lam^-J) free of cancellation
            J = int(mp.ceil(6 / mp.log10(lam)))
        tot = self.phi(1)
        for j in range(1, J + 1):
            tot += lam ** (j * (kap - b)) * self.phi(lam ** (-j)) + lam ** (-j * (kap - b)) * self.phi(lam ** j)
        # tails: phi(u) = -(beta*om/d) u (1+O(u^2)) as u->0 ; u^s phi(u) = om (1+O(u^-2)) as u->inf
        q1 = lam ** (kap - b - 1)
        tot += -(b * self.om / d) * q1 ** (J + 1) / (1 - q1)
        q2 = lam ** (-(kap + d - 1))
        tot += self.om * q2 ** (J + 1) / (1 - q2)
        return tot


def part_A(S):
    d, s = S.d, S.s
    out = []
    # signs
    us_in = [mp.mpf(x) for x in ['0.01', '0.2', '0.5', '0.9', '0.99', '0.999']]
    us_out = [mp.mpf(x) for x in ['1.001', '1.01', '1.1', '2', '10', '100']]
    sin = all(S.phi(u) < 0 for u in us_in)
    sout = all(S.phi(u) > 0 for u in us_out)
    # phi'(0)
    h = mp.mpf('1e-6')
    d0 = S.phi(h) / h
    # D(rho)
    rhos = [mp.mpf(x) for x in ['1.0001', '1.001', '1.01', '1.1', '1.5', '2', '3', '5', '20', '1000']]
    Ds = [S.D(r) for r in rhos]
    # symmetric limit
    sym = []
    for dl in ['1e-2', '1e-3', '1e-4']:
        u = 1 - mp.mpf(dl)
        sym.append((S.phi(u) + S.phi(1 / u) - 2 * S.phi(1)) / mp.mpf(dl) ** (1 - S.beta))
    closed = S.om1 * mp.mpf(2) ** (-1 - S.beta) * mp.beta((1 - S.beta) / 2, (mp.mpf(d) - 1) / 2)
    out.append(f"d={d} s={mp.nstr(s,3)} beta={mp.nstr(S.beta,3)}: phi<0 on (0,1) grid: {sin}; phi>0 on (1,inf) grid: {sout}; "
               f"phi(h)/h={mp.nstr(d0,10)} vs -beta*om/d={mp.nstr(-S.beta*S.om/d,10)}; phi(1)={mp.nstr(S.phi(1),15)} "
               f"vs closed form (Lemma 1.2) {mp.nstr(closed,15)}")
    out.append("   D(rho)/omega at rho=" + ", ".join(f"{mp.nstr(r,5)}:{mp.nstr(x/S.om,8)}" for r, x in zip(rhos, Ds))
               + f"; 2phi(1)/omega={mp.nstr(2*S.phi(1)/S.om,8)}; min D>0: {min(Ds) > 0}")
    out.append("   [phi(u)+phi(1/u)-2phi(1)]/delta^(1-beta) at delta=1e-2,1e-3,1e-4: " + ", ".join(mp.nstr(x, 6) for x in sym))
    return out


def find_root(S, lam, a, b):
    fa, fb = S.Psi(lam, a), S.Psi(lam, b)
    assert fa > 0 > fb, (fa, fb)
    for _ in range(80):
        m = (a + b) / 2
        fm = S.Psi(lam, m)
        if fm > 0:
            a = m
        else:
            b = m
        if b - a < mp.mpf('1e-14'):
            break
    return (a + b) / 2


def part_B(S, lams, table):
    out = []
    d, s, b = S.d, S.s, S.beta
    for lam, kstar_C in zip(lams, table):
        psiH = S.Psi(lam, S.kH)
        grid = [S.kH + (1 + b - S.kH) * mp.mpf(i) / 12 for i in range(1, 12)]
        vals = [S.Psi(lam, k) for k in grid]
        mono = all(vals[i] > vals[i + 1] for i in range(len(vals) - 1))
        ks = find_root(S, lam, mp.mpf(1), 1 + b - mp.mpf('1e-6'))
        out.append(f"d={d} s={mp.nstr(s,3)} lam={lam}: Psi(kappa_H)={mp.nstr(psiH,10)}; decreasing on 11-pt grid: {mono}; "
                   f"kappa*={mp.nstr(ks,12)} vs constructor {kstar_C}; diff={mp.nstr(ks-mp.mpf(kstar_C),3)}; "
                   f"in (1,1+beta): {1 < ks < 1 + b}; Psi(1)={mp.nstr(S.Psi(lam,1),10)}")
    return out


if __name__ == "__main__":
    lines = ["# sphere_direct.py (hostile audit C), mp.dps=25, direct angular quadrature only"]
    for (d, s) in [(2, '1.2'), (2, '1.5'), (2, '1.8'), (3, '2.5'), (3, '2.9'), (4, '3.5'), (5, '4.3')]:
        S = Sphere(d, s)
        lines += part_A(S)
    lines.append("## (B) root kappa* by direct summation")
    tab = {(2, '1.5'): (['2', '10'], ['1.12883239851778', '1.34729310621853']),
           (3, '2.5'): (['2', '4'], ['1.22376347013058', '1.34766861477333']),
           (3, '2.9'): (['1.5'], ['1.64247718852005']),
           (2, '1.2'): (['1.1'], ['1.00113599781939'])}
    for (d, s), (lams, ks) in tab.items():
        S = Sphere(d, s)
        lines += part_B(S, lams, ks)
    print("\n".join(lines))
