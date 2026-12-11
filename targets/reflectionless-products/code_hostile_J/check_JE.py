"""Hostile audit J: evidence for Lemma J.E and for the monotonicity used in Proposition J.5.

(1) Continuum energies: for levels L = 1, 2, 3 the discrete energies E(L, K) for K = 10, 20, 40, 80 particles per interval
    are extrapolated in K (E(L,K) ~ E_L + a K^{-p}, three-point Aitken); since K_{C_{L+1}} is contained in K_{C_L},
    the continuum minima E_L must be non-decreasing in L (and bounded by E(Q) for the Cantor limit; Prop J.5).
(2) Lemma J.E: for C = [0,1/2] + Z (one hole (1/2,1), Theorem J.2 with n = 1), impose an unplanned atom by forcing the
    first j particles of the slab to coincide, minimise under that constraint, and compare with the free minimiser
    and with the 'O3' configuration (all slab mass in one atom).  Then apply the competitor Q_delta of the proof of
    J.E (split the forced atom F = F_1 u F_2, move F_2 and the mass in (x, x+delta) to x + delta) and compare
    E(Q_delta) - E(Q) with the predicted leading term |F_1||F_2|(Vt(delta) - Vt(0)).
"""
import sys
import numpy as np
from finite_levels import Problem, scheme, build

b = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5

print(f"beta={b}")
print("(1) continuum energies of the finite levels (theta = 1/2)")
EL = []
for L in (1, 2, 3):
    ints, holes = scheme(L, 0.5)
    Es = []
    for K in (10, 20, 40, 80):
        s, c, kind = build(ints, holes, K)
        pr = Problem(c, b)
        q, E, gn = pr.minimise(s.copy())
        Es.append(E)
    Es = np.array(Es)
    d1, d2 = Es[2] - Es[1], Es[3] - Es[2]
    r = d2 / d1
    Einf = Es[3] + d2 * r / (1 - r)
    EL.append(Einf)
    print(f"  L={L}: E(K=10,20,40,80) = {', '.join(f'{e:.9f}' for e in Es)}; ratio of increments {r:.3f} "
          f"(K^-p with p={-np.log2(r):.2f}); extrapolated E_L = {Einf:.9f}", flush=True)
print(f"  increments E_2-E_1 = {EL[1]-EL[0]:.2e}, E_3-E_2 = {EL[2]-EL[1]:.2e} (must be >= 0)")

print("(2) Lemma J.E on C = [0,1/2] + Z")
K = 40
ints, holes = [(0.0, 0.5)], [(0.5, 1.0)]
s, c, kind = build(ints, holes, K)
pr = Problem(c, b)
q0, E0, _ = pr.minimise(s.copy())
EO3 = 0.5 * 0.5 * pr.Vt(np.array([0.5]))[0]        # m_1 c_1 Vt(1/2): slab mass 1/2 merged at distance 1/2 from the atom
print(f"  free minimiser E = {E0:.9f}; O3 configuration (slab merged into one atom) E = {EO3:.9f}")
for j in (2, 6, 12, 24):
    qj, Ej, gj = pr.minimise(s.copy(), fixed=[list(range(j))])
    # competitor of the proof of J.E: F = particles 0..j-1 at x = qj[0]; F_1 = first half, F_2 = second half
    x = qj[0]
    F1 = list(range(j // 2)); F2 = list(range(j // 2, j))
    out = []
    for delta in (1e-1, 1e-2, 1e-3, 1e-4):
        qd = qj.copy()
        qd[F2] = x + delta
        mask = np.zeros(len(qj), bool); mask[j:] = True
        mov = mask & (qj > x) & (qj < x + delta)
        qd[mov] = x + delta
        dE = pr.energy(qd) - Ej
        pred = c[F1].sum() * c[F2].sum() * (pr.Vt(np.array([delta]))[0])
        out.append(f"d={delta:.0e}: dE={dE:+.3e} (lead {pred:+.3e})")
    print(f"  forced atom of {j}/{K} slab particles: constrained min E = {Ej:.9f} (excess {Ej - E0:+.2e}); "
          + "; ".join(out), flush=True)
