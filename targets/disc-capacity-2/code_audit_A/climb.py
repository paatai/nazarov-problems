"""Local minimisation of the quotient
     Q = cap{u_K <= -c delta} / ((cap K)^c R_*^{1-c})           if delta <= Lambda,
     Q = cap{u_K <= -c delta} / min(1, e^{(1-c) delta} cap K)    if delta >= Lambda,
over K (unions of discs), delta and c, with the extremal functions u_K (worst case for given K, delta).
Several starts, random perturbations, greedy acceptance.   usage: climb.py seed starts steps tmax [regime]
regime = small : only delta <= Lambda (Theorem 3(a)); regime = large : only delta >= Lambda (addition A1 of the report)
"""
import sys
import time
import numpy as np
from envelope_attack import Env, random_K, log_Rstar


REGIME = sys.argv[5] if len(sys.argv) > 5 else "all"


def Q(comps, delta, c, eps=0.15, full=False):
    e = Env(comps, delta)
    if len(e.all) > 1500:
        return np.inf
    L = -np.log(e.capK)
    if (REGIME == "small" and delta > L) or (REGIME == "large" and delta < L):
        return np.inf
    ca = e.cap_level(c * delta, eps=eps)
    if not ca > 0:
        return np.inf
    if delta <= L:
        lq = np.log(ca) + c * L - (1 - c) * log_Rstar(delta, L)
    else:
        lq = np.log(ca) - min(0.0, (1 - c) * delta - L)
    q = float(np.exp(lq))
    return (q, L, ca, len(e.all)) if full else q


def ok(comps):
    for i, (z, r) in enumerate(comps):
        if abs(z) + r > 1 - 1e-3 * r or r < 1e-13:
            return False
        for w, s in comps[:i]:
            if abs(z - w) < 1.15 * (r + s):
                return False
    return True


def perturb(rng, comps, delta, c, s):
    comps = list(comps)
    kind = rng.random()
    if kind < .15:
        delta = delta * np.exp(s * rng.normal())
    elif kind < .3:
        x = np.log(c / (1 - c)) + s * rng.normal()
        c = float(np.clip(1 / (1 + np.exp(-x)), .02, .985))
    elif kind < .4 and len(comps) < 12:
        z, r = comps[rng.integers(len(comps))]
        eta = 1 - abs(z)
        w = z + (rng.normal() + 1j * rng.normal()) * eta
        comps.append((w, r * np.exp(rng.normal())))
    elif kind < .47 and len(comps) > 1:
        comps.pop(rng.integers(len(comps)))
    else:
        i = rng.integers(len(comps))
        z, r = comps[i]
        eta = 1 - abs(z)
        if rng.random() < .5:
            eta2 = min(.999, eta * np.exp(s * rng.normal()))
            z = (1 - eta2) * np.exp(1j * (np.angle(z) + s * eta * rng.normal()))
        r = r * np.exp(s * rng.normal() * (3 if rng.random() < .3 else 1))
        comps[i] = (z, r)
    return comps, delta, c


def main():
    seed, starts, steps, tmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    rng = np.random.default_rng(seed)
    t0 = time.time()
    glob = []
    for st in range(starts):
        cand = []
        for _ in range(12):
            comps = random_K(rng)
            if not ok(comps) or len(comps) > 8:
                continue
            d = 10 ** rng.uniform(-4, 1)
            c = rng.uniform(.1, .95)
            try:
                cand.append((Q(comps, d, c), comps, d, c))
            except np.linalg.LinAlgError:
                pass
        cand.sort(key=lambda x: x[0])
        q, comps, d, c = cand[0]
        if not np.isfinite(q):
            continue
        s = .6
        fail = 0
        for k in range(steps):
            if time.time() - t0 > tmax:
                break
            cc = perturb(rng, comps, d, c, s)
            if not ok(cc[0]):
                continue
            try:
                q2 = Q(*cc)
            except np.linalg.LinAlgError:
                continue
            if q2 < q - 1e-4:
                q, (comps, d, c) = q2, cc
                fail = 0
            else:
                fail += 1
                if fail > 25:
                    s = max(.05, s * .6)
                    fail = 0
        qf = Q(comps, d, c, eps=.08, full=True)
        print("%5.0fs start %d: Q=%.4f (finer grid %.4f) c=%.3f delta=%.4g Lambda=%.4g cap A=%.4g n=%d comps=%s" % (
            time.time() - t0, st, q, qf[0], c, d, qf[1], qf[2], len(comps),
            [("%.5f" % abs(z), "%.5f" % np.angle(z), "%.3g" % r) for z, r in comps]), flush=True)
        glob.append((qf[0], st))
        if time.time() - t0 > tmax:
            break
    print("smallest quotient over all starts:", min(glob))


if __name__ == "__main__":
    main()
