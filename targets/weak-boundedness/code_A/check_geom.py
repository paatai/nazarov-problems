"""Evidence for the two geometric facts of constructor_A section 5 (diagonal layers).

(1) Crossing bound: for an axis-parallel square Q and the lines p + t e + sigma*eta*e_perp (sigma = +-1),
    e = (1,1)/sqrt2, the parameter sets C_sigma = {t in I : point in Q} satisfy |C_+ symdiff C_-| <= 4 eta.
    C_sigma is computed by dense sampling in t, independently of the closed formula used in the proof.
(2) Chord separation (term T3 of Example R'): for a disc B(z,R) meeting a layer and R >= max(16eta/(a^2-1), 128eta/(a-1)^2),
    w^a_min - w_max >= (a-1)R/4.
"""
import numpy as np

rng = np.random.default_rng(1)
s2 = np.sqrt(2.0)


def check_crossing(trials=4000, npts=200001):
    t = np.linspace(-0.5, 0.5, npts)
    dt = t[1] - t[0]
    worst = 0.0
    for _ in range(trials):
        eta = 10.0 ** rng.uniform(-4, -1.5)
        ell = 10.0 ** rng.uniform(-3, 0.5)
        alpha = rng.uniform(-1.2, 0.7)
        beta = rng.uniform(-1.2, 0.7)
        inside = []
        for sg in (+1, -1):
            x = (t - sg * eta) / s2
            y = (t + sg * eta) / s2
            inside.append((x >= alpha) & (x <= alpha + ell) & (y >= beta) & (y <= beta + ell))
        sym = np.count_nonzero(inside[0] ^ inside[1]) * dt
        # each of the <= 4 endpoints can be misplaced by one grid step
        worst = max(worst, (sym - 4 * dt) / (4 * eta))
    return worst


def check_chords(trials=200000):
    worst = np.inf
    count = 0
    for _ in range(trials):
        a = 1.0 + 10.0 ** rng.uniform(-2, 1)
        eta = 10.0 ** rng.uniform(-9, -3)
        rmin = max(16 * eta / (a * a - 1), 128 * eta / (a - 1) ** 2)
        R = rmin * 10.0 ** rng.uniform(0, 4)
        sz = rng.uniform(-R - eta, R + eta)
        h = np.abs(sz - np.array([eta, -eta]))
        if h.min() > R:
            continue
        w = np.sqrt(np.clip(R * R - h * h, 0, None))
        wa = np.sqrt(np.clip(a * a * R * R - h * h, 0, None))
        ratio = (wa.min() - w.max()) / ((a - 1) * R / 4)
        worst = min(worst, ratio)
        count += 1
    return worst, count


if __name__ == "__main__":
    print("crossing: max (|C+ symdiff C-| - 4dt) / (4 eta) over random squares =", round(check_crossing(), 4),
          "(must be <= 1)")
    worst, count = check_chords()
    print("chords: min (w^a_min - w_max) / ((a-1)R/4) over", count, "random discs =", round(worst, 4),
          "(must be >= 1)")
