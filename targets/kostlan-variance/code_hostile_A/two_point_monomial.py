"""Hostile audit A, check (a): explicit monomial-basis computation for the Kostlan ensemble.

Independent of code_A: builds Y_alpha(x) = (n!/alpha!)^(1/2) n^(-n/2) x^alpha on the sphere of radius sqrt(n)
in R^(m+1), differentiates the monomials exactly, and computes
  (1) A = Cov U(p), B = Cov(U(p), U(q)), S = A - B^T A^{-1} B in random tangent frames, and compares the spectrum
      of S with the closed forms of Lemma 6.1 (sigma_pm of S_2 and tau = 1 - cos^(2n-2) theta);
  (2) the one-point covariance of (f, grad f, Hess f) at p (F1, F2) and its conditional law given U(p) = 0;
  (3) the smallest singular value of the stacked (2m+2) x D matrix [M(p); M(q)] (non-degeneracy (ND_n)).
Run: nice -n 10 python3 two_point_monomial.py   (single-threaded BLAS recommended)
"""
import itertools
import math
import numpy as np

rng = np.random.default_rng(20261220)


def multi_indices(n, m):
    out = []
    for c in itertools.combinations(range(n + m), m):
        prev, a = -1, []
        for ci in c:
            a.append(ci - prev - 1)
            prev = ci
        a.append(n + m - 1 - prev)
        out.append(a)
    return np.array(out, dtype=int)


def coeffs(n, al):
    lg = math.lgamma(n + 1) - np.array([sum(math.lgamma(k + 1) for k in a) for a in al])
    return np.exp(0.5 * lg - 0.5 * n * math.log(n))


def jets(x, n, al, c):
    """Return Y(x) (D,), ambient gradient (m+1, D) and ambient Hessian (m+1, m+1, D) of the Y_alpha at x."""
    d = len(x)
    pw = np.ones((d, n + 1))
    for i in range(d):
        for k in range(1, n + 1):
            pw[i, k] = pw[i, k - 1] * x[i]

    def mono(shift):
        e = al - shift
        ok = np.all(e >= 0, axis=1)
        val = np.ones(len(al))
        for i in range(d):
            val *= pw[i, np.clip(e[:, i], 0, n)]
        return np.where(ok, val, 0.0)

    Y = c * mono(np.zeros(d, dtype=int))
    G = np.zeros((d, len(al)))
    H = np.zeros((d, d, len(al)))
    for i in range(d):
        ei = np.zeros(d, dtype=int); ei[i] = 1
        G[i] = c * al[:, i] * mono(ei)
        for j in range(d):
            ej = np.zeros(d, dtype=int); ej[j] = 1
            fac = al[:, i] * (al[:, j] - (1 if i == j else 0))
            H[i, j] = c * fac * mono(ei + ej)
    return Y, G, H


def tangent_frame(x):
    d = len(x)
    Q, _ = np.linalg.qr(np.column_stack([x / np.linalg.norm(x), rng.standard_normal((d, d - 1))]))
    return Q[:, 1:].T  # rows: orthonormal tangent vectors (random frame)


def U_rows(x, n, al, c, frame):
    Y, G, H = jets(x, n, al, c)
    rows = [Y] + [frame[i] @ G for i in range(len(frame))]
    return np.array(rows), Y, G, H


def riem_hessian(x, G, H, frame):
    R2 = x @ x
    radial = (x @ G) / R2  # (x . grad Y)/R^2, one value per basis element
    m = len(frame)
    out = np.zeros((m, m, G.shape[1]))
    for a in range(m):
        for b in range(m):
            out[a, b] = np.einsum('i,j,ijk->k', frame[a], frame[b], H) - radial * (frame[a] @ frame[b])
    return out


def closed_form_spectrum(n, m, rho):
    th = rho / math.sqrt(n)
    cs, sn = math.cos(th), math.sin(th)
    k = cs ** n
    k1 = -math.sqrt(n) * sn * cs ** (n - 1)
    k2 = (n - 1) * sn ** 2 * cs ** (n - 2) - cs ** n
    S2 = np.array([[1 - k * k - k1 * k1, -k1 * (k + k2)], [-k1 * (k + k2), 1 - k1 * k1 - k2 * k2]])
    tau = 1 - cs ** (2 * n - 2)
    return np.sort(np.concatenate([np.linalg.eigvalsh(S2), [tau] * (m - 1)]))


def point_at_distance(p, rho, n):
    th = rho / math.sqrt(n)
    u = rng.standard_normal(len(p)); u -= (u @ p) / (p @ p) * p; u /= np.linalg.norm(u)
    return math.cos(th) * p + math.sqrt(n) * math.sin(th) * u


