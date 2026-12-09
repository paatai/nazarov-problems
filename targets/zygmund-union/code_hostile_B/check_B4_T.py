"""Hostile audit B: numerical checks of the block structure (B4) and of Lemma T(b) (constructor_B.md).

B4: random test-case pair (A Sidon, B = {a + i(a)}, R(B) <= 2, disjoint), random E (union of grid cells, exact chi^).
    (1) X_E^* X_E = sum_d X^(d)* X^(d);  (2) ||Y_d||_HS^2 <= m(1-m);  (3) ||sum_d chi^(d) J_d|| <= s(E);
    (4) #{j : sigma_j(X_E) > m - delta} <= #I m(1-m) / (beta(m) - delta)^2.
T(b): Lambda~ in [0, N1) x Z, M > 4 pi N1 #Lambda~ / eps.  For E a union of cells of a grid of size G = q M, Etilde is
    the set of the proof, and its 2D Fourier coefficients are computed in closed form.  Check
    || Gram_T(E, phi_M Lambda~) - Gram_T2(Etilde, Lambda~) || <= eps  and  mu(Etilde) = mu(E).
"""
import math
from collections import Counter
import numpy as np

rng = np.random.default_rng(5)


def R(S):
    c = Counter(x - y for x in S for y in S if x != y)
    return max(c.values()) if c else 0


def cell_hat(mask, G, r):
    """chi_E^(r) for E = union of cells [i/G, (i+1)/G) with mask[i], integer r (array)."""
    i = np.nonzero(mask)[0].astype(float)
    r = np.asarray(r, dtype=float)
    out = np.empty(r.shape, dtype=complex)
    z = r == 0
    out[z] = mask.sum() / G
    rr = r[~z][:, None]
    out[~z] = np.sum(np.exp(-2j * np.pi * rr * i[None, :] / G), axis=1) * (1 - np.exp(-2j * np.pi * r[~z] / G)) / (
        2j * np.pi * r[~z])
    return out


# ---------------- B4 ----------------
print("B4 block structure checks")
for trial in range(5):
    A = []
    while len(A) < 14:
        x = int(rng.integers(0, 400))
        if x not in A and R(A + [x]) <= 1:
            A.append(x)
    B, disp = [], []
    for a in A:
        for _ in range(1000):
            d = int(rng.integers(1, 30))
            b = a + d
            if b not in A and b not in B and R(B + [b]) <= 2:
                B.append(b)
                disp.append(d)
                break
        else:
            raise RuntimeError
    A, B, disp = np.array(A), np.array(B), np.array(disp)
    G = 4096
    m_cells = G // 4
    mask = np.zeros(G, dtype=bool)
    mask[rng.choice(G, m_cells, replace=False)] = True
    m = mask.sum() / G
    X = cell_hat(mask, G, (B[:, None] - A[None, :]).ravel()).reshape(len(B), len(A))   # <X e_a, e_b> = chi^(b - a)
    I = sorted(set(disp.tolist()))
    S1 = X.conj().T @ X
    S2 = sum(X[disp == d].conj().T @ X[disp == d] for d in I)
    J = np.zeros_like(X)
    for jb, (a, d) in enumerate(zip(A, disp)):
        ja = int(np.nonzero(A == a)[0][0])
        J[jb, ja] = X[jb, ja]
    Y = X - J
    hs = max(float(np.sum(np.abs(Y[disp == d]) ** 2)) for d in I)
    rs = np.arange(1, 4 * G)
    sE = float(np.max(np.abs(cell_hat(mask, G, rs))))
    sv = np.linalg.svd(X, compute_uv=False)
    beta = m - math.sin(math.pi * m) / math.pi
    delta = beta / 2
    cnt = int(np.sum(sv > m - delta))
    bnd = len(I) * m * (1 - m) / (beta - delta) ** 2
    print("  #A=%d #I=%d R(A)=%d R(B)=%d | ||X*X - sum|X^(d)|^2|| = %.1e | max_d ||Y_d||_HS^2 = %.4f <= m(1-m) = %.4f |"
          " ||J|| = %.4f <= s(E) = %.4f | #sigma > m - delta = %d <= %.1f" % (
              len(A), len(I), R(A.tolist()), R(B.tolist()), np.max(np.abs(S1 - S2)), hs, m * (1 - m),
              np.linalg.norm(J, 2), sE, cnt, bnd))

# ---------------- Lemma T(b) ----------------
print("Lemma T(b) two-scale checks (E random cells / arc / comb aligned with scale 1/M / comb in an arc)")
for trial in range(8):
    N1 = 3
    pts = set()
    while len(pts) < 5:
        pts.add((int(rng.integers(0, N1)), int(rng.integers(-3, 4))))
    Lt = np.array(sorted(pts))
    eps = 0.5
    M = int(4 * math.pi * N1 * len(Lt) / eps) + 1
    q = 8
    G = q * M
    kind = trial % 4
    if kind == 0:
        mask = rng.random(G) < 0.3
    elif kind == 1:
        mask = np.arange(G) < int(0.3 * G)
    elif kind == 2:
        mask = (np.arange(G) % q) < q // 2 - 1
    else:
        mask = ((np.arange(G) % q) < q // 2) & (np.arange(G) < int(0.6 * G))
    phi = Lt[:, 0] + M * Lt[:, 1]
    assert len(set(phi.tolist())) == len(phi)
    G1 = cell_hat(mask, G, (phi[None, :] - phi[:, None]).ravel()).reshape(len(phi), len(phi))
    # Etilde: for u in [s/q, (s+1)/q) the x1-cells [(j+u)/M, (j+u+1)/M) with cell jq+s in E
    K = Lt[None, :, :] - Lt[:, None, :]   # k = n' - n, entry <T e_n, e_n'> = chi^(n' - n)
    G2 = np.zeros((len(Lt), len(Lt)), dtype=complex)
    for a in range(len(Lt)):
        for b in range(len(Lt)):
            k1, k2 = int(K[a, b, 0]), int(K[a, b, 1])
            tot = 0j
            for s in range(q):
                js = np.nonzero(mask[s::q])[0]          # cells j*q + s
                if len(js) == 0:
                    continue
                # int_{s/q}^{(s+1)/q} [int_{(j+u)/M}^{(j+u+1)/M} e(-k1 x) dx] e(-k2 u) du
                if k1 == 0:
                    inner_j = np.full(len(js), 1.0 / M, dtype=complex)
                    w = -k2
                else:
                    inner_j = np.exp(-2j * np.pi * k1 * js / M) * (1 - np.exp(-2j * np.pi * k1 / M)) / (2j * np.pi * k1)
                    w = -k1 / M - k2
                lo, hi = s / q, (s + 1) / q
                uint = (hi - lo) if abs(w) < 1e-15 else (np.exp(2j * np.pi * w * hi) - np.exp(2j * np.pi * w * lo)) / (
                    2j * np.pi * w)
                tot += np.sum(inner_j) * uint
            G2[a, b] = tot
    diff = np.linalg.norm(G1 - G2, 2)
    print("  #L~=%d N1=%d M=%d: mu(E)=%.6f mu(Etilde)=%.6f | ||Gram_T - Gram_T2|| = %.3e <= eps = %.2f (sharper 2 pi N1 #L/M = %.3f)" % (
        len(Lt), N1, M, mask.mean(), G2[0, 0].real, diff, eps, 2 * math.pi * N1 * len(Lt) / M))
