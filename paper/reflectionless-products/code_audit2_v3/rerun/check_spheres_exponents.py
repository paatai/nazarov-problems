#!/usr/bin/env python3
"""Constructor C: self-similar concentric spheres mu_{lam,kappa} = sum_j lam^{j kappa} sigma_{lam^j} in R^d.
Paper numbering (version 3): Theorems N and P, Section 9 (Psi = Sigma_lam, kappa* of Theorem N).  Evidence only.

Notation (constructor_C.md): d>=2, s in (d-1,d), beta = s-d+1, omega = |S^{d-1}|.
phi(u) = radial component of the s-Riesz field of the unit sphere measure sigma_1 at a point of modulus u
(principal value at u=1).  Psi_lam(kappa) = sum_j lam^{j(kappa-beta)} phi(lam^{-j}) is the radial field of
mu_{lam,kappa} at |x|=1.  kappa_H = (s+2-2d)/2.

Checks:
 (1) closed forms of phi (hypergeometric) against direct quadrature;
 (2) phi(1) = omega_{d-1} 2^{-1-beta} B((1-beta)/2,(d-1)/2) against a truncated principal value;
 (3) phi'(0) = -beta*omega/d; the elementary bound |phi(u)| <= omega*s*u*(1-u)^{-s-1};
 (4) Kelvin identity rho^s phi(rho) = g(1/rho) - phi(1/rho)/rho and D(rho) = rho^s phi(rho)+phi(1/rho) > 0;
 (5) Psi_lam is decreasing, Psi_lam(kappa_H) > 0, root kappa*(lam) and its location.
"""
import mpmath as mp

mp.mp.dps = 30


def omega(n):  # |S^{n-1}|, surface area of the unit sphere in R^n
    return 2 * mp.pi ** (mp.mpf(n) / 2) / mp.gamma(mp.mpf(n) / 2)