def main():
    print("(1) spectrum of S from monomials vs closed form (Lemma 6.1); A = I check")
    worst_spec, worst_A = 0.0, 0.0
    for m in (2, 3, 4):
        for n in (3, 4, 5, 7, 10, 16):
            if m == 4 and n > 10:
                continue
            al = multi_indices(n, m); c = coeffs(n, al)
            for rho in (0.05, 0.3, 0.9, 1.7, 3.0, 0.5 * math.pi * math.sqrt(n), math.pi * math.sqrt(n) - 0.4):
                p = rng.standard_normal(m + 1); p *= math.sqrt(n) / np.linalg.norm(p)
                q = point_at_distance(p, rho, n)
                Mp, *_ = U_rows(p, n, al, c, tangent_frame(p))
                Mq, *_ = U_rows(q, n, al, c, tangent_frame(q))
                A = Mp @ Mp.T; B = Mp @ Mq.T
                S = Mq @ Mq.T - B.T @ np.linalg.solve(A, B)
                ev = np.sort(np.linalg.eigvalsh((S + S.T) / 2))
                cf = closed_form_spectrum(n, m, rho)
                worst_spec = max(worst_spec, np.max(np.abs(ev - cf)))
                worst_A = max(worst_A, np.max(np.abs(A - np.eye(m + 1))))
    print(f"   m=2,3,4; n in 3..16; 7 distances each: max |spec(S) - closed form| = {worst_spec:.1e}, max |A - I| = {worst_A:.1e}")

    print("(2) one-point covariance of (f, grad f, Hess f) at p, and conditional law given U(p)=0")
    for m in (2, 3):
        for n in (3, 5, 10, 16):
            al = multi_indices(n, m); c = coeffs(n, al)
            p = rng.standard_normal(m + 1); p *= math.sqrt(n) / np.linalg.norm(p)
            fr = tangent_frame(p)
            Mp, Y, G, H = U_rows(p, n, al, c, fr)
            Hs = riem_hessian(p, G, H, fr)
            iu = [(a, b) for a in range(m) for b in range(a, m)]
            Hrows = np.array([Hs[a, b] for a, b in iu])
            V = np.vstack([Mp, Hrows])
            C = V @ V.T
            nU = m + 1
            CHH, CHU, CUU = C[nU:, nU:], C[nU:, :nU], C[:nU, :nU]
            Ccond = CHH - CHU @ np.linalg.solve(CUU, CHU.T)
            di = [i for i, (a, b) in enumerate(iu) if a == b]
            od = [i for i, (a, b) in enumerate(iu) if a != b]
            varHd = np.diag(CHH)[di]; varHo = np.diag(CHH)[od]
            covHdd = [CHH[i, j] for i in di for j in di if i < j]
            covHf = CHU[di, 0]; covHgrad = CHU[:, 1:]
            print(f"   m={m} n={n:2d}: Var H_aa={np.round(varHd, 12)} (3-2/n={3 - 2 / n:.12f}); Var H_ab={np.round(varHo, 12)} (1-1/n={1 - 1 / n:.12f});"
                  f" Cov(H_aa,H_bb)={np.round(covHdd, 12)}; Cov(H_aa,f)={np.round(covHf, 12)}; max|Cov(H,grad f)|={np.max(np.abs(covHgrad)):.1e}")
            cd = np.diag(Ccond)[di]; co = np.diag(Ccond)[od]
            cdd = [Ccond[i, j] for i in di for j in di if i < j]
            offmax = max([abs(Ccond[i, j]) for i in range(len(iu)) for j in range(len(iu)) if i != j and not (i in di and j in di)] + [0])
            print(f"          given U(p)=0: Var H_aa={np.round(cd, 12)} (2(1-1/n)={2 * (1 - 1 / n):.12f}); Var H_ab={np.round(co, 12)};"
                  f" Cov(H_aa,H_bb)={np.round(cdd, 12)}; other covariances max {offmax:.1e}  -> sqrt(1-1/n) GOE")

    print("(3) smallest singular value of [M(p); M(q)] (2m+2 rows), i.e. sqrt(lambda_min(Sigma_1)); positive = (ND_n)")
    for m in (2, 3):
        for n in (3, 4, 5, 6, 8, 12):
            al = multi_indices(n, m); c = coeffs(n, al)
            vals = []
            for rho in np.concatenate([[0.2, 0.5], np.linspace(1, math.pi * math.sqrt(n) - 1, 9), [math.pi * math.sqrt(n) - 0.5, math.pi * math.sqrt(n) - 0.2]]):
                p = rng.standard_normal(m + 1); p *= math.sqrt(n) / np.linalg.norm(p)
                q = point_at_distance(p, rho, n)
                Mp, *_ = U_rows(p, n, al, c, tangent_frame(p))
                Mq, *_ = U_rows(q, n, al, c, tangent_frame(q))
                sv = np.linalg.svd(np.vstack([Mp, Mq]), compute_uv=False)
                vals.append(sv[-1])
            print(f"   m={m} n={n:2d}: min singular value over 13 distances in [0.2, pi sqrt(n)-0.2] = {min(vals):.3e}")
    n, m = 2, 2
    al = multi_indices(n, m); c = coeffs(n, al)
    p = np.array([0, 0, math.sqrt(2.0)]); q = point_at_distance(p, 0.5 * math.pi * math.sqrt(2.0), 2)
    Mp, *_ = U_rows(p, n, al, c, tangent_frame(p)); Mq, *_ = U_rows(q, n, al, c, tangent_frame(q))
    sv = np.linalg.svd(np.vstack([Mp, Mq]), compute_uv=False)
    print(f"   control n=2, m=2 at rho = pi sqrt(n)/2: D={len(al)} = 2m+2, singular values {np.round(sv, 6)} (rank 5 < 6: (ND_n) fails for n=2, as expected)")


if __name__ == "__main__":
    main()
