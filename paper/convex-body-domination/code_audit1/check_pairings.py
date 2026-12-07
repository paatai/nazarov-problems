"""Independent space-side check of the one-scale pairings of Lemma 4.9 and Remark 4.11.

Standard library only, single-threaded.  For step functions the Hilbert pairing has a
closed form: with G(t) = t*log|t| - t (G(0) = 0),
    <H 1_[a,b), 1_[c,d)> = (G(d-a) - G(c-a) - G(d-b) + G(c-b)) / pi.
kappa(j) = <H w, v(. - j)> is computed exactly from this formula (no Fourier series), then
    sum_j kappa(j)                      (should be 4G/pi^2 for H, 0 for the S pattern),
    sum_{|j|<N} (1 - |j|/N) kappa(j)    (normalized pairing at one scale s = 1/N),
and the error bound 1.0567/N of Lemma 4.9 is tested.
"""
import math

CATALAN = 0.915965594177219015054603514932384110774


def G(t):
    return 0.0 if t == 0 else t * math.log(abs(t)) - t


def pair_intervals(a, b, c, d):
    return (G(d - a) - G(c - a) - G(d - b) + G(c - b)) / math.pi


def pair(u, v, shift):
    """<H u, v(. - shift)> for u, v given as lists of (a, b, coefficient)."""
    s = 0.0
    for a, b, cu in u:
        for c, d, cv in v:
            s += cu * cv * pair_intervals(a, b, c + shift, d + shift)
    return s


H_w = [(0.0, 0.25, 1.0), (0.5, 0.75, -1.0)]
H_v = [(0.25, 0.5, 1.0), (0.75, 1.0, -1.0)]
S_w = [(0.0, 0.25, 1.0), (0.25, 0.5, -1.0)]
S_v = [(0.5, 0.75, 1.0), (0.75, 1.0, -1.0)]

c_H = 4 * CATALAN / math.pi ** 2
bound_const = 1 + (math.pi ** 2 / 6 + 1.2020569031595942) / (16 * math.pi)
print("c_H = 4G/pi^2 =", c_H, "  error constant 1+(zeta2+zeta3)/(16pi) =", bound_const)

for name, w, v, target in (("H pattern", H_w, H_v, c_H), ("S pattern", S_w, S_v, 0.0)):
    J = 3000
    kap = {j: pair(w, v, j) for j in range(-60, 61)}
    tail = 0.0
    for j in range(61, J + 1):
        tail += pair(w, v, j) + pair(w, v, -j)
    total = sum(kap.values()) + tail
    tail_bound = 2 * sum(1 / (32 * math.pi * (j - 1) ** 3) for j in range(J + 1, 10 * J)) + 2 / (64 * math.pi * (10 * J - 2) ** 2)
    print(f"\n{name}: kappa(0) = {kap[0]:.6f}, kappa(1) = {kap[1]:.6f}, kappa(-1) = {kap[-1]:.6f}")
    print(f"  |kappa(+-1)| <= 1/2: {abs(kap[1]) <= 0.5 and abs(kap[-1]) <= 0.5}")
    worst = 0.0
    for j in range(2, 61):
        b = 1 / (32 * math.pi * (j - 1) ** 3)
        worst = max(worst, abs(kap[j]) / b, abs(kap[-j]) / b)
    print(f"  max_j |kappa(j)| / (1/(32 pi (|j|-1)^3)) over 2<=|j|<=60: {worst:.4f} (must be <= 1)")
    print(f"  sum_|j|<={J} kappa(j) = {total:.12f}, target {target:.12f}, diff {total - target:.2e}, "
          f"tail bound {tail_bound:.2e}")
    for N in (1, 2, 3, 4, 8, 16, 64):
        p = sum((1 - abs(j) / N) * kap[j] for j in range(-N + 1, N)) if N <= 60 else None
        if p is None:
            continue
        err = p - target
        print(f"  N={N:3d}: normalized pairing {p:+.6f}, error {err:+.6f}, bound {bound_const / N:.6f}, ok {abs(err) <= bound_const / N}")
