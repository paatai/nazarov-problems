"""Check of Lemmas 5.3-5.5 of the paper (transversality, the interval S, the count).

For random and adversarial digit sequences (eps, eps') we compute, on a fine
grid of b in I, the function phi(b) = A + b^m B_b, check that phi is strictly
monotone on I, compute the measure of S = {b in I : |phi(b)| <= r} by root
bracketing, and compare with the bound 4r/(c1 (m+K)|A|) of Lemma 5.4 and the
inclusion S in T_K(A).  Also checks the K-count bound of Lemma 5.5.
Numerical evidence only.
"""
import numpy as np

rng = np.random.default_rng(12345)
NDIG = 80


def A_val(a, eps):
    j = np.arange(len(eps))
    return (1 - a) * np.sum(eps * a ** j)


def B_val(b, epsp):
    j = np.arange(len(epsp))
    return (1 - b) * np.sum(epsp * b ** j)


def phi_grid(a, bgrid, m, eps, epsp):
    A = A_val(a, eps)
    B = (1 - bgrid) * np.polynomial.polynomial.polyval(bgrid, epsp)
    return A + bgrid ** m * B, A


def measure_S(bgrid, phi, r):
    inside = np.abs(phi) <= r
    if not inside.any():
        return 0.0, None
    idx = np.where(inside)[0]
    # contiguous?
    contiguous = np.all(np.diff(idx) == 1)
    db = bgrid[1] - bgrid[0]
    # refine endpoints by linear interpolation
    lo, hi = idx[0], idx[-1]
    left = bgrid[lo]
    right = bgrid[hi]
    if lo > 0:
        f0, f1 = abs(phi[lo - 1]) - r, abs(phi[lo]) - r
        left = bgrid[lo - 1] + db * f0 / (f0 - f1)
    if hi < len(bgrid) - 1:
        f0, f1 = abs(phi[hi]) - r, abs(phi[hi + 1]) - r
        right = bgrid[hi] + db * f0 / (f0 - f1)
    return right - left, (contiguous, bgrid[lo], bgrid[hi])


def random_digits(n):
    u = rng.random(n)
    return np.where(u < 0.25, -1, np.where(u < 0.5, 1, 0)).astype(float)


def run(a, b1, b2, ntrial=4000, ngrid=200001):
    c1 = 1 - 2 * b2
    m = int(np.ceil(4 / c1))
    bgrid = np.linspace(b1, b2, ngrid)
    worst_ratio = 0.0
    nonmono = 0
    noncontig = 0
    T_viol = 0
    tested = 0
    for t in range(ntrial):
        epsp = random_digits(NDIG)
        if t % 3 == 0:  # adversarial: h_b = 1-2b type tails
            K = rng.integers(0, 6)
            epsp[:K] = 0
            epsp[K] = 1
            epsp[K + 1:] = -1
        K = int(np.argmax(epsp != 0))
        # choose A so that the zero set of phi lies inside I: A = -b0^m B_{b0}
        b0 = rng.uniform(b1, b2)
        Bb0 = B_val(b0, epsp)
        target = -b0 ** m * Bb0
        # realise A from digits approximately equal to target (greedy), then perturb
        eps = np.zeros(NDIG)
        rem = target
        for j in range(NDIG):
            h = (1 - a) * a ** j
            if rem > h / 2:
                eps[j] = 1
                rem -= h
            elif rem < -h / 2:
                eps[j] = -1
                rem += h
        phi, A = phi_grid(a, bgrid, m, eps, epsp)
        if A == 0:
            continue
        d = np.diff(phi)
        if not (np.all(d > 0) or np.all(d < 0)):
            nonmono += 1
        for r in [abs(A) / 2, abs(A) / 10, abs(A) / 1000]:
            meas, info = measure_S(bgrid, phi, r)
            if info is None:
                continue
            tested += 1
            contig, lo, hi = info
            if not contig:
                noncontig += 1
            bound = 4 * r / (c1 * (m + K) * abs(A))
            worst_ratio = max(worst_ratio, meas / bound)
            # T_K(A) inclusion
            for bb in (lo, hi):
                v = bb ** (m + K)
                if not (abs(A) / 2 * (1 - 1e-9) <= v <= 3 * abs(A) / (2 * c1) * (1 + 1e-9)):
                    T_viol += 1
    print(f"a={a} I=[{b1},{b2}] m={m} c1={c1:.3f}: tested={tested} nonmonotone={nonmono} "
          f"noncontiguous={noncontig} T_K violations={T_viol} max |S|/bound={worst_ratio:.4f}")


def count_check(a, b1, b2):
    c1 = 1 - 2 * b2
    m = int(np.ceil(4 / c1))
    l1, l2 = np.log(1 / b1), np.log(1 / b2)
    C3 = 3 / (2 * c1)
    C4 = l1 / l2 * (1 + (np.log(2) + l2 + np.log(C3)) / (m * l1))
    worst = 0.0
    for Lam in np.linspace(0, 400, 40001):
        Aabs = np.exp(-Lam)
        tot = 0.0
        for k in range(0, 3000):
            N = m + k
            if b2 ** N >= Aabs / 2 and b1 ** N <= C3 * Aabs:
                tot += 1.0 / N
            if b2 ** N < Aabs / 2:
                break
        worst = max(worst, tot)
    print(f"Lemma 5.5: a={a} I=[{b1},{b2}] m={m}: max sum={worst:.4f}  C4={C4:.4f}  ok={worst <= C4}")


if __name__ == "__main__":
    run(0.1, 0.1, 0.2)
    run(0.05, 0.3, 0.4)
    run(0.2, 0.02, 0.25)
    run(0.3, 0.45, 0.49, ntrial=2000)
    count_check(0.1, 0.1, 0.2)
    count_check(0.05, 0.3, 0.4)
    count_check(0.3, 0.45, 0.49)
    count_check(0.2, 0.001, 0.25)
