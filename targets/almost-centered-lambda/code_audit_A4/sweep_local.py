# Curated by Paata Ivanisvili
# Audit of constructor_A4.md, Sections 4-6: the LOCAL extremal problem behind Lemma 4 / (6.1), in the plane.
# K_1 = v+K, K_0 = (1-lam)K.  For harmonic F on K_1 put
#   S(lam) = sup { avg_{K_1} F - avg_{K_0} F : avg_{K_1} (F - avg F)^2 <= 1 }.
# If A_1 F(v) - F(0) <= S*osc_2 and the concavity gain is c*osc_2^2, the excess is S^2/(4c).
# Prediction of the file: S^2 ~ lam^2 for a smooth body, S^2 <~ lam^2 log(1/lam) for a polygon.
# (Harmonic functions are the case mu = 0; this gives a LOWER bound for the local problem over superharmonic F.)
# Square: least squares in the span of Re/Im z^k and Re/Im (z-p)^{-1}, poles p clustering exponentially at the corners
# outside K_1; graded Gauss-Legendre tensor grid.  Disc: exact, avg_{K_1}F - avg_{K_0}F = F(v)-F(0).
import numpy as np


def graded(a, b, levels, m):
    x, w = np.polynomial.legendre.leggauss(m)
    c, h = (a + b) / 2, (b - a) / 2
    br = np.concatenate([[0], 2.0 ** np.arange(-levels, 1)])          # distances from the end point, relative to h
    X, W = [], []
    for lo, hi in zip(br[:-1], br[1:]):
        t = (lo + hi) / 2 + (hi - lo) / 2 * x
        X += [a + h * t, b - h * t]
        W += [h * (hi - lo) / 2 * w] * 2
    return np.concatenate(X), np.concatenate(W)


def basis(z, centre, npol, poles):
    f = [((z - centre) / 1.5) ** k for k in range(npol + 1)] + [abs(p - q) / (z - p) for p, q in poles]
    f = np.array(f)
    return np.vstack([f.real, f.imag[1:]])


def square(lam, v, levels=22, m=6, npol=14, npoles=34):
    vv = lam * np.array(v)
    c = complex(*vv)
    corners = [c + s1 + 1j * s2 for s1 in (-1, 1) for s2 in (-1, 1)]
    poles = [(q + 2.0 * np.exp(-0.42 * j) * (q - c) / abs(q - c), q) for q in corners for j in range(npoles)]
    x, wx = graded(vv[0] - 1, vv[0] + 1, levels, m)
    y, wy = graded(vv[1] - 1, vv[1] + 1, levels, m)
    X, Y = np.meshgrid(x, y, indexing="ij")
    W = np.outer(wx, wy).ravel() / 4
    A = basis((X + 1j * Y).ravel(), c, npol, poles)
    x0, w0 = graded(-(1 - lam), 1 - lam, levels, m)       # graded as well: the poles are at distance ~lam from the corners of K_0
    X0, Y0 = np.meshgrid(x0, x0, indexing="ij")
    A0 = basis((X0 + 1j * Y0).ravel(), c, npol, poles) @ (np.outer(w0, w0).ravel() / (4 * (1 - lam) ** 2))
    m1 = A @ W
    ell = m1 - A0
    U = (A - m1[:, None]) * np.sqrt(W)
    nrm = np.sqrt((U ** 2).sum(1))
    keep = nrm > 1e-14
    U, ell = U[keep] / nrm[keep, None], ell[keep] / nrm[keep]
    s, Q = np.linalg.eigh(U @ U.T)
    g = s > 1e-11 * s.max()
    return float((((Q[:, g].T @ ell) ** 2) / s[g]).sum())


def disc(lam):                                       # sup of F(v)-F(0) over harmonic F, mean zero part, |v| = lam, disc centred at v
    # F = sum_k a_k Re((z-v)^k), avg over the disc of Re(.)^2 = 1/(2(k+1)); F(0)-F(v) = sum a_k (-lam)^k
    k = np.arange(1, 400)
    return float((lam ** (2 * k) * 2 * (k + 1)).sum())


if __name__ == "__main__":
    print("   lam      disc S^2/lam^2 |  square v=(1,0)lam: S^2/lam^2   v=(1,1)lam: S^2/lam^2   v=(1,.4)lam")
    rows = []
    for lam in (0.2, 0.1, 0.03, 0.01, 0.003, 0.001, 0.0003, 0.0001):
        r = [square(lam, v) / lam ** 2 for v in ((1, 0), (1, 1), (1, 0.4))]
        rows.append((lam, *r))
        print("%8.4f   %10.4f      |  %14.4f        %14.4f        %14.4f" % (lam, disc(lam) / lam ** 2, *r), flush=True)
    R = np.array(rows)[2:]
    L = np.log(1 / R[:, 0])
    for j, nm in enumerate(("(1,0)", "(1,1)", "(1,.4)")):
        sl, ic = np.polyfit(L, R[:, j + 1], 1)
        print("square v=%s: S^2/lam^2 ~ %.3f*log(1/lam) + %.3f, max residual %.3f" % (nm, sl, ic, np.abs(sl * L + ic - R[:, j + 1]).max()))
    for lam in (1e-2, 1e-3, 1e-4):
        print("resolution check, v=(1,1), lam=%.0e: standard %.4f, finer (levels 26, m 8, npol 18, 42 poles) %.4f" % (lam, square(lam, (1, 1)) / lam ** 2, square(lam, (1, 1), levels=26, m=8, npol=18, npoles=42) / lam ** 2), flush=True)
