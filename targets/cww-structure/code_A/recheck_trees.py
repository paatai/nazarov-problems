# Curated by Paata Ivanisvili
"""Independent floating point re-check (NOT rigorous) of Lemma 5.1 in the zones i = 0,1,2,3 and in the limit i -> infinity (T -> 0):
the functions lambda_s = log c - L_s on J_s are computed level by level from the definition (5.1) with plain formulas.  Printed for every level:
 - the smallest slope -(d lambda_s/dx)/T^3 (to be compared with k_* in cert_zones_output.txt),
 - the largest half distance of an optimal pair, divided by T,
 - the smallest value of (lambda_t - lambda_s)/T^4 on the common part of J_s and J_t for neighbouring labels s < t (single crossing),
 - the smallest quotient (lambda_s(x) - lambda_s(y))/g(x,y) for x < y in one J_s (M-concavity; must be >= 1).
"""
import numpy as np
from scipy.optimize import brentq
import recheck_zones as rz
import recheck_limit as rl


class F:
    """decreasing function lambda on [lo,hi] given by samples"""
    def __init__(self, x, lam):
        self.x = np.array(x); self.l = np.array(lam); self.lo = float(x[0]); self.hi = float(x[-1])

    def __call__(self, t):
        return np.interp(t, self.x, self.l)


def run(name, A, B, M, partner, g, P, R, T3, T4, unit, levels=5, n=160):
    S = {0.0: A, 1.0: B}
    print("%s: smallest slope on the right arc %.4f" % (name, (-np.diff(B.l) / np.diff(B.x)).min() / T3))
    for lev in range(1, levels + 1):
        ks = 1e9; hm = 0; sc = 1e9; mc = 1e9; new = {}
        labs = sorted(S)
        for s1, s2 in zip(labs[:-1], labs[1:]):
            f1, f2 = S[s1], S[s2]
            lo = M(f1.lo, f2.lo); hi = M(f1.hi, f2.hi); xs = np.linspace(lo, hi, n); ls = []
            for x in xs:
                def nn(a):
                    b = partner(x, a)
                    return f1(a) - f2(b) - g(a, b)
                al = max(f1.lo, min(f1.hi, partner(x, f2.hi))); ah = min(f1.hi, max(f1.lo, partner(x, f2.lo)))
                if al > ah: al = ah = (al + ah) / 2
                if ah - al < 1e-15 * max(1, abs(al)) or nn(al) <= 0: a = al
                elif nn(ah) >= 0: a = ah
                else: a = brentq(nn, al, ah, xtol=1e-15)
                b = min(max(partner(x, a), f2.lo), f2.hi)
                free = f1.lo + 1e-12 < a < f1.hi - 1e-12
                u1, u2 = f1(a) + P(a, b), f2(b) + R(a, b)
                if x == xs[0]: v = max(u1, u2)                # both points at their left ends: the one with the larger value moves first
                elif x == xs[-1]: v = min(u1, u2)
                else: v = u1 if free else u2
                ls.append(v); hm = max(hm, abs(b - a) / 2 / unit)
            f = F(xs, ls); new[(s1 + s2) / 2] = f
            ks = min(ks, (-np.diff(f.l) / np.diff(f.x)).min() / T3)
            u = np.linspace(lo, hi, 24); fu = f(u)
            for p in range(24):
                for q in range(p + 1, 24):
                    G = g(u[p], u[q])
                    if G > 0: mc = min(mc, (fu[p] - fu[q]) / G)
        S.update(new); labs = sorted(S)
        for s1, s2 in zip(labs[:-1], labs[1:]):
            f1, f2 = S[s1], S[s2]; l = max(f1.lo, f2.lo); h = min(f1.hi, f2.hi)
            if l < h:
                u = np.linspace(l, h, 200); sc = min(sc, (f2(u) - f1(u)).min() / T4)
        print("  level %d: min slope/T^3 = %.4f, max half distance/T = %.4f, single crossing margin %s, M-concavity quotient %.1f"
              % (lev, ks, hm, "- (disjoint)" if sc > 1e8 else "%.5f" % sc, mc), flush=True)


def main():
    for i in range(4):
        z = rz.zones[i]
        run("zone %d (T=%.6f)" % (i, z['T']), F(*z['A']), F(*z['B']), rz.M, rz.partner, rz.g, rz.P, rz.R, z['T'] ** 3, z['T'] ** 4, z['T'])
    A, B = rl.arcs_limit            # in the limit the coordinate is x = -theta
    run("limit T -> 0", F(*A), F(*B), lambda a, b: (a + b) / 2, lambda x, a: 2 * x - a, lambda a, b: rl.g(-a, -b),
        lambda a, b: rl.P(-a, -b), lambda a, b: rl.R(-a, -b), 1.0, 1.0, 1.0)


if __name__ == "__main__":
    main()
