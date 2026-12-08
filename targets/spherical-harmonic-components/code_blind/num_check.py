"""Numerical sanity checks of H2 with genuine spherical harmonics (blind reconstruction).

(a) generic small perturbations g = Y + eps*h: for eps -> 0 the topology of Z(g) is fixed by sign h(X) at the crossings
    (h(X) > 0 merges the two positive quadrants) and sign h(pole) (the polar region takes that sign, the sectors of the
    other sign are cut off).  We sample many random h in H_n and evaluate the count with the combinatorial model.
(b) LP: is there h in H_n negative at all crossings and both poles?  (Then N = m(n-m+1) near Y.)
(c) fine-grid nodal-domain counts (N = D - 1) for Y + eps*h, to validate (a) and to look for counterexamples.
"""
import sys
import numpy as np
from math import factorial, pi
from scipy.special import lpmv, eval_legendre
from scipy.optimize import linprog
from scipy import ndimage
from numpy.polynomial import legendre as L

sys.path.insert(0, '.')
from comb_check import Model


def basis_eval(n, theta, phi):
    """Orthonormal (L^2(S^2)) real basis of H_n evaluated at (theta, phi) (broadcastable arrays)."""
    out = []
    x = np.cos(theta)
    for k in range(0, n + 1):
        P = lpmv(k, n, x)
        nrm = np.sqrt((2 * n + 1) / (4 * pi) * factorial(n - k) / factorial(n + k))
        if k == 0:
            out.append(nrm * P * np.ones_like(phi))
        else:
            out.append(np.sqrt(2) * nrm * P * np.cos(k * phi))
            out.append(np.sqrt(2) * nrm * P * np.sin(k * phi))
    return np.array(out)


def Y_eval(n, m, theta, phi):
    return lpmv(m, n, np.cos(theta)) * np.cos(m * phi)


def nodes(n, m):
    """theta_i (zeros of P_n^{(m)}(cos theta)), phi_j."""
    c = np.zeros(n + 1)
    c[n] = 1.0
    d = L.legder(c, m)
    t = np.sort(np.real(L.legroots(d)))[::-1] if n > m else np.array([])
    th = np.arccos(t)
    ph = (2 * np.arange(2 * m) + 1) * pi / (2 * m)
    return th, ph


def model_N(n, m, M, sX, sN, sS, rowsign0):
    """sX[i-1, j] = sign h(X_ij); sN, sS = sign h(N), h(S); rowsign0 = sign of Y on cell (0,0)."""
    J = 2 * m
    h = n - m
    sg = lambda i, j: rowsign0 * (-1) ** (i + j)
    choice = []
    for i in range(1, h + 1):
        for j in range(J):
            nw = sg(i - 1, (j - 1) % J)  # NW quadrant cell (row i-1, column j-1); SE has same sign
            merge_sign = sX[i - 1, j]
            choice.append(0 if nw == merge_sign else 1)  # 0: NW-SE merged (pairs pN-pE, pS-pW)
    P = lambda a, e: 2 * a + e
    mN = [(P(M.Mid[0, j], 0), P(M.Mid[0, (j + 1) % J], 0)) for j in range(J) if sg(0, j) == -sN]
    mS = [(P(M.Mid[h, j], 1), P(M.Mid[h, (j + 1) % J], 1)) for j in range(J) if sg(h, j) == -sS]
    if m == 1:  # poles are regular points: the single meridian arc passes through
        mN = [(P(M.Mid[0, 0], 0), P(M.Mid[0, 1], 0))]
        mS = [(P(M.Mid[h, 0], 1), P(M.Mid[h, 1], 1))]
    return len(M.loops(choice, mN, mS))


def grid_count(gvals):
    """Nodal domains of a function sampled on a (theta, phi) grid; phi periodic; returns D and a pole-resolution flag."""
    Nt, Np = gvals.shape
    D = 0
    for mask in (gvals > 0, gvals < 0):
        lab, k = ndimage.label(mask)
        parent = list(range(k + 1))

        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a
        a, b = lab[:, 0], lab[:, -1]
        for x, y in zip(a, b):
            if x and y:
                rx, ry = find(x), find(y)
                if rx != ry:
                    parent[rx] = ry
        D += len({find(x) for x in range(1, k + 1)})
    ch0 = np.sum(np.sign(gvals[0]) != np.sign(np.roll(gvals[0], 1)))
    ch1 = np.sum(np.sign(gvals[-1]) != np.sign(np.roll(gvals[-1], 1)))
    return D, max(ch0, ch1) <= 2


