"""Independent numerical sanity checks for the hostile audit of constructor_B.md (nodal-concentration-bf).

Each check targets an elementary inequality or count used in a [proved] claim. None of them is needed for the
audit verdicts (all the inequalities are also checked by hand in audit_hostile_B.md); they guard against slips.

  (1) Gershgorin row sums: Proposition E (4-separated points) and Proposition J (gamma), D_0 >= 2*sqrt2*(L+2)+20.
  (2) Proposition J, Step 1: 2(d-2)^2 < k for d = ceil(sqrt(k)/2)+2 and all 24 <= k <= 10^6;
      Theorem 10.2: 2*floor(sqrt(k)/2)^2 <= k/2.
  (3) (B3)/(B3'): sum_{n>=d}(n+1)q^n equals q^d[(d+1)/(1-q)+q/(1-q)^2] and is <= 2(d+2)q^d for q <= 1/2.
  (4) Lemma H: 1/sqrt2 - sqrt2/4 >= 0.35.
  (5) Theorem B' (iii): an edge of the lattice hZ^2 (h <= 1/2) meets at most 4 squares Q_j^{+2} = Lambda(sj, s+4), s even >= 8.
  (6) Proposition 3.1: independent count of the ovals of u_K inside U = [0,1]^2 (sign changes of sin(Ky)-1/2 on a fine grid),
      compared with ceil((K-5pi/6)/(2pi)) and with the claimed lower bound K/(2pi)-1/2, for many K including borderline ones.
  (7) Lemma T (i),(ii): random smooth fields on Q = [-1,1]^2 (Gaussian spectrum of scale 2 and 3), least-squares polynomial
      fits P of degree m = 4, 8, 12, 16, tau = 1.05 * max_grid |u-P|; check N(u;Q) <= #extrema and
      N(u;Q) <= 2(m-1)^2 + E_{2 tau}(u;Q). This is a sanity check only: 2(m-1)^2 is far from tight for random fields.

Run: python3 checks_B.py  (a few minutes); output in checks_B_output.txt.
"""

import math

import numpy as np
from scipy import ndimage


def check_gershgorin():
    s_e = sum(3 * (l + 3) * math.exp(-l * l / 2) for l in range(4, 200))
    print(f"(1a) Prop E: sum_(l>=4) 3(l+3)e^(-l^2/2) = {s_e:.3e}  (< 1/2: {s_e < 0.5})")
    # Prop J (gamma): worst case is a dense packing of D_0-separated centres; use a triangular lattice of spacing D_0.
    worst = 0.0
    for L in (1.0, 5.0, 12.0, 40.0):
        D0 = 2 * math.sqrt(2) * (L + 2) + 20
        tot = 0.0
        for a in range(-40, 41):
            for b in range(-40, 41):
                if a == 0 and b == 0:
                    continue
                x = D0 * (a + b / 2)
                y = D0 * b * math.sqrt(3) / 2
                r = math.hypot(x, y)
                tot += math.exp(-((r / 2 + 10) ** 2) / 4)
        worst = max(worst, 6 * tot)
    print(f"(1b) Prop J (gamma): max over L of 6*sum exp(-(|c-c'|/2+10)^2/4) = {worst:.3e}  (< 1/2: {worst < 0.5})")


def check_step1():
    bad = [k for k in range(24, 10 ** 6 + 1) if not 2 * (math.ceil(math.sqrt(k) / 2) + 2 - 2) ** 2 < k]
    below = [k for k in range(1, 24) if not 2 * (math.ceil(math.sqrt(k) / 2)) ** 2 < k]
    print(f"(2a) Prop J Step 1: violations for 24<=k<=1e6: {len(bad)}; k<24 where it fails: {below}")
    bad2 = [k for k in range(1, 10 ** 6 + 1) if 2 * math.floor(math.sqrt(k) / 2) ** 2 > k / 2]
    print(f"(2b) Thm 10.2: 2*floor(sqrt(k)/2)^2 <= k/2 violations for k<=1e6: {len(bad2)}")


