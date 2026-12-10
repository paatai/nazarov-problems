"""n = 5 counting model, m = 3, with interlacing AND the end-sign constraints of Prop. F3 (evidence only).

phi piecewise constant on a random partition with blocks of signs s,-s,s,-s (s = sign(r_e - 1)), random
zero gaps allowed inside blocks except at the two ends (phi has sign s near tau = 0 and -s near tau = 1);
the last nonzero value is re-solved so that Psi(1) = 0 (rejected if its sign flips).  Accept if
S^-(Psi|(0,1)) = 3, Psi has sign s near t = 0 and -s near t = 1 (Prop. F3(a),(c)), and the interlacing
{phi(1-t) > 0} subset {Psi < 0}, {Psi > 0} subset {phi(1-t) < 0} holds on the grid.
Usage: python3 interlaced_m3.py ntrials seed
"""
import sys
import numpy as np
from interlaced_search import psi_pc, phi_pc


def trial(rng, t, s):
    cuts = np.sort(rng.uniform(0, 1, 3))
    blocks = [(0.0, cuts[0]), (cuts[0], cuts[1]), (cuts[1], cuts[2]), (cuts[2], 1.0)]
    A, C = [0.0], []
    for b, (lo, hi) in enumerate(blocks):
        sign = s * (-1) ** b
        L = hi - lo
        k = rng.integers(1, 4)
        pts = np.sort(rng.uniform(lo, hi, 2 * k))
        if b == 0:
            pts[0] = lo
        if b == 3:
            pts[-1] = hi
        for j in range(k):
            a0, a1 = pts[2 * j], pts[2 * j + 1]
            if a0 > A[-1] + 1e-12:
                A.append(a0); C.append(0.0)
            if a1 > A[-1] + 1e-9:
                A.append(a1); C.append(sign * np.exp(rng.normal(0, 1.5)) / max(L, 1e-3))
    if A[-1] < 1.0:
        A.append(1.0); C.append(0.0)
    A = np.array(A); C = np.array(C)
    nz = np.nonzero(C)[0]
    if len(nz) < 4:
        return None
    i3 = nz[-1]
    base = C.copy(); base[i3] = 0
    e = np.zeros_like(C); e[i3] = 1
    cc = -psi_pc(np.array([1.0]), A, base)[0] / psi_pc(np.array([1.0]), A, e)[0]
    if np.sign(cc) != np.sign(C[i3]):
        return None
    C[i3] = cc
    P = psi_pc(t, A, C)
    thr = 1e-12 * np.abs(P).max()
    sc = np.sign(P[np.abs(P) > thr])
    m = int(np.sum(sc[1:] != sc[:-1]))
    if m != 3 or sc[0] != s or sc[-1] != -s:
        return ("m", m)
    ph = phi_pc(1 - t, A, C)
    ok = not np.any((ph > 0) & (P >= 0)) and not np.any((P > 0) & (ph >= 0))
    return ("ok" if ok else "noint", (A.tolist(), C.tolist()))


if __name__ == "__main__":
    N = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2]))
    t = np.linspace(0, 1, 6001)[1:-1]
    for s in (1.0, -1.0):
        n3 = nok = 0; ex = None
        for _ in range(N):
            r = trial(rng, t, s)
            if r is None or r[0] == "m":
                continue
            n3 += 1
            if r[0] == "ok":
                nok += 1; ex = ex or r[1]
        print(f"s={s:+.0f}, trials={N}: {n3} with S^-(phi)=S^-(Psi)=3, Psi(1)=0 and F3 end signs; {nok} also interlaced")
        if ex:
            print("  example breakpoints", np.round(ex[0], 5).tolist())
            print("  example values     ", np.round(ex[1], 5).tolist())