def main():
    rng = np.random.default_rng(12345)
    print('=== (a) generic small perturbations, combinatorial evaluation, 20000 random h per (n,m) ===')
    for n in range(1, 9):
        for m in range(1, n + 1):
            th, ph = nodes(n, m)
            M = Model(n, m)
            TH, PH = np.meshgrid(th, ph, indexing='ij')
            BX = basis_eval(n, TH, PH)  # (2n+1, n-m, 2m)
            BN = basis_eval(n, np.array(0.0), np.array(0.0))
            BS = basis_eval(n, np.array(pi), np.array(0.0))
            rowsign0 = np.sign(Y_eval(n, m, np.array(th[0] / 2 if n > m else pi / 2), np.array(ph[0] + pi / (2 * m))))
            bound = m * (n - m + 1)
            best = 0
            hist = {}
            for _ in range(20000):
                c = rng.standard_normal(2 * n + 1)
                sX = np.sign(np.tensordot(c, BX, axes=1)) if n > m else np.zeros((0, 2 * m))
                sN = np.sign(c @ BN)
                sS = np.sign(c @ BS)
                N = model_N(n, m, M, sX.astype(int), int(sN), int(sS), int(rowsign0))
                hist[N] = hist.get(N, 0) + 1
                best = max(best, N)
            assert best <= bound
            # (b) LP: min t s.t. h(x) <= t on crossings and poles, |c_k| <= 1
            pts = [BX.reshape(2 * n + 1, -1).T] if n > m else []
            pts += [BN[None, :], BS[None, :]]
            A = np.vstack(pts)
            res = linprog(np.r_[np.zeros(2 * n + 1), 1.0], A_ub=np.c_[A, -np.ones(len(A))], b_ub=np.zeros(len(A)),
                          bounds=[(-1, 1)] * (2 * n + 1) + [(None, None)])
            print(f'n={n} m={m} bound={bound} max_generic={best} hist={dict(sorted(hist.items()))} '
                  f'LP_min_max_h={res.fun:.3e}', flush=True)


def grid_validation(cases, eps_list=(1e-2, 3e-3), reps=4, Nt=700, Np=1400):
    rng = np.random.default_rng(7)
    theta = (np.arange(Nt) + 0.5) * pi / Nt
    phi = (np.arange(Np) + 0.37) * 2 * pi / Np
    TH, PH = np.meshgrid(theta, phi, indexing='ij')
    print(f'=== (c) grid validation: grid {Nt}x{Np} ===')
    for (n, m) in cases:
        B = basis_eval(n, TH, PH)
        Yg = Y_eval(n, m, TH, PH)
        Yg = Yg / np.abs(Yg).max()
        th, ph = nodes(n, m)
        Mo = Model(n, m)
        THx, PHx = np.meshgrid(th, ph, indexing='ij')
        BX = basis_eval(n, THx, PHx)
        BN = basis_eval(n, np.array(0.0), np.array(0.0))
        BS = basis_eval(n, np.array(pi), np.array(0.0))
        rowsign0 = np.sign(Y_eval(n, m, np.array(th[0] / 2 if n > m else pi / 2), np.array(ph[0] + pi / (2 * m))))
        D0, _ = grid_count(Yg)
        line = [f'n={n} m={m} bound={m*(n-m+1)} D(Y)grid={D0} (exact {2*m*(n-m+1)})']
        for r in range(reps):
            c = rng.standard_normal(2 * n + 1)
            h = np.tensordot(c, B, axes=1)
            hs = np.abs(h).max()
            sX = np.sign(np.tensordot(c, BX, axes=1)).astype(int) if n > m else np.zeros((0, 2 * m), int)
            Npred = model_N(n, m, Mo, sX, int(np.sign(c @ BN)), int(np.sign(c @ BS)), int(rowsign0))
            got = []
            for eps in eps_list:
                D, ok = grid_count(Yg + eps * h / hs)
                got.append(f'{D-1}{"" if ok else "?"}')
            line.append(f'[model {Npred} | grid {",".join(got)}]')
        print(' '.join(line), flush=True)


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'a'
    if what == 'a':
        main()
    elif what == 'c':
        grid_validation([(2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (4, 3), (5, 2), (5, 3), (6, 3), (6, 2)])
