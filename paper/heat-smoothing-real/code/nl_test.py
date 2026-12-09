"""Route test for (C1) via Stroock--Varopoulos (evidence only, local optimisation, symmetric functions).

For real f, E[(Delta f)|f|^{p-2}f] >= (4(p-1)/p^2) E[h Delta h] >= (4(p-1)/p^2) d ||P_{>=d} h||_2^2, h = |f|^{p/2} sgn f,
and ||h||_2^2 = ||f||_p^p.  So (C1) on T_d follows from
    (NL)  gamma(f) := ||P_{>=d} h||_2^2 / ||h||_2^2 >= gamma_0 > 0   for all f in T_d.
In weighted coordinates v_j = w_j^{1/p} F(j) (sym_u.py) one has w_j^{1/2} h_j = |v_j|^{p/2} sgn v_j =: y_j, and the L^2(w)
projection onto degree < d is y -> Q2 Q2^T y with Q2 = accurate_Q(n, d, 2).
This script minimises gamma over symmetric tail functions.
Usage: python nl_test.py n d1,d2,.. p1,p2,..   (prints one JSON line per cell)
"""
import sys, json, time
import numpy as np
from sym_u import SymU, accurate_Q, obj_poincare, run_starts, starts_for
from hs_common import krawtchouk_values


def obj_gamma(S, Q2):
    p = S.p
    def fg(u):
        v = S.proj(u)
        m = np.abs(v).max()
        vs = v / m
        a = np.abs(vs)
        y = np.sign(vs) * a ** (p / 2)
        c = Q2.T @ y
        yy, cc = y @ y, c @ c
        gamma = 1.0 - cc / yy
        dy = -2.0 * (Q2 @ c * yy - cc * y) / yy ** 2
        with np.errstate(divide="ignore", invalid="ignore"):
            dv = dy * (p / 2) * a ** (p / 2 - 1)
        return gamma, S.proj(dv) / m
    return fg


if __name__ == "__main__":
    n = int(sys.argv[1])
    ds = [int(x) for x in sys.argv[2].split(",")]
    ps = [float(x) for x in sys.argv[3].split(",")]
    V = krawtchouk_values(n)
    rng = np.random.default_rng(5)
    for d in ds:
        Q2 = accurate_Q(n, d, 2.0)
        for p in ps:
            t0 = time.time()
            S = SymU(n, d, p, V)
            st = starts_for(S, rng)
            pv, pu = run_starts(obj_poincare(S), st)
            st.append(pu)
            g, gu = run_starts(obj_gamma(S, Q2), st)
            gp, _ = obj_gamma(S, Q2)(pu)
            sv = 4 * (p - 1) / p ** 2
            print(json.dumps(dict(n=n, d=d, p=p, min_gamma=g, gamma_at_P_minimiser=gp, P_over_d=pv / d,
                                  SV_bound_from_min_gamma=sv * g, secs=round(time.time() - t0, 2))), flush=True)
