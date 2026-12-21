"""Ingredients of the proof sketch proposed in AUDIT_paper_3.md (required change R5) for the sentence
after Theorem 8.7: "Under (H), a second construction, with blocks of golden-ratio rotations ...".

w = (0, w_1..w_N), w_t = exp(2 pi i (t-1) alpha), alpha = (sqrt5-1)/2, N = F_m (F_1 = 1, F_2 = 2).
  (i)   ||d alpha|| >= 1/(sqrt5 d + 1/2) for 1 <= d <= 10^6  (n^2 + nd - d^2 = (n - d alpha)(n + d phi) != 0);
  (ii)  |w_s - w_t| = 2|sin(pi d alpha)| >= 4 ||d alpha||, and 4/(sqrt5 (N-1) + 1/2) >= 1/N, so d(w) >= 1/N;
  (iii) F_m <= phi^m;
  (iv)  Lemma 8.4(b) with b = 3 for these w (numerically, small N and L) -- an instance, not needed for the proof.
"""
import math

import mpmath as mp

mp.mp.dps = 50
alpha = (mp.sqrt(5) - 1) / 2
phi = (mp.sqrt(5) + 1) / 2
ok_all = True


def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")


# (i) exact integer identity + numerical bound
ok = True
worst = mp.inf
s5 = mp.sqrt(5)
half = mp.mpf(1) / 2
DMAX = 2 * 10 ** 5
for d in range(1, DMAX + 1):
    x = d * alpha
    n = int(mp.nint(x))
    ok &= n * n + n * d - d * d != 0
    val = abs(n - x) * (s5 * d + half)
    if val < worst:
        worst = val
ok &= worst >= 1
report(f"(i) ||d alpha|| (sqrt5 d + 1/2) >= 1 for 1 <= d <= {DMAX} (min {mp.nstr(worst, 12)}); n^2+nd-d^2 != 0", ok)
# the identity (n - d alpha)(n + d phi) = n^2 + n d - d^2 (alpha phi = 1, phi - alpha = 1)
report("    alpha*phi = 1 and phi - alpha = 1", abs(alpha * phi - 1) < mp.mpf("1e-45") and abs(phi - alpha - 1) < mp.mpf("1e-45"))

# (ii) and (iii)
F = [None, 1, 2]
while len(F) < 92:
    F.append(F[-1] + F[-2])
ok = True
for m in range(2, 31):
    N = F[m]
    dmin = min(abs(mp.expjpi(2 * d * alpha) - 1) for d in range(1, N))
    ok &= dmin >= mp.mpf(1) / N
    ok &= 4 / (mp.sqrt(5) * (N - 1) + mp.mpf(1) / 2) >= mp.mpf(1) / N
report("(ii) d(w) >= 4/(sqrt5 (N-1) + 1/2) >= 1/N for N = F_m, 2 <= m <= 30", ok)
report("(iii) F_m <= phi^m for 1 <= m <= 91", all(F[m] <= phi ** m for m in range(1, 92)))

# (iv) Lemma 8.4(b), b = 3, for golden blocks (40 digits)
mp.mp.dps = 40


def I1(points):
    q = len(points) - 1
    Fv = [mp.mpf(0)] + [None] * q
    for s in range(1, q + 1):
        best = None
        acc = mp.mpf(0)
        for sp in range(s - 1, -1, -1):
            acc += mp.log(abs(points[s] - points[sp]))
            c = Fv[sp] + acc
            if best is None or c < best:
                best = c
        Fv[s] = best
    return mp.e ** (Fv[q] - mp.fsum(mp.log(abs(points[0] - points[i])) for i in range(1, q + 1)))


ok = True
for N in (2, 3, 5, 8, 13, 21):
    w = [mp.mpc(0)] + [mp.expjpi(2 * (t - 1) * alpha) for t in range(1, N + 1)]
    Iw = I1(w)
    for L in (1, 2, 3, 4):
        Y = [mp.mpc(0)]
        for k in range(1, L + 1):
            r = mp.mpf(3) ** (k - L)
            Y += [r * w[t] for t in range(1, N + 1)]
        IY = I1(Y)
        lower = (mp.mpf(2) / 3) ** (L - 1) * Iw ** L
        ok &= IY >= lower * (1 - mp.mpf("1e-30"))
        print(f"   N={N} L={L}: I_1(w) = {mp.nstr(Iw, 8)}, I_1(Y) = {mp.nstr(IY, 10)}, "
              f"(2/3)^(L-1) I_1(w)^L = {mp.nstr(lower, 10)}")
report("(iv) Lemma 8.4(b) (b = 3) holds for golden blocks, N in {2,3,5,8,13,21}, L <= 4 (instances)", ok)
print("RESULT check_golden:", "PASS" if ok_all else "FAIL")
