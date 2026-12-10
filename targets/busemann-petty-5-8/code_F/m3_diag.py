"""Diagnostic for N2' (evidence only).

(a) histogram of S^-(Psi) over the random profiles of interlaced_m3.py (S^-(phi) = 3, Psi(1) = 0, F3 end signs on phi);
(b) targeted: the N1 profile (+,-,+ bumps at 0.02, 0.48, 0.50, width 0.01) plus a 4th bump of sign - at tau4 with mass c4,
    the third mass re-solved so that Psi(1) = 0; count S^-(Psi) over a grid of (tau4, c4), and with interlacing.
"""
import numpy as np
from collections import Counter
from interlaced_search import psi_pc, phi_pc
from interlaced_m3 import trial

t = np.linspace(0, 1, 6001)[1:-1]
rng = np.random.default_rng(5)
for s in (1.0, -1.0):
    hist = Counter()
    for _ in range(4000):
        r = trial(rng, t, s)
        if r is None:
            hist["rejected"] += 1
        elif r[0] == "m":
            hist[r[1]] += 1
        else:
            hist["3+ends"] += 1
    print(f"(a) s={s:+.0f}: histogram of S^-(Psi) (4000 trials):", dict(sorted(hist.items(), key=str)))


def count(P):
    thr = 1e-12 * np.abs(P).max()
    sc = np.sign(P[np.abs(P) > thr])
    return int(np.sum(sc[1:] != sc[:-1])), sc


w = 0.01
base_tau = [0.02, 0.48, 0.50]
base_c = [0.2396784586, -1.715784181]
res = Counter(); ex = None; nint = 0
for tau4 in np.linspace(0.52, 0.985, 94):
    for c4 in -np.logspace(-4, 1, 60):
        A = [0.0]; C = []
        taus = base_tau + [tau4]
        cs = base_c + [None, c4]
        for tj, cj in zip(taus, cs):
            if tj > A[-1] + 1e-12:
                A.append(tj); C.append(0.0)
            A.append(tj + w); C.append(np.nan if cj is None else cj / w)
        A.append(1.0); C.append(0.0)
        A = np.array(A); C = np.array(C)
        i3 = int(np.where(np.isnan(C))[0][0])
        base = np.nan_to_num(C); e = np.zeros_like(base); e[i3] = 1
        cc = -psi_pc(np.array([1.0]), A, base)[0] / psi_pc(np.array([1.0]), A, e)[0]
        if cc <= 0:
            res["c3<=0"] += 1
            continue
        C = base.copy(); C[i3] = cc
        P = psi_pc(t, A, C)
        m, sc = count(P)
        res[m] += 1
        if m == 3:
            ph = phi_pc(1 - t, A, C)
            ok = not np.any((ph > 0) & (P >= 0)) and not np.any((P > 0) & (ph >= 0))
            nint += ok
            if ex is None:
                ex = (tau4, c4, cc * w, sc[0], sc[-1])
print("(b) N1 + 4th negative bump: histogram of S^-(Psi):", dict(sorted(res.items(), key=str)), "; interlaced among m=3:", nint)
if ex:
    print("    first m=3 example: tau4=%.4f c4=%.5g c3=%.6g, first/last sign of Psi = %+d/%+d" % ex)
