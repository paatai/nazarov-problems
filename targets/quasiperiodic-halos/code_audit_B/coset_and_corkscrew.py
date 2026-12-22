"""Curated by Paata Ivanisvili

Two exact integer checks for Propositions 3 and 6 of audit_hostile_B.md.
No proof depends on this script.

 (i)  Porosity / thin rows for a union W of random discs of radius >= t in the
      plane (many small discs, chaotic boundary): the number of non-empty rows
      whose section has inradius < delta, divided by N delta^gamma for
      gamma = 1/2, 1 (discs: thin part ~ delta^2 for one disc).
 (ii) Proposition 6: random sets D of N^(n-eps) points, n = 2, 3; the least q
      for which some class mod q misses D, compared with N^(1-eps/(2n)).
"""
import numpy as np

rng = np.random.default_rng(11)


def part_i():
    print("(i) discs: number, t, N; #thin rows for delta = N^-1/4, N^-1/2 and the same / (N delta)")
    for m, t in ((40, 0.05), (400, 0.02), (4000, 0.01)):
        z = rng.uniform(-1, 1, (m, 2))
        for N in (10 ** 3, 10 ** 4, 10 ** 5):
            b = rng.uniform(0, 1, 2)
            k = np.arange(int(-1.2 * N), int(1.2 * N))
            y = (k - b[1]) / N
            best = np.zeros(len(k))  # half length of the longest single chord (a lower bound of the inradius)
            for (z1, z2) in z:
                lo = np.searchsorted(y, z2 - t)
                hi = np.searchsorted(y, z2 + t)
                h = np.sqrt(np.maximum(t * t - (y[lo:hi] - z2) ** 2, 0))
                a, c = N * (z1 - h) + b[0], N * (z1 + h) + b[0]
                ok = np.floor(a) + 1 < c  # the chord contains an integer
                best[lo:hi] = np.maximum(best[lo:hi], np.where(ok, h, 0))
            out = []
            for dl in (N ** -0.25, N ** -0.5):
                th = int(((best > 0) & (best < dl)).sum())
                out.append(f"{th:7d} {th / (N * dl):8.4f}")
            print(f"   {m:5d} {t:5.2f} {N:7d} | " + " | ".join(out))


def part_ii():
    print("(ii) n, eps, N, |D|, least q with a free class, N^(1-eps/(2n))")
    for n, eps, Ns in ((2, 0.5, (100, 1000, 10000)), (2, 1.0, (100, 1000, 10000)), (3, 0.5, (30, 100, 300)), (3, 1.0, (30, 100, 300))):
        for N in Ns:
            size = int(N ** (n - eps))
            D = rng.integers(-N, N + 1, (size, n))
            q = 2
            while True:
                r = D % q
                code = r[:, 0]
                for j in range(1, n):
                    code = code * q + r[:, j]
                if len(np.unique(code)) < q ** n:
                    break
                q += 1
            print(f"   {n} {eps:3.1f} {N:6d} {size:8d} {q:5d} {N ** (1 - eps / (2 * n)):9.1f}")


part_i()
part_ii()