class Sph:
    def __init__(self, d, s):
        self.d = d
        self.s = mp.mpf(s)
        self.beta = self.s - d + 1
        self.om = omega(d)
        self.om1 = omega(d - 1) if d >= 2 else None  # |S^{d-2}| (=2 for d=2)
        b = self.beta
        # g(r) = int |r e1 - y|^{1-s} dsigma(y) = om * 2F1((s-1)/2, beta/2; d/2; r^2), r<1
        self.ga, self.gb, self.gc = (self.s - 1) / 2, b / 2, mp.mpf(d) / 2
        # phi(u) = -(beta*om/d) u 2F1((s+1)/2, 1+beta/2; 1+d/2; u^2), u<1
        self.pa, self.pb, self.pc = (self.s + 1) / 2, 1 + b / 2, 1 + mp.mpf(d) / 2
        self.phi1 = self.om1 * mp.power(2, -1 - b) * mp.beta((1 - b) / 2, mp.mpf(d - 1) / 2)
        self.kH = (self.s + 2 - 2 * d) / 2
        self.kD = (self.s + 1 - 2 * d) / 2

    def g_in(self, r):
        return self.om * mp.hyp2f1(self.ga, self.gb, self.gc, r * r)

    def phi_in(self, u):
        return -(self.beta * self.om / self.d) * u * mp.hyp2f1(self.pa, self.pb, self.pc, u * u)

    def phi_out(self, u):
        z = 1 / (u * u)
        return self.om * u ** (-self.s) * (mp.hyp2f1(self.ga, self.gb, self.gc, z)
                                           + (self.beta / self.d) * z * mp.hyp2f1(self.pa, self.pb, self.pc, z))

    def phi(self, u):
        if u < 1:
            return self.phi_in(u)
        if u > 1:
            return self.phi_out(u)
        return self.phi1

    # ---- independent direct quadrature (angular integral) ----
    def phi_quad(self, u):
        d, s = self.d, self.s
        if d == 2:
            f = lambda th: (u - mp.cos(th)) / (1 + u * u - 2 * u * mp.cos(th)) ** ((s + 1) / 2)
            return 2 * mp.quad(f, [0, mp.pi / 8, mp.pi / 2, mp.pi])
        w = (mp.mpf(d) - 3) / 2
        f = lambda t: (u - t) * (1 - t * t) ** w / (1 + u * u - 2 * u * t) ** ((s + 1) / 2)
        return self.om1 * mp.quad(f, [-1, 0, mp.mpf('0.9'), 1])

    def g_quad(self, r):
        d, s = self.d, self.s
        if d == 2:
            f = lambda th: (1 + r * r - 2 * r * mp.cos(th)) ** ((1 - s) / 2)
            return 2 * mp.quad(f, [0, mp.pi / 8, mp.pi / 2, mp.pi])
        w = (mp.mpf(d) - 3) / 2
        f = lambda t: (1 + r * r - 2 * r * t) ** ((1 - s) / 2) * (1 - t * t) ** w
        return self.om1 * mp.quad(f, [-1, 0, mp.mpf('0.9'), 1])

    def phi1_pv(self, eps):
        """truncated self-field (radial part) at e1 of sigma_1, |x-y|>eps; -> phi1 as eps->0."""
        d, s = self.d, self.s
        # |e1-y|^2 = 2-2t ; |e1-y|>eps <=> t < 1-eps^2/2
        tmax = 1 - eps * eps / 2
        if d == 2:
            thmin = mp.acos(tmax)
            f = lambda th: (2 - 2 * mp.cos(th)) ** ((1 - s) / 2) / 2
            return 2 * mp.quad(f, [thmin, mp.pi])
        w = (mp.mpf(d) - 3) / 2
        f = lambda t: (2 - 2 * t) ** ((1 - s) / 2) * (1 - t * t) ** w / 2
        return self.om1 * mp.quad(f, [-1, 0, tmax])

    # ---- the self-similar sum ----
    def Psi(self, lam, kap, J=None):
        lam, kap = mp.mpf(lam), mp.mpf(kap)
        b, s, d = self.beta, self.s, self.d
        if J is None:
            # choose J with lam^{-2J} tiny for the series tails
            J = int(mp.ceil(18 / mp.log10(lam))) + 2
            J = max(J, 6)
        tot = self.phi1
        for j in range(1, J + 1):
            tot += lam ** (j * (kap - b)) * self.phi_in(lam ** (-j)) + lam ** (-j * (kap - b)) * self.phi_out(lam ** j)
        # tails j>J via series: phi_in(u) = -(b om/d) sum_n c_n u^{2n+1}
        tail = mp.mpf(0)
        cn = mp.mpf(1)
        for n in range(0, 60):
            q = lam ** (kap - b - 2 * n - 1)
            tail += -(b * self.om / d) * cn * q ** (J + 1) / (1 - q)
            cn *= (self.pa + n) * (self.pb + n) / ((self.pc + n) * (n + 1))
        # phi_out(rho) = om * sum_n e_n rho^{-s-2n}, e_n = a_n + (b/d) p_{n-1}
        an = mp.mpf(1)
        pn_prev = mp.mpf(0)
        pn = mp.mpf(1)
        for n in range(0, 60):
            en = an + (b / d) * pn_prev
            q = lam ** (-(kap - b) - s - 2 * n)
            tail += self.om * en * q ** (J + 1) / (1 - q)
            an *= (self.ga + n) * (self.gb + n) / ((self.gc + n) * (n + 1))
            pn_prev = pn
            pn *= (self.pa + n) * (self.pb + n) / ((self.pc + n) * (n + 1))
        return tot + tail

    def Psi_direct(self, lam, kap, J):
        """plain truncated sum, no tails (for convergence check)."""
        lam, kap = mp.mpf(lam), mp.mpf(kap)
        b = self.beta
        tot = self.phi1
        for j in range(1, J + 1):
            tot += lam ** (j * (kap - b)) * self.phi_in(lam ** (-j)) + lam ** (-j * (kap - b)) * self.phi_out(lam ** j)
        return tot

    def root(self, lam):
        a = self.kH
        bnd = 1 + self.beta
        lo, hi = a, bnd - mp.mpf('1e-12')
        flo = self.Psi(lam, lo)
        assert flo > 0
        # find hi with Psi<0
        x = bnd - mp.mpf('0.5') * (bnd - a)
        while self.Psi(lam, x) > 0:
            x = bnd - (bnd - x) / 4
        hi = x
        return mp.findroot(lambda k: self.Psi(lam, k), (lo + (hi - lo) / 2, hi), solver='anderson', tol=1e-25)


