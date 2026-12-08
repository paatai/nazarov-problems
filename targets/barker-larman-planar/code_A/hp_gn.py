"""Phase 2, evidence only [numerical]: residual of the truncated free-w problem versus truncation M, in high precision.

Unknowns: c_0, c_4, c_6, ..., c_M of rho = sum c_k cos k phi (c_2 = delta fixed).  Equations: the cosine coefficients
ell_m', m' = 2 mod 4, m' <= 4M, of ell_K (they are the Fourier coefficients of ell_K - ell_{RK} up to a factor 2).
Levenberg-Marquardt with the exact Jacobian d ell(theta)/d c_k = rho(a) cos(k a)/g_phi(a) - rho(b) cos(k b)/g_phi(b),
from implicit differentiation of g(phi, theta) = rho(phi) cos(phi - theta) - 1 = 0 at the chord ends a < theta < b.
Quadrature: midpoint rule with 4M nodes on (0, pi/2) (ell is even and pi-periodic), exact up to aliasing from modes 16M.
With --fixedw (first argument) the control problem of the same class is solved instead: c_{4j+2} = 0 for j >= 1, so the
R-odd part of rho is exactly delta cos 2 phi, and only c_0, c_4, c_8, ... are unknown.
Usage: python hp_gn.py [--fixedw] coeffs.{npy|txt} prec_bits iters M1 M2 ...   (.txt: lines "k c_k", as written below)
"""
import sys
import time
import numpy as np
from flint import arb, arb_mat, ctx

fixedw = sys.argv[1] == "--fixedw"
if fixedw:
    sys.argv.pop(1)
ctx.prec = int(sys.argv[2])
iters = int(sys.argv[3])
Ms = [int(x) for x in sys.argv[4:]]
if sys.argv[1].endswith(".txt"):
    c = {int(p[0]): arb(p[1]) for p in (ln.split() for ln in open(sys.argv[1]) if not ln.startswith("#")) if len(p) == 2}
else:
    c_in = np.load(sys.argv[1]).astype(float)
    c = {k: arb(float(c_in[k])) for k in range(0, len(c_in), 2)}
if fixedw:
    c = {k: (v if k % 4 == 0 or k == 2 else arb(0)) for k, v in c.items()}
PI = arb.pi()
tol = arb(2) ** (-ctx.prec + 12)


