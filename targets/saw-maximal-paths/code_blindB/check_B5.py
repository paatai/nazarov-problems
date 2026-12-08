"""Finite brute-force verification of the two examples in B5 (d = 2, weights in {0,1})."""
import numpy as np
from saw_tools import SAWSet, box, ystar, free_turns, switch, is_saw_from_origin, neutralise


def omega_from_ones(grid, ones):
    om = np.zeros(grid.size)
    for v in ones:
        om[grid.idx(v)] = 1.0
    return om


def report_E1():
    print("=== E1 (n = 8) ===")
    n = 8
    S = SAWSet(n, 2)
    g = S.grid
    pi = ((0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (4, 2), (5, 2), (6, 2))
    assert is_saw_from_origin(pi, 2) and len(pi) == n + 1
    om = omega_from_ones(g, pi[:7])
    M, imax, W = S.maximal(om)
    print("number of 8-step SAWs:", len(S.walks))
    print("M_8(omega) =", M, " W_pi =", W[S.pos[pi]], " pi maximal:", S.pos[pi] in set(imax))
    print("|Pi_max(omega)| =", len(imax))
    k = 3
    y, ys = pi[k], ystar(pi, k)
    print("y =", y, " y* =", ys, " free turn:", k in free_turns(pi))
    B = box(y, 1)
    piset = set(pi)
    omD = om.copy()
    for z in B:
        omD[g.idx(z)] = 1.0 if (z in piset or z == ys) else 0.0
    MD, imaxD, WD = S.maximal(omD)
    print("M_8(omega^D) =", MD, " W^D_pi =", WD[S.pos[pi]], " pi in Pi_max(omega^D):", S.pos[pi] in set(imaxD))
    print("|Pi_max(omega^D)| =", len(imaxD))
    print("an omega^D-maximal walk:", S.walks[imaxD[0]])
    return dict(M=M, nmax=len(imax), MD=MD, WDpi=WD[S.pos[pi]], nmaxD=len(imaxD))


def report_E2():
    print("=== E2 (n = 10) ===")
    n = 10
    S = SAWSet(n, 2)
    g = S.grid
    pi = ((0, 0), (1, 0), (2, 0), (3, 0)) + tuple((3, j) for j in range(1, 8))
    assert is_saw_from_origin(pi, 2) and len(pi) == n + 1
    ones = [(0, 0), (1, 0), (2, 0), (3, 0), (3, 2), (3, 3)]
    om = omega_from_ones(g, ones)
    M, imax, W = S.maximal(om)
    maxset = set(imax.tolist())
    print("number of 10-step SAWs:", len(S.walks))
    print("M_10(omega) =", M, " pi maximal:", S.pos[pi] in maxset, " |Pi_max(omega)| =", len(imax))
    k = 3
    y, ys = pi[k], ystar(pi, k)
    print("y =", y, " y* =", ys, " free turn:", k in free_turns(pi), " omega_y, omega_y* =", om[g.idx(y)], om[g.idx(ys)])
    B = box(y, 1)
    om2 = neutralise(om, g, pi, k, B)
    M2, imax2, W2 = S.maximal(om2)
    max2 = set(imax2.tolist())
    print("M_10(omega') =", M2, " pi in Pi_max(omega'):", S.pos[pi] in max2, " |Pi_max(omega')| =", len(imax2))
    print("y bifurcation of pi in omega':", (k in free_turns(pi)) and (S.pos[pi] in max2) and om2[g.idx(y)] == om2[g.idx(ys)])
    every_visits_y = all(y in set(S.walks[i]) for i in imax)
    print("every omega-maximal walk visits y:", every_visits_y)
    sigma = ((0, 0), (1, 0), (2, 0), (2, -1), (3, -1), (4, -1), (4, 0), (4, 1), (3, 1), (3, 2), (3, 3))
    print("sigma is a 10-step SAW from 0:", is_saw_from_origin(sigma, 2) and len(sigma) == n + 1)
    print("sigma omega'-weight =", W2[S.pos[sigma]], " sigma in Pi_max(omega'):", S.pos[sigma] in max2)
    print("sigma avoids y and y*:", y not in sigma and ys not in sigma)
    print("sigma in Pi_max(omega):", S.pos[sigma] in maxset, " (omega-weight", W[S.pos[sigma]], ")")
    switches = set()
    for i in imax:
        w = S.walks[i]
        if y in w:
            j = w.index(y)
            if j in free_turns(w):
                switches.add(switch(w, j))
    print("number of switches at y of omega-maximal walks:", len(switches), " sigma among them:", sigma in switches)
    # classification of Pi_max(omega') along B1(d), (e), (f)
    cls = {"d": 0, "e_in_max": 0, "e_switch": 0, "f": 0}
    pkm, pkp = pi[k - 1], pi[k + 1]
    for i in imax2:
        w = S.walks[i]
        ws = set(w)
        if y in ws:
            cls["d"] += 1
            assert i in maxset
            continue
        cons = False
        if ys in ws:
            j = w.index(ys)
            if 0 < j < n and {w[j - 1], w[j + 1]} == {pkm, pkp}:
                cons = True
        if cons:
            if i in maxset:
                cls["e_in_max"] += 1
            else:
                cls["e_switch"] += 1
                assert w in switches
        else:
            cls["f"] += 1
    print("classification of Pi_max(omega'):", cls)
    return dict(M=M, nmax=len(imax), M2=M2, nmax2=len(imax2), cls=cls)


if __name__ == "__main__":
    r1 = report_E1()
    r2 = report_E2()