def main():
    out = []
    P = lambda *a: out.append(' '.join(str(x) for x in a))
    P('# spheres.py output (mp.dps=30)')
    cases = [(2, 1.2), (2, 1.5), (2, 1.8), (3, 2.3), (3, 2.5), (3, 2.9), (4, 3.5)]
    P('## (1)-(3): closed forms vs quadrature')
    for d, s in cases:
        S = Sph(d, s)
        errs = []
        for u in ['0.1', '0.5', '0.8', '0.95', '1.05', '1.3', '2', '7']:
            u = mp.mpf(u)
            errs.append(abs(S.phi(u) - S.phi_quad(u)) / abs(S.phi_quad(u)))
        gerr = max(abs(S.g_in(mp.mpf(r)) - S.g_quad(mp.mpf(r))) for r in ['0.2', '0.6', '0.9'])
        pv = [S.phi1_pv(mp.mpf(e)) for e in ['1e-2', '1e-4', '1e-6']]
        h = mp.mpf('1e-8')
        dphi0 = S.phi_in(h) / h
        bnd_ok = all(abs(S.phi_in(mp.mpf(u))) <= S.om * S.s * mp.mpf(u) * (1 - mp.mpf(u)) ** (-S.s - 1)
                     for u in ['0.01', '0.2', '0.5', '0.9', '0.99'])
        P(f'd={d} s={s} beta={mp.nstr(S.beta,4)}: max rel err phi(hyp) vs quad = {mp.nstr(max(errs),3)};'
          f' g err = {mp.nstr(gerr,3)}; phi(1) = {mp.nstr(S.phi1,15)};'
          f' PV truncations eps=1e-2,1e-4,1e-6: {[mp.nstr(p,12) for p in pv]};'
          f" phi'(0) num = {mp.nstr(dphi0,12)} vs -beta*om/d = {mp.nstr(-S.beta*S.om/d,12)}; elementary bound ok: {bnd_ok}")
    P('## (4): Kelvin identity and D(rho) = rho^s phi(rho) + phi(1/rho) > 0')
    for d, s in cases:
        S = Sph(d, s)
        kel = max(abs(mp.mpf(rho) ** S.s * S.phi_out(mp.mpf(rho)) - (S.g_in(1 / mp.mpf(rho)) - S.phi_in(1 / mp.mpf(rho)) / mp.mpf(rho)))
                  for rho in ['1.01', '1.5', '3', '20'])
        Dmin = None
        for k in range(1, 400):
            rho = 1 + mp.mpf(k) ** 2 / 400  # 1.0025 .. ~400
            D = rho ** S.s * S.phi_out(rho) + S.phi_in(1 / rho)
            if Dmin is None or D < Dmin[0]:
                Dmin = (D, rho)
        P(f'd={d} s={s}: Kelvin identity error {mp.nstr(kel,3)}; min D on grid rho in (1,400]: {mp.nstr(Dmin[0],10)} at rho={mp.nstr(Dmin[1],6)};'
          f' D(1+)=2phi(1)={mp.nstr(2*S.phi1,10)}, D(inf)=omega={mp.nstr(S.om,10)}')
    P('## (5): Psi_lam(kappa): tails, monotonicity, Psi(kappa_H)>0, root kappa*')
    for d, s in cases:
        S = Sph(d, s)
        for lam in ['1.1', '1.5', '2', '4', '10', '100']:
            lamm = mp.mpf(lam)
            psiH = S.Psi(lamm, S.kH)
            # formula Psi(kH) = phi1 + sum_j lam^{-js/2} D(lam^j)
            alt = S.phi1 + mp.nsum(lambda j: lamm ** (-j * S.s / 2) * ((lamm ** j) ** S.s * S.phi_out(lamm ** j) + S.phi_in(lamm ** (-j))), [1, mp.inf])
            ks = S.root(lamm)
            # monotonicity sample
            grid = [S.kH + (1 + S.beta - S.kH) * mp.mpf(i) / 20 for i in range(0, 20)]
            vals = [S.Psi(lamm, k) for k in grid]
            mono = all(vals[i] > vals[i + 1] for i in range(len(vals) - 1))
            # tail check: compare Psi with larger J
            Jd = int(mp.ceil(18 / mp.log10(lamm))) + 2
            tchk = abs(S.Psi(lamm, ks, J=max(Jd, 6) + 25))
            P(f'd={d} s={s} lam={lam}: kappa_H={mp.nstr(S.kH,6)} Psi(kappa_H)={mp.nstr(psiH,12)} (alt {mp.nstr(alt,12)});'
              f' kappa*={mp.nstr(ks,15)} (1+beta={mp.nstr(1+S.beta,6)}); |Psi(kappa*)| with J+25: {mp.nstr(tchk,3)}; decreasing on grid: {mono}')
    txt = '\n'.join(out)
    print(txt)
    with open(__file__.replace('.py', '_output.txt'), 'w') as fh:
        fh.write(txt + '\n')


if __name__ == '__main__':
    main()
