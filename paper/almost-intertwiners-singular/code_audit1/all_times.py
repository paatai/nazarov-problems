# Checks of (3.16)-(3.19), of (3.7) for all N on a logarithmic grid, and of Theorem 2 on truncated products.
import sys, time
from multiscale import *

def report(R, name, npts, fgs):
    ell, Ls, J, P = R['ell'], R['Ls'], R['J'], R['P']
    T = [mp.mpf(2) ** (-(j + 1)) / (2 * Ls[j] ** 2 * ell[j]) for j in range(J)]
    print(name, "T_j", [mp.nstr(t, 3) for t in T], " 1/l_j", [mp.nstr(1 / l, 3) for l in ell])
    lo, hi = mp.log(T[0]), mp.log(1 / ell[-1]) + 6
    worst = 0; sup = {1: 0, -1: 0}; viol = 0; ratio1 = 0; ratio2 = 0; sumother = 0
    supj = {(s, j): 0 for s in (1, -1) for j in range(J)}
    for i in range(npts):
        N = mp.floor(mp.exp(lo + (hi - lo) * i / (npts - 1)))
        if N < T[0]: N = mp.ceil(T[0])
        jN = max(j for j in range(J) if T[j] <= N)
        for s in (1, -1):
            a = [a_exact(R, j, N, s) for j in range(J)]
            for j in range(J):
                supj[s, j] = max(supj[s, j], abs(a[j]))
                ratio1 = max(ratio1, abs(a[j]) / (2 * Ls[j] ** 2 * N * ell[j])); ratio2 = max(ratio2, abs(a[j]) * N * ell[j] / (2 * mp.pi * Ls[j] ** 2))
            so = sum(abs(a[k]) for k in range(J) if k != jN)
            sumother = max(sumother, so / ((jN + 1) * mp.mpf(2) ** (-(jN + 1))))
            for (f, g) in fgs:
                lhs = R['avg'](N, s, f, g)
                rhs = -I * a[jN] * sum(mp.expjpi(-R['th'][p] / mp.pi) * f[p] * mp.conj(g[p]) for p in range(P)) / P
                worst = max(worst, abs(lhs - rhs)); 
    print("  grid of", npts, "values of N; max |(A_N f,g)+i a_{j(N)}(U^-1 f,g)| =", mp.nstr(worst, 4))
    print("  max |a_k|/(first bound) %s, max |a_k|/(second bound) %s (bounds hold if <=1); max sum_{k!=j(N)}|a_k| / (j 2^-j) = %s" % (mp.nstr(ratio1, 3), mp.nstr(ratio2, 3), mp.nstr(sumother, 3)))
    print("  sup over grid |a_j^+|:", [mp.nstr(supj[1, j], 4) for j in range(J)], " |a_j^-|:", [mp.nstr(supj[-1, j], 4) for j in range(J)])

rng = np.random.default_rng(5)
def rand(P): 
    v = rng.normal(size=P) + 1j * rng.normal(size=P); v /= np.sqrt(np.mean(abs(v) ** 2))
    return [mp.mpc(t.real, t.imag) for t in v]

if __name__ == "__main__":
    t0 = time.time()
    rule = lambda lmax: (mp.pi / 6, mp.ceil(mp.pi / 6 / lmax))
    R = run([block_star()] * 2, rule, "Theorem 1", None)
    # functions of the first digit only, and random functions of both digits
    P = R['P']; u = rand(4); v = rand(4)
    f1 = [u[om[0]] for om in R['Om']]; g1 = [v[om[0]] for om in R['Om']]
    print("  -- functions of the first digit (o(1) should be tiny only if j(N)=2)")
    report(R, "Theorem 1", 40, [(f1, g1)])
    one = [mp.mpf(1)] * P; z = [mp.expjpi(t / mp.pi) for t in R['th']]
    report(R, "Theorem 1 (z,1)", 40, [(z, one)])
    print("time", time.time() - t0); t0 = time.time()
    rule1 = lambda lmax: (mp.mpf(1), mp.ceil(1 / lmax))
    R = run([block_cauchy(n) for n in (2, 3, 4)], rule1, "Theorem 2, n=2,3,4", None)
    P = R['P']; one = [mp.mpf(1)] * P; z = [mp.expjpi(t / mp.pi) for t in R['th']]
    report(R, "Theorem 2 (z,1)", 30, [(z, one)])
    print("time", time.time() - t0); t0 = time.time()
    R = run([block_cauchy(n) for n in (10, 14)], rule1, "blocks n=10,14", None)
    P = R['P']; one = [mp.mpf(1)] * P; z = [mp.expjpi(t / mp.pi) for t in R['th']]
    for j in range(2):
        for mult in (1, 2):
            N = mult * mp.nint(1 / R['ell'][j])
            h = (1 - (2 * mult ** 2 + 2 * mult + 1) * mp.exp(-2 * mult)) / mult
            print("  j=%d N=%d N_j past %s (limit for n->oo %s) future %s" % (j + 1, mult, mp.nstr(R['avg'](N, -1, z, one), 6), mp.nstr(-I * h, 6), mp.nstr(R['avg'](N, 1, z, one), 6)))
    print("time", time.time() - t0)
