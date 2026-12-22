# (3.7) for functions of the first digit and all N >= T_2; the exact formula (3.15) for single n.
from all_times import *
rule = lambda lmax: (mp.pi / 6, mp.ceil(mp.pi / 6 / lmax))
R = run([block_star()] * 2, rule, "Theorem 1", None)
u = rand(4); v = rand(4)
f1 = [u[om[0]] for om in R['Om']]; g1 = [v[om[0]] for om in R['Om']]
ell, Ls = R['ell'], R['Ls']; P = R['P']
T = [mp.mpf(2) ** (-(j + 1)) / (2 * Ls[j] ** 2 * ell[j]) for j in range(2)]
worst = 0; exact = 0
for i in range(60):
    N = mp.ceil(T[1] * mp.exp(mp.mpf(i) / 59 * (mp.log(1 / ell[1] / T[1]) + 5)))
    for s in (1, -1):
        rhs = -I * a_exact(R, 1, N, s) * sum(mp.expjpi(-R['th'][p] / mp.pi) * f1[p] * mp.conj(g1[p]) for p in range(P)) / P
        worst = max(worst, abs(R['avg'](N, s, f1, g1) - rhs))
print("first-digit f,g, all N>=T_2: max error in (3.7):", mp.nstr(worst, 4))
# (3.15) with q=1, j=2, exact formula, individual n, product truncated at level 2 so tau_2=1
D = R['blocks'][1][0]; M = R['dat'][1][1]
for n in (1, 12345, int(mp.nint(0.7 / ell[1])), -int(mp.nint(2.1 / ell[1]))):
    lhs = mp.mpc(0)
    for p in range(P):
        for q in range(P):
            if R['first'][p][q] != 1: continue
            lhs += -I * mp.expjpi(-(ell[0] * R['blocks'][0][0][R['Om'][p][0]]) / mp.pi) / R['w'][1] * M[R['Om'][p][1]][R['Om'][q][1]] * mp.expjpi(n * (R['th'][p] - R['th'][q]) / mp.pi) * f1[p] * mp.conj(g1[q])
    lhs /= P ** 2
    c2 = sum(f1[p] * mp.conj(g1[p]) * mp.expjpi(-(ell[0] * R['blocks'][0][0][R['Om'][p][0]]) / mp.pi) for p in range(P)) / P
    rhs = -I * c2 * e_prof(M, D, n * ell[1])
    print("n=%s  (3.15) error %s" % (mp.nstr(mp.mpf(n), 4), mp.nstr(abs(lhs - rhs), 3)))
