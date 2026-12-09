"""Hostile auditor, independent check of constructor C's T4 / T4R numerics (section 10).

Method (independent of the constructor's second-order cylinder quadrature): exact self-similar moment recursion
plus a truncated multipole expansion, in mpmath at 40 digits.

  mu = normalised H^1 on E = sum_j r_j (S_j)_* mu  (OSC, overlaps mu-null), S_j(z) = a_j z + b_j, a_j complex.
  c = barycentre, M_{n,m} = int (y-c)^n conj(y-c)^m dmu, from
      M_{n,m} (1 - sum_j r_j a_j^n conj(a_j)^m) = sum_j r_j sum_{(k,l) != (n,m)} C(n,k) C(m,l) a_j^k t_j^(n-k) conj(a_j^l t_j^(m-l)) M_{k,l},
  t_j = S_j(c) - c.  For a cylinder E_u, with d = x - S_u(c) and h = y - S_u(c) = a_u (y' - c):
      int_{E_u} K(x-y) dmu = r_u sum_n (n+1) d^-(n+2) [conj(d) a_u^n M_{n,0} - conj(a_u) a_u^n M_{n,1}],
      int_{E_u} C(x-y) dmu = r_u sum_n a_u^n M_{n,0} d^-(n+1).
  Truncation after N terms is bounded rigorously by r_u (1+q)/|d| sum_{n>N} (n+1) q^n (K) and r_u/|d| sum_{n>N} q^n (C),
  q = r_u R_E / |d|, R_E = max distance from c to a corner of [0,1]^2 >= max_{y in E} |y-c|.
  E minus E_w = union of E_{(w|i)j}, j != w_{i+1}, up to mu-null sets; cells with q > q0 are subdivided.
Output: multipole_check.txt
"""
import time
from itertools import product

import mpmath as mp

mp.mp.dps = 40
N_TERMS = 70
Q0 = mp.mpf('0.4')


class IFS:
    def __init__(self, maps):
        self.a = [mp.mpc(a) for a, _ in maps]
        self.b = [mp.mpc(b) for _, b in maps]
        self.r = [abs(a) for a in self.a]
        assert abs(sum(self.r) - 1) < mp.mpf(10) ** (-35)
        self.c = sum(r * b for r, b in zip(self.r, self.b)) / (1 - sum(r * a for r, a in zip(self.r, self.a)))
        t = [a * self.c + b - self.c for a, b in zip(self.a, self.b)]
        M = {(0, 0): mp.mpc(1)}
        for m in (0, 1):
            for n in range(0, N_TERMS + 1):
                if (n, m) == (0, 0):
                    continue
                rhs = mp.mpc(0)
                for j in range(len(self.a)):
                    aj, tj, rj = self.a[j], t[j], self.r[j]
                    for k in range(n + 1):
                        for l in range(m + 1):
                            if (k, l) == (n, m):
                                continue
                            rhs += rj * mp.binomial(n, k) * mp.binomial(m, l) * aj ** k * tj ** (n - k) \
                                * mp.conj(aj ** l * tj ** (m - l)) * M[(k, l)]
                den = 1 - sum(self.r[j] * self.a[j] ** n * mp.conj(self.a[j]) ** m for j in range(len(self.a)))
                M[(n, m)] = rhs / den
        self.M = M
        self.RE = max(abs(z - self.c) for z in (0, 1, 1j, 1 + 1j))

    def word(self, w):
        a, b = mp.mpc(1), mp.mpc(0)
        for j in w:
            a, b = a * self.a[j], a * self.b[j] + b
        return a, b

    def phi(self, w):
        aw, bw = self.word(w)
        x = bw / (1 - aw)
        stack = [tuple(w[:i]) + (j,) for i in range(len(w)) for j in range(len(self.a)) if j != w[i]]
        PK, PC, eK, eC, ncell = mp.mpc(0), mp.mpc(0), mp.mpf(0), mp.mpf(0), 0
        while stack:
            u = stack.pop()
            au, bu = self.word(u)
            ru = abs(au)
            d = x - (au * self.c + bu)
            q = ru * self.RE / abs(d)
            if q > Q0:
                stack.extend(u + (k,) for k in range(len(self.a)))
                continue
            ncell += 1
            sK, sC = mp.mpc(0), mp.mpc(0)
            for n in range(N_TERMS + 1):
                an = au ** n
                sK += (n + 1) / d ** (n + 2) * (mp.conj(d) * an * self.M[(n, 0)] - mp.conj(au) * an * self.M[(n, 1)])
                sC += an * self.M[(n, 0)] / d ** (n + 1)
            PK += ru * sK
            PC += ru * sC
            N = N_TERMS
            tailK = q ** (N + 1) * ((N + 2) - (N + 1) * q) / (1 - q) ** 2
            tailC = q ** (N + 1) / (1 - q)
            eK += ru * (1 + q) / abs(d) * tailK
            eC += ru / abs(d) * tailC
        return x, PK, eK, PC, eC, ncell


def fmt(z, nd=12):
    return "%s%s%si" % (mp.nstr(z.real, nd, min_fixed=-1, max_fixed=1, strip_zeros=False),
                        '+' if z.imag >= 0 else '-', mp.nstr(abs(z.imag), nd, min_fixed=-1, max_fixed=1, strip_zeros=False))


