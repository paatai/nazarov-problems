"""Constructor G, numerical test of (H_F) at the certified body (evidence only; float64).

Jacobian of F in r-coordinates (constructor_A_phase2 Prop 7 / code_A/jac_spectrum.py):
  J[m', m] = delta_{m'm} + FT[exp(2 i m' arctan r)](m' - m),  targets m' = 2 mod 4 (R-odd), unknowns m even (h = r-dot).
Analytic-strip weights (l2 version): |y|_s = ||e^{s|m'|} y_m'||,  ||h||_{s'} = ||e^{s'|m|} h_m||, s' = s/gamma.
The best right inverse Y_s -> X_{s/gamma} on the data space has norm
  C(s, gamma) = sup_{v in V, |v|=1} |B^+ v|,  B = diag(e^{s|m'|}) J diag(e^{-s|m|/gamma}),  V = weighted image of the data space.
Data space: R-odd modes |m'| <= Mt/2 (half the rows, to keep away from the truncation edge), even in theta and with f(0) = 0
(i.e. inside W); unknowns |m| <= 2 Mt.  The single exact cokernel direction of J (functional g -> int_0^{pi/2} g) is orthogonal
to W, so it does not enter.  If (H_F) holds at rho_bar with loss gamma, C(s, gamma) <= C1 s^{-k'} uniformly in Mt.

Usage: OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 -u weighted_inverse_G.py > weighted_inverse_G.txt
Other modes (second argument after the coefficient file):
  full  rows imposed above the unknown cutoff (over-constrained; spurious rows, see constructor_G.md section 3.0)
  diag  dependence of the over-constrained constant on the unknown cutoff
  conv  Galerkin convergence at a fixed data band: GD=50 GMTS=100,200,400,800,1100 ... conv
"""
import os
import sys
import time
import numpy as np

fn = sys.argv[1] if len(sys.argv) > 1 else "../code_A/hp_gn_coeffs_d0.08_M256.txt"
cf = {}
for line in open(fn):
    if line.strip() and not line.startswith("#"):
        k, v = line.split()[:2]
        cf[int(k)] = float(v)
M = max(cf)
c = np.zeros(M + 1)
for k, v in cf.items():
    c[k] = v
mm = np.arange(M + 1)
NG = 1 << 15
th = 2 * np.pi * np.arange(NG) / NG


def rho(p):
    out = np.zeros_like(p)
    for k in range(0, M + 1, 2):
        if c[k]:
            out += c[k] * np.cos(k * p)
    return out


def drho(p):
    out = np.zeros_like(p)
    for k in range(0, M + 1, 2):
        if c[k]:
            out -= c[k] * k * np.sin(k * p)
    return out


a = th - np.arccos(1 / c[0])
for _ in range(80):
    g = rho(a) * np.cos(a - th) - 1
    gp = drho(a) * np.cos(a - th) - rho(a) * np.sin(a - th)
    st = g / gp
    a -= st
    if np.max(np.abs(st)) < 1e-15:
        break
r = np.tan(th - a)
art = np.arctan(r)


def jac(Mt):
    rows = np.array([m for m in range(-Mt, Mt + 1) if m % 4 == 2])
    cols = np.arange(-2 * Mt, 2 * Mt + 1, 2)
    J = np.zeros((rows.size, cols.size), complex)
    for i, mp in enumerate(rows):
        E = np.fft.fft(np.exp(2j * mp * art)) / NG
        J[i, :] = E[(mp - cols) % NG]
        J[i, cols == mp] += 1.0
    return rows, cols, J


def data_basis(rows, Mdata):
    """Orthonormal basis (unweighted) of {y : y_{m'} = y_{-m'}, sum_{m'} y_{m'} = 0, |m'| <= Mdata} (real even, f(0) = 0)."""
    pos = [m for m in rows if 0 < m <= Mdata]
    B = np.zeros((rows.size, len(pos)))
    for j, m in enumerate(pos):
        B[rows == m, j] = 1.0
        B[rows == -m, j] = 1.0
    ones = np.zeros(rows.size)
    ones[np.abs(rows) <= Mdata] = 1.0
    ones /= np.linalg.norm(ones)
    B -= np.outer(ones, ones @ B)
    q, s, _ = np.linalg.svd(B, full_matrices=False)
    return q[:, s > 1e-8]