def cs_even(phi, K):
    c2, s2 = (2 * phi).cos(), (2 * phi).sin()
    C, S = [arb(1), c2], [arb(0), s2]
    for _ in range(2, K // 2 + 1):
        C.append(2 * c2 * C[-1] - C[-2])
        S.append(2 * c2 * S[-1] - S[-2])
    return C, S


def rho_d(cc, phi, K):
    C, S = cs_even(phi, K)
    r = sum((cc[2 * i] * C[i] for i in range(K // 2 + 1)), arb(0))
    rp = -sum((2 * i * cc[2 * i] * S[i] for i in range(1, K // 2 + 1)), arb(0))
    return r, rp, C


def root(cc, phi, th, K):
    for _ in range(60):
        r, rp, _C = rho_d(cc, phi, K)
        g = r * (phi - th).cos() - 1
        gp = rp * (phi - th).cos() - r * (phi - th).sin()
        st = g / gp
        phi = (phi - st).mid()
        if abs(st) < tol:
            break
    r, rp, C = rho_d(cc, phi, K)
    gp = rp * (phi - th).cos() - r * (phi - th).sin()
    return phi, r, gp, C


def float_roots(cc, th, K):
    """Chord ends in binary64 by bisection: g > 0 at theta and g = -1 at theta -/+ pi/2, and the root is unique on each side."""
    cf = np.array([float(cc[k].mid()) for k in range(0, K + 1, 2)])
    kk = np.arange(0, K + 1, 2)
    tf = np.array([float(t.mid()) for t in th])
    g = lambda p: (np.cos(np.outer(p, kk)) @ cf) * np.cos(p - tf) - 1
    out = []
    for side in (-1, 1):
        lo, hi = tf.copy(), tf + side * np.pi / 2
        for _ in range(60):
            mid = (lo + hi) / 2
            pos = g(mid) > 0
            lo, hi = np.where(pos, mid, lo), np.where(pos, hi, mid)
        out.append((lo + hi) / 2)
    return [(arb(a), arb(b)) for a, b in zip(out[0], out[1])]


def evaluate(cc, roots, th, Cm, ks, K, jac=True):
    ell, Jrows, newroots = [], [], []
    for j, t in enumerate(th):
        a, ra, gpa, Ca = root(cc, roots[j][0], t, K)
        b, rb, gpb, Cb = root(cc, roots[j][1], t, K)
        newroots.append((a, b))
        ell.append((t - a).tan() + (b - t).tan())
        if jac:
            Jrows.append([ra * Ca[k // 2] / gpa - rb * Cb[k // 2] / gpb for k in ks])
    Fh = Cm * arb_mat([[e] for e in ell])
    res2 = sum((Fh[i, 0] ** 2 for i in range(Fh.nrows())), arb(0))
    resmax = max(abs(float(Fh[i, 0].mid())) for i in range(Fh.nrows()))
    JF = Cm * arb_mat(Jrows) if jac else None
    return Fh, JF, newroots, res2, resmax


out = []
roots = None
for M in Ms:
    for k in range(0, M + 1, 2):
        c.setdefault(k, arb(0))
    ks = [0] + list(range(4, M + 1, 4 if fixedw else 2))
    G = 4 * M
    th = [PI * (2 * j + 1) / (4 * G) for j in range(G)]
    meq = list(range(2, 4 * M + 1, 4))
    Cm = arb_mat([[(2 * (m * t).cos() / G) for t in th] for m in meq])
    roots = float_roots(c, th, M)
    t0 = time.time()
    Fh, JF, roots, res2, resmax = evaluate(c, roots, th, Cm, ks, M)
    lam = arb(10) ** -30
    hist = [resmax]
    print(f"M={M} it=0 max|ell_m'| (m'=2 mod 4, m'<={4*M}) = {resmax:.4e}", flush=True)
    for it in range(1, iters + 1):
        JT = JF.transpose()
        N = JT * JF
        g = -(JT * Fh)
        n = len(ks)
        accepted = False
        for _ in range(12):
            d = (N + lam * arb_mat([[1 if i == j else 0 for j in range(n)] for i in range(n)])).solve(g, algorithm="approx")
            ct = dict(c)
            for i, k in enumerate(ks):
                ct[k] = (c[k] + d[i, 0]).mid()
            Fh_t, JF_t, roots_t, res2_t, resmax_t = evaluate(ct, roots, th, Cm, ks, M)
            if res2_t < res2:
                c, Fh, JF, roots, res2, resmax = ct, Fh_t, JF_t, roots_t, res2_t, resmax_t
                lam = lam / 10
                accepted = True
                break
            lam = lam * 100
        Jn = np.array([[float(JF[i, j].mid()) for j in range(n)] for i in range(len(meq))])
        sv = np.linalg.svd(Jn, compute_uv=False)
        hist.append(resmax)
        print(f"M={M} it={it} max|ell_m'| = {resmax:.4e}  l2 = {float(res2.sqrt().mid()):.4e}  lambda={float(lam.mid()):.1e}"
              f"  sigma(J) in [{sv[-1]:.1e}, {sv[0]:.1e}]  ({time.time()-t0:.0f}s)", flush=True)
        if not accepted or (it >= 4 and hist[-1] > 0.9 * hist[-4]):
            break
    Gf = 4 * G
    thf = [PI * (2 * j + 1) / (4 * Gf) for j in range(Gf)]
    ellf = []
    for t, (a0, b0) in zip(thf, float_roots(c, thf, M)):
        a = root(c, a0, t, M)[0]
        b = root(c, b0, t, M)[0]
        assert 0 < float((t - a).mid()) < np.pi / 2 and 0 < float((b - t).mid()) < np.pi / 2
        ellf.append((t - a).tan() + (b - t).tan())
    supF = max(abs(float((ellf[j] - ellf[Gf - 1 - j]).mid())) / 2 for j in range(Gf))
    out.append((M, hist[-1], supF))
    print(f"# M={M}: final max|ell_m'| (m'<={4*M}) {hist[-1]:.4e};  max over {Gf} fine nodes of |ell_K - ell_RK|/2 = {supF:.4e}")
    print(f"# M={M}: |c_k|: " + " ".join(f"{k}:{abs(float(c[k].mid())):.1e}" for k in range(0, M + 1, 4)), flush=True)
    tag = "hp_gn_fixedw_coeffs" if fixedw else "hp_gn_coeffs"
    with open(f"{tag}_d{float(c[2].mid()):g}_M{M}.txt", "w") as fo:
        fo.write(f"# rho = sum_k c_k cos(k phi); Levenberg-Marquardt LSQ solution, {ctx.prec}-bit arithmetic, M={M}\n")
        fo.write(f"# max|ell_m'| (m'=2 mod 4, m'<={4*M}) = {hist[-1]:.4e}; fine-grid max|ell_K-ell_RK|/2 = {supF:.4e}\n")
        for k in range(0, M + 1, 2):
            fo.write(f"{k} {c[k].mid().str(int(ctx.prec * 0.29), radius=False)}\n")
print("# summary (M, final max|ell_m'|, fine-grid max |F|):", " ".join(f"({M},{a:.2e},{s:.2e})" for M, a, s in out))
