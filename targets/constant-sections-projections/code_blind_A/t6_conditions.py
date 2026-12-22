# Curated by Paata Ivanisvili
"""Sign conditions of the proof on [z0,1] for explicit polynomials (delta<0, abar'<0):
 (C1) delta<0 on (z0,1]; (C2) (1-z)abar'+delta<0; (C3) (1-z)(nu abar'-delta')+(nu+1)delta<0;  and, for the exact body with exact double zero,
 (E1) (T_+-T_-)/((1-z)(z-z0)^2)>0, (E2) Q=k_+/k_- <1, (E3) Q*T_+'/T_-'<1, (E4) T_+'(1)<T_-'(1), k_+(1)<k_-(1)."""
import numpy as np
from numpy.polynomial import polynomial as Po
from bodies import Body, poly_a
from t2_double_zero import tune, gap
from t4_adapted import symbol


def choose(d, A):
    n = d - 1; r = [None] + [np.prod([(n + 2 * j) / (2 * j + 1) for j in range(k)]) - 1 for k in range(1, 5)]
    S1 = 1 / r[1] - 4 / r[2] + 3 / r[3]; S2 = 2 / r[2] - 6 / r[3] + 4 / r[4]; Q = (A - S1) / (S1 - S2); return -1 - Q, Q


if __name__ == "__main__":
    for d, z0, A, amp in ((3, .96, .05, None), (5, .93, .05, None), (6, .9, .1, None), (7, .9, .1, None), (9, .9, .1, None), (11, .9, .1, None)):
        P, Q = choose(d, A); nu = (d - 2) / 2; tt = np.linspace(-1, 1, 801); amp = .06 / np.max(np.abs(Po.polyval(tt, poly_a(d, z0, P, Q, 1.)[0]))); a, al, ab, dl = poly_a(d, z0, P, Q, amp); z = np.linspace(z0, 1, 401)
        D, D1, A1 = Po.polyval(z, dl), Po.polyval(z, Po.polyder(dl)), Po.polyval(z, Po.polyder(ab))
        c1, c2, c3 = [q / amp for q in (np.max(D[1:]), np.max((1 - z) * A1 + D), np.max((1 - z) * (nu * A1 - D1) + (nu + 1) * D))]
        th, zs = tune(d, z0, P, Q, amp, n=24, width=.03); a = poly_a(d, z0, P, Q, amp, th)[0]; K = Body(d, a, t0=.5)
        zz = np.linspace(zs + 2e-3, 1 - 3e-4, 60); g = gap(K, zz)[0] / (zz - zs) ** 2; S = symbol(K, zz, h=1e-4)
        q = S[1][1] / S[-1][1]; qp = q * S[1][2] / S[-1][2]; t = np.linspace(-1, 1, 801); w, dw, x, m = K.fun(t.copy())
        print("d=%d P=%.3f Q=%.3f z0=%.5f max|a|=%.3f min m=%.2f | C1 %.1e C2 %.1e C3 %.1e | amp %.4f, E1 min %.2e  E2 max Q-1 %.1e  E3 max Q phi'-1 %.1e | at z~1: phi'=%.5f Q=%.5f" % (d, P, Q, zs, np.max(np.abs(Po.polyval(t, a))), m.min(), c1, c2, c3, amp, g.min(), q.max() - 1, qp.max() - 1, (S[1][2] / S[-1][2])[-1], q[-1]), flush=True)