def jac_rect(D, U, R):
    rows = np.array([m for m in range(-R, R + 1) if m % 4 == 2])
    cols = np.arange(-U, U + 1, 2)
    J = np.zeros((rows.size, cols.size), complex)
    for i, mp in enumerate(rows):
        E = np.fft.fft(np.exp(2j * mp * art)) / NG
        J[i, :] = E[(mp - cols) % NG]
        J[i, cols == mp] += 1.0
    return rows, cols, J


def main_full():
    """All rows up to R = 1.3 U are imposed (zero data above D), so the computed h solves Ah = y up to the stated residual
    in every mode where the image of the unknowns |m| <= U lives (up to exponentially small tails)."""
    t0 = time.time()
    print(f"# {fn}  NG={NG}  full-row test: data W-modes |m'|<=D, unknowns |m|<=U=3D, rows |m'|<=R=1.3U; pinv cut 1e-12*max")
    for D in [100, 200, 300]:
        U = 3 * D
        R = int(1.3 * U)
        rows, cols, J = jac_rect(D, U, R)
        Q = data_basis(rows, D)
        for s in [0.0, 0.005, 0.01, 0.02, 0.03]:
            if s * R > 30:
                continue
            for gam in [1.3, 1.5, 2.0, 3.0]:
                if s == 0.0 and gam != 1.5:
                    continue
                wr = np.exp(s * np.abs(rows))
                wc = np.exp(-s / gam * np.abs(cols))
                Bm = (wr[:, None] * J) * wc[None, :]
                U_, S, Vh = np.linalg.svd(Bm, full_matrices=False)
                QV, _ = np.linalg.qr(wr[:, None] * Q)
                keep = S > 1e-12 * S.max()
                X = Vh[keep].conj().T @ ((U_[:, keep].conj().T @ QV) / S[keep][:, None])
                Cn = np.linalg.norm(X, 2)
                res = np.linalg.norm(Bm @ X - QV, 2)
                # frequency profile of the worst solution: weighted mass of |m| > 1.5 D
                u1, s1, v1 = np.linalg.svd(X, full_matrices=False)
                xw = u1[:, 0] * s1[0]
                hi = np.linalg.norm(xw[np.abs(cols) > 1.5 * D]) / np.linalg.norm(xw)
                print(f"D={D:4d} R={R:4d} s={s:6.3f} gamma={gam:3.1f}  C = {Cn:9.3e}  residual {res:.1e}"
                      f"  #sv cut {np.sum(~keep)}  worst-solution share at |m|>1.5D: {hi:.1e}   t={time.time()-t0:.0f}s")
        sys.stdout.flush()


def best_inverse(J, rows, cols, Q, s, gam, D, cut=1e-12):
    wr = np.exp(s * np.abs(rows))
    wc = np.exp(-s / gam * np.abs(cols))
    Bm = (wr[:, None] * J) * wc[None, :]
    U_, S, Vh = np.linalg.svd(Bm, full_matrices=False)
    QV, _ = np.linalg.qr(wr[:, None] * Q)
    keep = S > cut * S.max()
    X = Vh[keep].conj().T @ ((U_[:, keep].conj().T @ QV) / S[keep][:, None])
    u1, s1, v1 = np.linalg.svd(X, full_matrices=False)
    xw = u1[:, 0] * s1[0]
    prof = [np.linalg.norm(xw[(np.abs(cols) > a * D) & (np.abs(cols) <= b * D)]) / np.linalg.norm(xw)
            for a, b in [(-1, 1), (1, 2), (2, 3), (3, 4), (4, 1e9)]]
    return s1[0], np.linalg.norm(Bm @ X - QV, 2), int(np.sum(~keep)), prof


