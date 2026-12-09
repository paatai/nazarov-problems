"""Experiment 3: growth of the bad subspace with the size of the test case (Question 9.1), m given.

For each family S = A u B we minimize Theta_k(E) = (1/k) sum_{j<=k} lambda_j(T_E) for k in klist and report, at the
minimizing E: Theta_k, the bottom eigenvalues, the counts #{lambda_j < c * beta(m)} for c = 1/2, 9/10, and the top
singular values of the cross compression X_E = P_B chi_E P_A.  (S) would fail iff, for some fixed threshold, these
counts were unbounded along a family (Theorem 1.7(b),(c)); the "strong Lemma S" of constructor_B.md predicts bounded
counts below c * beta(m) for every c < 1.

Families (A = A_p Erdos-Turan, #A = p, #S = 2p):
  sidon    first 2p elements of A_{p'}, p' >= 2p prime (control: R = 1, split into halves for X_E)
  shift    A u (A + 1) (control: Theorem 1.2)
  rand     random displacements in [1, 2p]
  distinct pairwise distinct displacements in [1, 4p] (#i(A) = p)
  adv      greedy displacements in [1, 2p] maximizing unanchored hits on the 64 most "fillable" differences
Usage: python3 exp3.py m p1,p2,... k1,k2,... seed
"""
import sys, time, math
from collections import Counter
import numpy as np
from zyg import *
from families import *


def nextprime(n):
    def isp(x):
        return x > 1 and all(x % d for d in range(2, int(x ** 0.5) + 1))
    while not isp(n):
        n += 1
    return n


def distinct_displacements(A, q, rng, Rmax=2, restarts=50):
    """Pairwise distinct displacements in [1, q]; greedy in random order, restarted, q enlarged by 25% after
    every 10 failed restarts."""
    for t in range(restarts):
        bb = BBuilder(A, Rmax)
        used = set()
        order = list(range(len(A)))
        rng.shuffle(order)
        ok = True
        for j in order:
            a = int(A[j])
            for _ in range(4000):
                d = int(rng.integers(1, q + 1))
                if d not in used and bb.ok(a + d):
                    bb.add(a, a + d)
                    used.add(d)
                    break
            else:
                ok = False
                break
        if ok:
            return np.array([bb.B[int(a)] for a in A], dtype=np.int64)
        if t % 10 == 9:
            q = (5 * q) // 4
    raise RuntimeError("no distinct displacement")


def best_k(grid, S, k, m, rng, nper=4, iters=40):
    mc = int(round(m * grid.G))
    st = starts(grid, S, mc, rng, n_random_poly=3)
    D = (S[:, None] - S[None, :]).ravel()
    D = D[D > 0]
    for d, _ in Counter(D.tolist()).most_common(nper):
        st.append(("per%d" % d, periodized_arc(grid, d, mc)))
    best = None
    for name, mk in st:
        val, mask, w, V = alternate(grid, S, mk, mc, k=k, iters=iters)
        if best is None or val < best[0]:
            best = (val, name, mask)
    return best


def main():
    m = float(sys.argv[1])
    plist = [int(x) for x in sys.argv[2].split(",")]
    klist = [int(x) for x in sys.argv[3].split(",")]
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 11
    only = set(sys.argv[5].split(",")) if len(sys.argv) > 5 else None
    rng = np.random.default_rng(seed)
    bm = beta(m)
    print("m = %.3f, beta(m) = %.5e, m - sin(pi m)/pi = %.5e, sin(pi m)/pi = %.5e" % (m, bm, bm, math.sin(math.pi * m) / math.pi))
    print("cols: p family #S R(S) #I Kun | k Theta_k | lam_1..lam_8 | n(<beta/2) n(<0.9beta) | sig_1..sig_4(X_E) | arcs start time")
    for p in plist:
        A = erdos_turan(p)
        fams = []
        pp = nextprime(2 * p)
        Ssid = erdos_turan(pp)[:2 * p]
        fams.append(("sidon", Ssid[:p], Ssid[p:]))
        fams.append(("shift", A, A + 1))
        fams.append(("rand", A, random_displacements(A, 2 * p, rng)))
        fams.append(("distinct", A, distinct_displacements(A, 4 * p, rng)))
        H = heavy_targets(A, 2 * p, 64)
        fams.append(("adv", A, adversarial_displacements(A, 2 * p, H, rng)))
        diam = max(int(max(X.max(), Y.max()) - min(X.min(), Y.min())) for _, X, Y in fams)
        G = 1 << int(math.ceil(math.log2(2 * diam + 2)) + 1)
        grid = Grid(G)
        for name, X1, X2 in fams:
            if only is not None and name not in only:
                continue
            assert R_of(X1) <= 1 and R_of(X2) <= 2 and not set(X1.tolist()) & set(X2.tolist()), name
            S = np.concatenate([X1, X2])
            if name in ("sidon", "shift"):
                nI, Kun = (0, 0) if name == "sidon" else (1, int(max(unanchored_mult(X1, X2).values())))
            else:
                dsc = describe(X1, X2)
                nI, Kun = dsc["nI"], dsc["Kun"]
            RS = R_of(S)
            n1 = len(X1)
            for k in klist:
                t0 = time.time()
                val, st, mask = best_k(grid, S, k, m, rng)
                M = grid.gram(S, grid.fhat(mask))
                w = np.linalg.eigvalsh(M)
                Xc = M[n1:, :n1]
                sv = np.linalg.svd(Xc, compute_uv=False)
                print("%4d %8s %4d %3d %4d %3d | %3d %.4e | %s | %3d %3d | %s | %5d %8s %.1fs" % (
                    p, name, len(S), RS, nI, Kun, k, val / k,
                    " ".join("%.3e" % x for x in w[:8]),
                    int(np.sum(w < 0.5 * bm)), int(np.sum(w < 0.9 * bm)),
                    " ".join("%.4f" % x for x in sv[:4]), n_arcs(mask), st, time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
