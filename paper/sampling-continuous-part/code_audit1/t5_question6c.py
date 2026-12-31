# Curated by Paata Ivanisvili
# Section 6 (c): search for a counterexample. For a set of frequencies Lam with n terms
# and gamma in (0,1) we minimize  int_A |p|^2 / int |p|^2  over all p and over ALL measurable
# sets A of measure gamma, by alternating minimization: for a given p the best A is the
# sublevel set of |p| of measure gamma; for a given A the best p is the lowest eigenvector.
# Every step decreases the quotient. The circle is replaced by a grid of G points; for
# the grid the quotient is an exact statement about Z/G, and G is large against max Lam.
import numpy as np, itertools, sys

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)


def altmin(Lam, gamma, starts, G=1024, iters=60):
    n = len(Lam)
    th = 2 * np.pi * np.arange(G) / G
    V = np.exp(1j * np.outer(Lam, th))          # n x G
    m = gamma * G
    best = 2.0; bestA = None
    for s in range(starts):
        if s % 3 == 0:
            c = rng.normal(size=n) + 1j * rng.normal(size=n)
        elif s % 3 == 1:
            c = np.exp(2j * np.pi * rng.random(n))
        else:
            c = np.abs(rng.normal(size=n)) + 0j
        old = 2.0
        for _ in range(iters):
            f = np.abs(c @ V) ** 2
            o = np.argsort(f, kind="stable")
            w = np.zeros(G); k = int(np.floor(m)); w[o[:k]] = 1.0
            if k < G:
                w[o[k]] = m - k
            T = (V.conj() * (w / G)) @ V.T       # quadratic form c^* T' c
            ev, U = np.linalg.eigh(T.conj())
            c = U[:, 0].conj() if False else U[:, 0]
            # quotient for c: sum w |c V|^2 / G ; make sure of the convention
            q = np.sum(w * np.abs(c @ V) ** 2) / G / np.sum(np.abs(c) ** 2)
            q2 = np.sum(w * np.abs(c.conj() @ V) ** 2) / G / np.sum(np.abs(c) ** 2)
            if q2 < q:
                c = c.conj(); q = q2
            if old - q < 1e-15:
                break
            old = q
        if q < best:
            best = q; bestA = w.copy()
    return best, bestA


def arcvalue(n, gamma, G=1024):
    # consecutive integers, A = complement of an arc (weights as above)
    th = 2 * np.pi * np.arange(G) / G
    V = np.exp(1j * np.outer(np.arange(n), th))
    d = np.minimum(th, 2 * np.pi - th)
    o = np.argsort(-d, kind="stable")
    m = gamma * G; k = int(np.floor(m)); w = np.zeros(G); w[o[:k]] = 1
    if k < G:
        w[o[k]] = m - k
    T = (V.conj() * (w / G)) @ V.T
    return np.linalg.eigvalsh(T)[0]


if __name__ == "__main__":
    print("columns: n, gamma, smallest quotient for n consecutive integers and an arc; smallest quotient found over all other Lam and all A (Lam);")
    print("         ratio (other)/(arc) (a value < 1 would contradict the statement that the search ends at consecutive integers);")
    print("         largest value of (best constant)/(bound of the question)")
    for n, D in ((3, 14), (4, 11), (5, 10), (6, 9)):
        Lams = [(0,) + c for c in itertools.combinations(range(1, D + 1), n - 1)
                if np.gcd.reduce(c) == 1 and c != tuple(range(1, n))]
        # remove reflections
        seen = set(); L2 = []
        for L in Lams:
            R = tuple(sorted(L[-1] - x for x in L))
            if R in seen:
                continue
            seen.add(L); L2.append(L)
        if len(L2) > 130:
            idx = rng.choice(len(L2), 130, replace=False); L2 = [L2[i] for i in sorted(idx)]
        for gamma in (0.05, 0.2, 0.4, 0.6, 0.75, 0.9):
            a = arcvalue(n, gamma)
            bound = 0.5 * (1 + 1 / np.tan(np.pi * gamma / 4) ** (2 * n))
            bq, bl = 9, None
            for L in L2:
                q, A = altmin(np.array(L), gamma, 9)
                if q < bq:
                    bq, bl = q, L
            sys.stdout.write("%d %.2f  arc %.6e  others %.6e %s  ratio %.4f  constant/bound: arc %.4f others %.4f\n"
                             % (n, gamma, a, bq, bl, bq / a if a > 1e-12 else float('nan'), 1 / a / bound, 1 / bq / bound))
            sys.stdout.flush()
    print("control: Lam = consecutive integers, all A: the search must give back the arc (ratio 1); Lam = 2*(0,...,n-1): the same constant")
    for n in (3, 4, 5):
        for gamma in (0.4, 0.75, 0.9):
            a = arcvalue(n, gamma)
            q, A = altmin(np.arange(n), gamma, 30)
            q2, A2 = altmin(2 * np.arange(n), gamma, 30)
            print("  n = %d gamma = %.2f  ratio %.6f   dilated: ratio %.6f, components of the complement of A: %d"
                  % (n, gamma, q / a, q2 / a, np.sum((A2 < 0.5) & (np.roll(A2, 1) >= 0.5))))