def main_diag():
    """Truncation diagnostics: dependence of the best weighted right inverse on the unknown cutoff U (rows R = 1.3 U)."""
    t0 = time.time()
    print(f"# {fn}  NG={NG}  diagnostics; profile = share of the worst weighted solution in |m|/D bands [0,1],(1,2],(2,3],(3,4],>4")
    for D, s, Ufacs in [(200, 0.01, [3, 4, 5]), (300, 0.01, [3, 4]), (400, 0.01, [3]), (300, 0.005, [3, 5]),
                        (600, 0.005, [3])]:
        for uf in Ufacs:
            U = uf * D
            R = int(1.3 * U)
            rows, cols, J = jac_rect(D, U, R)
            Q = data_basis(rows, D)
            for gam in [1.5, 2.0, 3.0, 5.0, 8.0]:
                Cn, res, ncut, prof = best_inverse(J, rows, cols, Q, s, gam, D)
                print(f"D={D:4d} U={U:5d} R={R:5d} s={s:6.3f} sD={s*D:4.1f} gamma={gam:3.1f}  C = {Cn:9.3e}  res {res:.1e}"
                      f"  cut {ncut:3d}  profile " + " ".join(f"{p:.1e}" for p in prof) + f"   t={time.time()-t0:.0f}s")
            sys.stdout.flush()


def main_conv():
    """Galerkin convergence at fixed data band D: rows |m'| <= Mt (every row keeps its identity unknown), unknowns |m| <= 2 Mt.
    For a fixed random real-even datum y (f(0) = 0, |m'| <= D) report the weighted norm ratio of the min-norm solution and its
    weighted distance to the solution at the largest Mt."""
    t0 = time.time()
    D = int(os.environ.get("GD", "100"))
    Mts = [int(v) for v in os.environ.get("GMTS", "200,300,500,800").split(",")]
    print(f"# {fn}  NG={NG}  Galerkin convergence, data band D={D}, Mt in {Mts}")
    rng = np.random.default_rng(1)
    pos = [m for m in range(1, D + 1) if m % 4 == 2]
    cvals = dict(zip(pos, rng.standard_normal(len(pos))))
    cvals[2] -= sum(cvals.values())
    sols = {}
    for Mt in Mts:
        rows, cols, J = jac(Mt)
        Q = data_basis(rows, D)
        ydat = np.array([cvals.get(abs(m), 0.0) for m in rows])
        for s in [0.02, 0.04]:
            for gam in [1.2, 1.5, 2.0]:
                wr = np.exp(s * np.abs(rows))
                wc = np.exp(-s / gam * np.abs(cols))
                Bm = (wr[:, None] * J) * wc[None, :]
                U_, S, Vh = np.linalg.svd(Bm, full_matrices=False)
                keep = np.ones(S.size, bool)
                keep[np.argmin(S)] = False
                QV, _ = np.linalg.qr(wr[:, None] * Q)
                X = Vh[keep].conj().T @ ((U_[:, keep].conj().T @ QV) / S[keep][:, None])
                Cn = np.linalg.norm(X, 2)
                yv = wr * ydat
                x = Vh[keep].conj().T @ ((U_[:, keep].conj().T @ yv) / S[keep])
                h = x * wc
                sols[(Mt, s, gam)] = (cols, h)
                ratio = np.linalg.norm(x) / np.linalg.norm(yv)
                resid = np.linalg.norm(Bm @ x - yv) / np.linalg.norm(yv)
                Rres = np.linalg.norm(Bm @ X - QV, 2)
                print(f"Mt={Mt:4d} s={s:5.3f} gamma={gam:3.1f}  C(Mt) = {Cn:8.4f}   |h|_(s/g)/|y|_s = {ratio:8.4f}"
                      f"   min sv {S.min():.1e}, next {np.sort(S)[1]:.3f}   Galerkin residual: datum {resid:.1e},"
                      f" worst {Rres:.1e}   t={time.time()-t0:.0f}s")
        sys.stdout.flush()
    for s in [0.02, 0.04]:
        for gam in [1.2, 1.5, 2.0]:
            colsL, hL = sols[(Mts[-1], s, gam)]
            wL = np.exp(s / gam * np.abs(colsL))
            for Mt in Mts[:-1]:
                cols, h = sols[(Mt, s, gam)]
                hp = np.zeros_like(hL)
                hp[np.isin(colsL, cols)] = h
                print(f"s={s:5.3f} gamma={gam:3.1f}  |h_Mt - h_{Mts[-1]}|_(s/g) / |h_{Mts[-1]}|_(s/g) at Mt={Mt}: "
                      f"{np.linalg.norm(wL * (hp - hL)) / np.linalg.norm(wL * hL):.2e}")