def check_series():
    worst_id, worst_ratio = 0.0, 0.0
    for d in range(1, 200):
        for q in np.linspace(0.01, 0.5, 50):
            if q ** d < 1e-250:
                continue
            s = sum((n + 1) * q ** n for n in range(d, d + 4000))
            closed = q ** d * ((d + 1) / (1 - q) + q / (1 - q) ** 2)
            worst_id = max(worst_id, abs(s - closed) / closed)
            worst_ratio = max(worst_ratio, s / (2 * (d + 2) * q ** d))
    eq = max(abs(sum((n + 1) * 0.5 ** n for n in range(d, d + 4000)) / ((d + 2) * 2.0 ** (1 - d)) - 1) for d in range(1, 200))
    print(f"(3) closed form rel. error {worst_id:.1e}; max ratio to 2(d+2)q^d = {worst_ratio:.4f} (<= 1); "
          f"(B3) identity at q=1/2 rel. error {eq:.1e}")


def check_lemma_h_constant():
    v = 1 / math.sqrt(2) - math.sqrt(2) / 4
    print(f"(4) Lemma H: 1/sqrt2 - sqrt2/4 = {v:.5f} (>= 0.35: {v >= 0.35})")


def check_multiplicity():
    worst = 0
    for s in range(8, 42, 2):
        for h in (0.5, 0.4, 1 / 3, 0.3, 0.25, 0.2, 0.125, 0.1, 0.05):
            half = (s + 4) / 2
            n = int(math.ceil((2 * s) / h))
            ks = np.arange(-n, n + 1)
            for i in (0, 1):
                kx, ky = np.meshgrid(ks, ks, indexing="ij")
                x0, y0 = h * kx, h * ky
                x1, y1 = x0 + h * (i == 0), y0 + h * (i == 1)
                cnt = np.zeros(kx.shape, dtype=int)
                for j1 in range(-4, 5):
                    for j2 in range(-4, 5):
                        cx, cy = s * j1, s * j2
                        meet = (x0 <= cx + half + 1e-12) & (x1 >= cx - half - 1e-12) & \
                               (y0 <= cy + half + 1e-12) & (y1 >= cy - half - 1e-12)
                        cnt += meet
                worst = max(worst, int(cnt.max()))
    print(f"(5) Thm B' (iii): max number of squares Q_j^(+2) met by one edge (s=8..40, h<=1/2): {worst} (<= 4: {worst <= 4})")


def check_prop31():
    rng = np.random.default_rng(1)
    Ks = [5, 10, 20, 40, 80] + list(rng.uniform(1, 300, 200))
    # borderline K: last oval ends just below / above y = 1
    for n in range(0, 40):
        base = 5 * math.pi / 6 + 2 * math.pi * n
        Ks += [base * (1 + 1e-9), base * (1 - 1e-9)]
    y = np.linspace(0.0, 1.0, 400001)
    worst_margin, mismatches, checked = 1e9, 0, 0
    for K in Ks:
        x = (K - 5 * math.pi / 6) / (2 * math.pi)
        formula = max(0, math.ceil(x))
        worst_margin = min(worst_margin, formula - (K / (2 * math.pi) - 0.5))
        if abs(x - round(x)) * 2 * math.pi / K < 1e-4:
            continue  # last oval within 1e-4 of y = 1: below the grid resolution, skip the grid comparison
        lab, nlab = ndimage.label(np.sin(K * y) - 0.5 > 0)
        full = 0
        for t in range(1, nlab + 1):
            idx = np.flatnonzero(lab == t)
            if idx[0] > 0 and idx[-1] < len(y) - 1:
                full += 1
        checked += 1
        mismatches += int(full != formula)
    # polynomial version: a zero moves by << 1e-15, so only an oval whose right end is that close to y = 1 can be lost;
    # this happens only when x = (K-5pi/6)/(2pi) is just above an integer, and then the count is ceil(x) - 1.
    lost = min(math.ceil(x) - 1 - (K / (2 * math.pi) - 0.5)
               for K in Ks for x in [(K - 5 * math.pi / 6) / (2 * math.pi)] if x > 0 and 0 < x % 1 < 1e-6)
    print(f"(6) Prop 3.1: grid count vs formula mismatches: {mismatches}/{checked}; "
          f"min(count - (K/2pi - 1/2)) = {worst_margin:.4f} (>= 1/12 = {1/12:.4f}); "
          f"if the borderline oval is lost (polynomial version): min margin {lost:.4f} (>= 0)")