CONSTRUCTOR = {
    'T4': {'1': -0.6186663362 - 0.3996144966j, '10': -1.1632608914 + 0.2610892109j, '12': -0.3868866064 - 0.2179716302j,
           '13': 0.6605593094 - 0.7376051932j, '110': -1.8207844074 - 0.1283878529j, '101': -1.8207844074 - 0.1283878529j,
           '132': 0.3825914149 - 1.1659179855j, '0': 0.1132756346 + 0.6287993673j, '2': -0.4569581849 - 0.0379371962j,
           '3': 0.1741011635 + 0.1576568140j},
    'T4R': {'11': 0j, '101': 0.0783542038 - 0.2398408415j, '110': -0.0783542038 + 0.2398408415j,
            '112': 0.5144914014 + 0.0270215971j, '113': 0.6294925537 - 0.8476235207j, '121': -0.5144914014 - 0.0270215971j,
            '131': -0.6294925537 + 0.8476235207j, '011': -0.0783542038 + 0.2398408415j},
}


def main():
    t0 = time.time()
    out = ["== hostile check of constructor C section 10: exact moments + multipole (mp.dps=40, N=%d, q0=%s)"
           % (N_TERMS, Q0)]
    systems = {
        'T4': IFS([(mp.mpf(1) / 4, 0), (mp.mpf(1) / 4, mp.mpc(1, 1) / 4), (mp.mpf(1) / 4, 3 * mp.mpc(1, 1) / 4),
                   (mp.mpf(1) / 4, mp.mpf(3) / 4)]),
        'T4R': IFS([(mp.mpf(1) / 4, 0), (-mp.mpf(1) / 4, mp.mpc(1, 1) / 2), (mp.mpf(1) / 4, 3 * mp.mpc(1, 1) / 4),
                    (mp.mpf(1) / 4, mp.mpf(3) / 4)]),
    }
    res = {}
    for name, S in systems.items():
        out.append("-- %s: barycentre c = %s, M_{2,0} = %s, M_{1,1} = %s, R_E <= %s"
                   % (name, fmt(S.c, 10), fmt(S.M[(2, 0)], 10), fmt(S.M[(1, 1)], 10), mp.nstr(S.RE, 10)))
        words = list(CONSTRUCTOR[name].keys()) + (['11', '1111'] if name == 'T4' else ['1111', '0110'])
        for ws in words:
            w = tuple(int(ch) for ch in ws)
            x, PK, eK, PC, eC, nc = S.phi(w)
            res[(name, ws)] = (PK, PC)
            line = "%s w=%-5s x_w=%s cells=%4d Phi_K=%s (trunc<=%s) Phi_C=%s (trunc<=%s)" % (
                name, ws, fmt(x, 10), nc, fmt(PK), mp.nstr(eK, 2), fmt(PC), mp.nstr(eC, 2))
            if ws in CONSTRUCTOR[name]:
                line += "  |diff vs constructor|=%s" % mp.nstr(abs(PK - mp.mpc(CONSTRUCTOR[name][ws])), 2)
            out.append(line)
    out.append("-- identities")
    T = lambda n, w: res[(n, w)][0]
    out.append("T4  : |Phi_K(110)-Phi_K(101)| = %s (cyclic invariance, eps = id)" % mp.nstr(abs(T('T4', '110') - T('T4', '101')), 3))
    out.append("T4  : |Phi_K(11)-2Phi_K(1)| = %s, |Phi_K(1111)-4Phi_K(1)| = %s (Phi(J^2) = (1+eps_J)Phi(J))"
               % (mp.nstr(abs(T('T4', '11') - 2 * T('T4', '1')), 3), mp.nstr(abs(T('T4', '1111') - 4 * T('T4', '1')), 3)))
    out.append("T4R : |Phi_K(11)| = %s, |Phi_K(1111)| = %s (eps_1 = -1 => Phi(J^2) = 0)"
               % (mp.nstr(abs(T('T4R', '11')), 3), mp.nstr(abs(T('T4R', '1111')), 3)))
    out.append("T4R : |Phi_K(101)+Phi_K(110)| = %s, |Phi_K(011)-Phi_K(110)| = %s (Phi(vu) = eps_v Phi(uv))"
               % (mp.nstr(abs(T('T4R', '101') + T('T4R', '110')), 3), mp.nstr(abs(T('T4R', '011') - T('T4R', '110')), 3)))
    out.append("T4R : |Phi_K(0110)| = %s vs 2|Phi_K(011)|... note 0110 = (01)(10): Phi(0110) = Phi_K computed directly"
               % mp.nstr(abs(T('T4R', '0110')), 6))
    out.append("T4R : |Phi_K(112)+Phi_K(121)| = %s, |Phi_K(113)+Phi_K(131)| = %s (u=1, v=12 / 13: eps_v = -1)"
               % (mp.nstr(abs(T('T4R', '112') + T('T4R', '121')), 3), mp.nstr(abs(T('T4R', '113') + T('T4R', '131')), 3)))
    out.append("T4  : beta = -arg Phi_K(1) = %s; Re(e^{i beta} Phi_K(1)) = |Phi_K(1)| = %s (CU15 Thm 4.1 input)"
               % (mp.nstr(-mp.arg(T('T4', '1')), 12), mp.nstr(abs(T('T4', '1')), 12)))
    out.append("elapsed %.1f s (single thread, nice 10)" % (time.time() - t0))
    with open(__file__.replace('.py', '.txt'), 'w') as fh:
        fh.write('\n'.join(out) + '\n')
    print('\n'.join(out))


if __name__ == '__main__':
    main()