def main_fin():
    """(Fin) of constructor_G.md section 3.2, float64 only: sigma_2 and the approximate-Galerkin constant at level N0 = 1000."""
    t0 = time.time()
    N0 = 1000
    rows, cols, J = jac(N0)
    Q = data_basis(rows, N0 // 2)
    print(f"# {fn}  NG={NG}  (Fin) at N0={N0}: rows {rows.size}, unknowns {cols.size}")
    for s in [0.0, 0.006, 0.012, 0.018, 0.024]:
        for gam in [1.2, 1.5, 2.0]:
            wr = np.exp(s * np.abs(rows))
            wc = np.exp(-s / gam * np.abs(cols))
            Bm = (wr[:, None] * J) * wc[None, :]
            U_, S, Vh = np.linalg.svd(Bm, full_matrices=False)
            QV, _ = np.linalg.qr(wr[:, None] * Q)
            keep = np.ones(S.size, bool)
            keep[np.argmin(S)] = False
            Cn = np.linalg.norm((U_[:, keep].conj().T @ QV) / S[keep][:, None], 2)
            Ss = np.sort(S)
            print(f"s={s:5.3f} gamma={gam:3.1f}  sigma_1 = {Ss[0]:.2e}  sigma_2 = {Ss[1]:.4f}  sigma_3 = {Ss[2]:.4f}"
                  f"  C_N0 = {Cn:.4f}   t={time.time()-t0:.0f}s")
            if s == 0.0:
                break
        sys.stdout.flush()


def main():
    t0 = time.time()
    print(f"# {fn}  NG={NG}  max|r-1|={np.max(np.abs(r - 1)):.4f}")
    print("# columns: Mt  s  gamma  C(s,gamma) = best right-inverse norm W-data(|m'|<=Mt/2) -> X_{s/gamma} (weighted l2)"
          "   sv_min(B on data)")
    for Mt in [250, 500, 1000, 1500]:
        rows, cols, J = jac(Mt)
        Q = data_basis(rows, Mt // 2)
        for s in [0.0, 0.005, 0.01, 0.02, 0.04]:
            if s * Mt > 32:
                continue
            for gam in [1.5, 2.0, 3.0]:
                if s == 0.0 and gam != 1.5:
                    continue
                wr = np.exp(s * np.abs(rows))
                wc = np.exp(-s / gam * np.abs(cols))
                Bm = (wr[:, None] * J) * wc[None, :]
                U, S, Vh = np.linalg.svd(Bm, full_matrices=False)
                QV, _ = np.linalg.qr(wr[:, None] * Q)
                # drop the (exact) cokernel direction: the smallest singular value, orthogonal to the data space
                keep = np.ones(S.size, bool)
                keep[np.argmin(S)] = False
                Mx = (U[:, keep].conj().T @ QV) / S[keep][:, None]
                Cn = np.linalg.norm(Mx, 2)
                print(f"{Mt:5d} {s:6.3f} {gam:4.1f}  C = {Cn:10.4e}   (smallest sv {S.min():.2e}, next {np.sort(S)[1]:.3e},"
                      f" overlap of dropped vector with data {np.linalg.norm(U[:, ~keep].conj().T @ QV):.1e})  t={time.time()-t0:.0f}s")
        sys.stdout.flush()


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "full":
        main_full()
    elif len(sys.argv) > 2 and sys.argv[2] == "diag":
        main_diag()
    elif len(sys.argv) > 2 and sys.argv[2] == "conv":
        main_conv()
    elif len(sys.argv) > 2 and sys.argv[2] == "fin":
        main_fin()
    else:
        main()