def field_sampler(rng, n_modes, lam):
    w = rng.normal(size=(n_modes, 2)) * lam
    ph = rng.uniform(0, 2 * np.pi, n_modes)
    amp = math.sqrt(2.0 / n_modes)

    def u(x, y):
        return amp * np.cos(np.multiply.outer(x, w[:, 0]) + np.multiply.outer(y, w[:, 1]) + ph).sum(-1)

    def grad_hess(p):
        arg = w @ p + ph
        c, s_ = np.cos(arg), np.sin(arg)
        g = -amp * (s_[:, None] * w).sum(0)
        H = -amp * (c[:, None, None] * w[:, :, None] * w[:, None, :]).sum(0)
        return amp * c.sum(), g, H

    return u, grad_hess


def count_components_inside(U):
    pos = U > 0
    neg = ~pos
    lp, npos = ndimage.label(pos, structure=[[0, 1, 0], [1, 1, 1], [0, 1, 0]])
    ln, nneg = ndimage.label(neg, structure=np.ones((3, 3)))
    edge_p = set(np.unique(np.concatenate([lp[0], lp[-1], lp[:, 0], lp[:, -1]])))
    edge_n = set(np.unique(np.concatenate([ln[0], ln[-1], ln[:, 0], ln[:, -1]])))
    return (npos - len(edge_p - {0})) + (nneg - len(edge_n - {0}))


def find_extrema(U, xs, grad_hess):
    mx = ndimage.maximum_filter(U, size=3, mode="nearest")
    mn = ndimage.minimum_filter(U, size=3, mode="nearest")
    cand = np.argwhere(((U == mx) | (U == mn)))
    pts = []
    for i, j in cand:
        p = np.array([xs[i], xs[j]])
        for _ in range(30):
            _, g, H = grad_hess(p)
            try:
                p = p - np.linalg.solve(H, g)
            except np.linalg.LinAlgError:
                break
        val, g, H = grad_hess(p)
        if np.linalg.norm(g) > 1e-9 or abs(p).max() > 1:
            continue
        ev = np.linalg.eigvalsh(H)
        if ev[0] * ev[1] <= 0:
            continue
        if all(np.linalg.norm(p - q) > 1e-6 for q, _ in pts):
            pts.append((p, val))
    return pts


def check_lemma_T(n_samples=40):
    # lam = 2, 3 and m >= 12 is the regime where max|u-P| is small enough for tall components (N > E_2tau) to occur;
    # for larger lam or smaller m the fit is poor and the inequality is trivial.
    rng = np.random.default_rng(7)
    xs = np.linspace(-1, 1, 201)
    X, Y = np.meshgrid(xs, xs, indexing="ij")
    viol_i = viol_ii = tested = nontriv = 0
    lams = (2.0, 3.0)
    for lam in lams:
        for _ in range(n_samples):
            u, gh = field_sampler(rng, 200, lam)
            U = u(X, Y)
            N = count_components_inside(U)
            ext = find_extrema(U, xs, gh)
            if N > len([1 for _, v in ext if v != 0]):
                viol_i += 1
            for m in (4, 8, 12, 16):
                cols = [np.polynomial.chebyshev.chebval(X, np.eye(m + 1)[a]) * np.polynomial.chebyshev.chebval(Y, np.eye(m + 1)[b])
                        for a in range(m + 1) for b in range(m + 1 - a)]
                A = np.stack([c.ravel() for c in cols], 1)
                coef, *_ = np.linalg.lstsq(A, U.ravel(), rcond=None)
                tau = 1.05 * np.abs(A @ coef - U.ravel()).max()
                E = sum(1 for _, v in ext if 0 < abs(v) <= 2 * tau)
                tested += 1
                nontriv += int(N > E)
                if N > 2 * (m - 1) ** 2 + E:
                    viol_ii += 1
    print(f"(7) Lemma T: (i) violations {viol_i}/{len(lams) * n_samples}; (ii) violations {viol_ii}/{tested} "
          f"(cases with tall components, N > E_2tau: {nontriv}; the bound 2(m-1)^2 is far from tight here)")


if __name__ == "__main__":
    check_gershgorin()
    check_step1()
    check_series()
    check_lemma_h_constant()
    check_multiplicity()
    check_prop31()
    check_lemma_T()
