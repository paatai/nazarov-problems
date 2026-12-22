"""Sanity check for item (A): superposition of measures on the bidisc.

Random finite atomic measures nu_s are scaled so that ||J* 1_R||^2 <= nu_s(R) for all tested boxes R (with equality for one R).
Then nu = sum 2^-s nu_s is formed and the same test is evaluated for nu.  ||J* 1_R||^2 = sum_{i,j in R} w_i w_j k(z_i,z_j) k(w_i,w_j).
"""
import numpy as np

rng = np.random.default_rng(11)


def kern(p):
    return 1.0 / (1.0 - p[:, None] * np.conj(p[None, :]))


def arcs(rad, ang):
    """a list of arcs (start, length), including the full circle, rich enough to produce many different traces"""
    L = [(0.0, 1.0)]
    for s in list(ang) + list((ang + 1e-9) % 1):
        for ln in list(1 - rad) + list((ang - s) % 1) + [0.1, 0.25, 0.5, 0.75]:
            if 0 < ln < 1:
                L.append((s, ln))
                L.append((s, min(ln + 1e-9, 0.999999999)))
    return L


def traces(rad, ang, A):
    out = set()
    for s, ln in A:
        if ln == 1.0:
            m = np.ones(len(rad), bool)
        else:
            m = (((ang - s) % 1) < ln) & (rad >= 1 - ln)
        out.add(m.tobytes())
    return [np.frombuffer(b, dtype=bool) for b in out]


S, m = 5, 7
worst_all, mass_all, lowgap = 0.0, 0.0, np.inf
for trial in range(20):
    Z, W, wt, blocks = [], [], [], []
    for s in range(1, S + 1):
        rz, rw = 1 - rng.uniform(0.02, 1.0, m) ** 2, 1 - rng.uniform(0.02, 1.0, m) ** 2
        az, aw = rng.random(m) ** 2, rng.random(m) ** 2
        z, w = rz * np.exp(2j * np.pi * az), rw * np.exp(2j * np.pi * aw)
        c = rng.random(m) + 0.05
        K = np.real(kern(z) * kern(w))
        A = 0.0
        for a in traces(rz, az, arcs(rz, az)):
            for b in traces(rw, aw, arcs(rw, aw)):
                r = a & b
                if r.any():
                    x = c * r
                    A = max(A, (x @ K @ x) / x.sum())
        c = c / A                       # now the test holds with constant one
        mass_all = max(mass_all, c.sum())
        C2s = np.linalg.eigvalsh(np.sqrt(c)[:, None] * (kern(z) * kern(w)) * np.sqrt(c)[None, :])[-1]
        blocks.append((rz, az, rw, aw, c, C2s))
        Z.append(z); W.append(w); wt.append(c * 2.0 ** (-s))
    z, w, c = np.concatenate(Z), np.concatenate(W), np.concatenate(wt)
    rz = np.concatenate([b[0] for b in blocks]); az = np.concatenate([b[1] for b in blocks])
    rw = np.concatenate([b[2] for b in blocks]); aw = np.concatenate([b[3] for b in blocks])
    K = np.real(kern(z) * kern(w))
    Ta, Tb = traces(rz, az, arcs(rz, az)), traces(rw, aw, arcs(rw, aw))
    ia = rng.choice(len(Ta), min(len(Ta), 150), replace=False)
    ib = rng.choice(len(Tb), min(len(Tb), 150), replace=False)
    full = np.ones(len(c), bool)
    for a in [full] + [Ta[i] for i in ia]:
        for b in [full] + [Tb[i] for i in ib]:
            r = a & b
            if r.any():
                x = c * r
                worst_all = max(worst_all, (x @ K @ x) / x.sum())
    C2 = np.linalg.eigvalsh(np.sqrt(c)[:, None] * (kern(z) * kern(w)) * np.sqrt(c)[None, :])[-1]
    lowgap = min(lowgap, min(C2 / (2.0 ** (-(s + 1)) * blocks[s][5]) for s in range(S)))
print("largest ||J*1_R||^2/nu(R) for the superposition (must be <= 1):", worst_all)
print("largest mass nu_s(D^2) after normalization (must be <= 1):      ", mass_all)
print("smallest C_2(nu)/(2^-s C_2(nu_s)) (must be >= 1):               ", lowgap)
