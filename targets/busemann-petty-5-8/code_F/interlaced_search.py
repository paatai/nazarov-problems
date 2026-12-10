"""n = 5 counting model WITH the interlacing constraint (evidence only).

phi piecewise constant: a wide bump of sign s on [b1, e1), narrow bumps of sign -s at tau2 and s at tau3
(sign pattern s,-s,s; s = -1 is the pattern allowed by the interlacing when m = 2), Psi = I^{3/2} phi with
the third coefficient re-solved so that Psi(1) = 0.  Accept if S^-(Psi|(0,1)) = 2 and
   {phi(1-t) > 0} subset {Psi(t) < 0}  and  {Psi(t) > 0} subset {phi(1-t) < 0}   (grid check).
Usage: python3 interlaced_search.py ntrials seed
"""
import sys
import numpy as np


def psi_pc(t, a, c, nu=1.5):
    out = np.zeros_like(t)
    for i, ci in enumerate(c):
        out += ci * (np.clip(t - a[i], 0, None) ** nu - np.clip(t - a[i + 1], 0, None) ** nu)
    return out


def phi_pc(x, a, c):
    idx = np.searchsorted(a, x, side="right") - 1
    ok = (idx >= 0) & (idx < len(c))
    out = np.zeros_like(x)
    out[ok] = np.asarray(c)[idx[ok]]
    return out


def trial(rng, t, s=-1.0):
    t3 = rng.uniform(0.5, 0.99)
    w3 = rng.uniform(1e-3, 0.05)
    t2 = rng.uniform(0.02, t3 - 3e-3)
    w2 = rng.uniform(5e-4, min(0.05, t3 - t2 - 1e-3))
    b1 = rng.uniform(0.0, t2 - 1e-3)
    e1 = rng.uniform(b1 + 1e-3, t2)
    # breakpoints and coefficients (zero pieces in between)
    a = [b1, e1, t2, t2 + w2, t3, min(t3 + w3, 1.0)]
    A = np.array(sorted(set([0.0] + a + [1.0])))
    c1 = s * np.exp(rng.normal(0, 1)) / (e1 - b1)
    c2 = -s * np.exp(rng.normal(0, 1)) / w2
    vals = {}
    for i in range(len(A) - 1):
        mid = 0.5 * (A[i] + A[i + 1])
        vals[i] = c1 if b1 <= mid < e1 else (c2 if t2 <= mid < t2 + w2 else 0.0)
    cvec = np.array([vals[i] for i in range(len(A) - 1)])
    i3 = [i for i in range(len(A) - 1) if t3 <= 0.5 * (A[i] + A[i + 1]) < t3 + w3][0]
    base = cvec.copy(); base[i3] = 0
    e = np.zeros_like(cvec); e[i3] = 1
    cc = -psi_pc(np.array([1.0]), A, base)[0] / psi_pc(np.array([1.0]), A, e)[0]
    if np.sign(cc) != s:
        return None
    cvec[i3] = cc
    P = psi_pc(t, A, cvec)
    sc = np.sign(P[np.abs(P) > 1e-12 * np.abs(P).max()])
    m = int(np.sum(sc[1:] != sc[:-1]))
    if m != 2:
        return ("m", m)
    ph = phi_pc(1 - t, A, cvec)
    ok = not np.any((ph > 0) & (P >= 0)) and not np.any((P > 0) & (ph >= 0))
    return ("ok" if ok else "noint", (A.tolist(), cvec.tolist()))


if __name__ == "__main__":
    N = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2]))
    t = np.linspace(0, 1, 8001)[1:-1]
    stats = {"m2": 0, "ok": 0}
    ex = None
    for _ in range(N):
        r = trial(rng, t)
        if r is None or r[0] == "m":
            continue
        stats["m2"] += 1
        if r[0] == "ok":
            stats["ok"] += 1
            ex = ex or r[1]
    print(f"trials={N}: {stats['m2']} with S^-(phi)=S^-(Psi)=2 and Psi(1)=0 (pattern -,+,-); {stats['ok']} also satisfy the interlacing")
    if ex:
        print("example breakpoints", np.round(ex[0], 5).tolist())
        print("example values     ", np.round(ex[1], 5).tolist())
