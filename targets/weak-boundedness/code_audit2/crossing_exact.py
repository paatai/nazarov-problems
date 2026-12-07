"""Hostile audit 2, evidence only: crossing bound of constructor_A.md section 5, computed exactly.

For an axis-parallel square Q = [x0,x0+l] x [y0,y0+l] and the two lines p + t e + sigma*eta*e_perp (e = (1,1)/sqrt2,
e_perp = (-1,1)/sqrt2, p = 0), the parameter set C_sigma = {t in I : point in Q} is computed by exact interval clipping
(each coordinate constraint is linear in t), independently of the max/min formula of the proof. Reports
max |C_+ symdiff C_-| / (4 eta) over random squares, including adversarial ones placed near the layers' ends and corners.
Also checks the normaliser geometry: for x0 in Q on a layer and l >= 4 eta, both layer points over |t - t0| <= l/2 lie in 3Q.
"""
import numpy as np

rng = np.random.default_rng(7)
s2 = np.sqrt(2.0)


def clip_interval(a, b, lo, hi):
    """{t : lo <= a*t + b <= hi} as [u, v] (a != 0)."""
    t1, t2 = (lo - b) / a, (hi - b) / a
    return min(t1, t2), max(t1, t2)


def C_sigma(x0, y0, l, eta, sg):
    # point = ((t - sg*eta)/s2, (t + sg*eta)/s2)
    u1, v1 = clip_interval(1 / s2, -sg * eta / s2, x0, x0 + l)
    u2, v2 = clip_interval(1 / s2, sg * eta / s2, y0, y0 + l)
    u, v = max(u1, u2, -0.5), min(v1, v2, 0.5)
    return (u, v) if u <= v else None


def length(iv):
    return 0.0 if iv is None else iv[1] - iv[0]


def symdiff(A, B):
    if A is None:
        return length(B)
    if B is None:
        return length(A)
    inter = max(0.0, min(A[1], B[1]) - max(A[0], B[0]))
    return length(A) + length(B) - 2 * inter


worst = 0.0
for trial in range(400000):
    eta = 10.0 ** rng.uniform(-8, -1.5)
    l = 10.0 ** rng.uniform(np.log10(eta) - 1, 1)
    mode = trial % 3
    if mode == 0:  # anywhere near the block
        x0, y0 = rng.uniform(-1.5, 1.0, size=2)
    elif mode == 1:  # a corner of Q placed near a layer point
        t0 = rng.uniform(-0.6, 0.6)
        cx, cy = t0 / s2, t0 / s2
        x0 = cx - rng.choice([0.0, l]) + rng.normal() * 3 * eta
        y0 = cy - rng.choice([0.0, l]) + rng.normal() * 3 * eta
    else:  # a corner near an end of the layers
        t0 = rng.choice([-0.5, 0.5]) + rng.normal() * 3 * eta
        x0 = t0 / s2 - rng.uniform(0, l)
        y0 = t0 / s2 - rng.uniform(0, l)
    Cp, Cm = C_sigma(x0, y0, l, eta, +1), C_sigma(x0, y0, l, eta, -1)
    worst = max(worst, symdiff(Cp, Cm) / (4 * eta))
print(f"max |C_+ symdiff C_-| / (4 eta) over 400000 squares = {worst:.6f}  (proof: <= 1)")

# normaliser geometry
bad = 0
for trial in range(200000):
    eta = 10.0 ** rng.uniform(-8, -1.5)
    l = 4 * eta * 10.0 ** rng.uniform(0, 6)
    t0 = rng.uniform(-0.5, 0.5)
    sg0 = rng.choice([-1, 1])
    x0 = np.array([(t0 - sg0 * eta) / s2, (t0 + sg0 * eta) / s2])
    lo = x0 - rng.uniform(0, l, size=2)  # Q = lo + [0,l]^2 contains x0
    c = lo + l / 2
    for t in (t0 - l / 2, t0 + l / 2, t0):
        for sg in (-1, 1):
            pnt = np.array([(t - sg * eta) / s2, (t + sg * eta) / s2])
            if np.max(np.abs(pnt - c)) > 1.5 * l * (1 + 1e-12):
                bad += 1
print(f"normaliser: layer points over |t - t0| <= l/2 outside 3Q: {bad} of 1200000 tests (proof: 0)")
