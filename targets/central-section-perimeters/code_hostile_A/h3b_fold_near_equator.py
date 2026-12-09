"""Hostile audit, item 7: convergence of the Theorem C fold body with the fold near the equator (z* = 0.05, eps = 0.005,
fold slope about -2/z* = -40). The run in h3_fold_independent.py gave the fold only 8 cells; here the number of cells on the
fold and on the smooth part are set independently (same scheme otherwise: implicit trapezoid, roots Phi_-/Phi_+)."""
import numpy as np
import h3_fold_independent as H


def solve_cells(zs, schedule):
    """schedule: list of (z_end, branch, ncells)."""
    pieces = []
    z0, R0 = zs, 1.0
    for (z1, br, n) in schedule:
        z = np.linspace(z0, z1, n + 1)
        h = z[1] - z[0]
        R = np.zeros(n + 1); p = np.zeros(n + 1)
        R[0] = R0

        def E_at(zz, j, pj, Rj):
            tot = 0.0
            for (zq, Rq, pq) in pieces:
                wts = np.full(len(zq), zq[1] - zq[0]); wts[0] /= 2; wts[-1] /= 2
                tot += np.sum(wts * pq ** 2 * H.dzM_total(Rq, pq, zq, zz))
            if j > 0:
                zc = z[:j + 1]; Rc = np.append(R[:j], Rj); pc = np.append(p[:j], pj)
                wts = np.full(j + 1, h); wts[0] /= 2; wts[-1] /= 2
                tot += np.sum(wts * pc ** 2 * H.dzM_total(Rc, pc, zc, zz))
            return 2 / np.pi * tot

        E0 = E_at(z0, 0, 0.0, R0)
        rp, rm = H.roots(z0, R0, E0)
        p[0] = rp if br == '+' else rm
        for j in range(n):
            pj = p[j]
            for _ in range(60):
                Rn = R[j] + h * (p[j] + pj) / 2
                En = E_at(z[j + 1], j + 1, pj, Rn)
                rp, rm = H.roots(z[j + 1], Rn, En)
                pn = rp if br == '+' else rm
                if abs(pn - pj) < 1e-14:
                    break
                pj = pn
            p[j + 1] = pn
            R[j + 1] = R[j] + h * (p[j] + pn) / 2
        pieces.append((z, R, p))
        z0, R0 = z1, R[-1]
    return pieces


def report_cells(zs, eps, nf, ns):
    pieces = solve_cells(zs, [(zs + eps, '-', nf), (1.0, '+', ns)])
    RRp, ends = H.make_profile(zs, pieces)
    corners = [zs] + ends[:-1]
    svals = np.linspace(0, 1, 201)[1:]
    errs = np.array([H.per(s, RRp, corners) - 2 * np.pi for s in svals])
    allR = np.concatenate([P[1] for P in pieces]); allp = np.concatenate([P[2] for P in pieces])
    allz = np.concatenate([P[0] for P in pieces])
    print(f"z*={zs} eps={eps} fold cells={nf} smooth cells={ns}: max_s|per-2pi|={np.max(np.abs(errs)):.2e}; "
          f"sup|R-1|={np.max(np.abs(allR - 1)):.4f}; min (zR)'={(allR + allz * allp).min():+.4f}; "
          f"max|R'|={np.max(np.abs(allp)):.2f}; R(1)={allR[-1]:.6f}", flush=True)


if __name__ == "__main__":
    import warnings
    warnings.filterwarnings("ignore")
    for nf, ns in [(8, 200), (16, 400), (32, 800)]:
        report_cells(0.05, 0.005, nf, ns)
