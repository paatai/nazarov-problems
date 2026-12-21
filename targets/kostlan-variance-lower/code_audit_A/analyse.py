#!/usr/bin/env python3
"""Summarise outputs of bigbump_audit_s2.py.  Usage: python3 analyse.py out_n400.txt [out_n900.txt ...]"""
import sys
import numpy as np


def load(fn):
    hdr, meta, rows = None, [], []
    for line in open(fn):
        if line.startswith("# N_f"):
            hdr = line[2:].split()
        elif line.startswith("#"):
            meta.append(line.strip())
        elif line.strip():
            rows.append([int(v) for v in line.split()])
    return hdr, meta, np.array(rows, float)


def ms(x):
    return "%8.3f (%.3f)" % (x.mean(), x.std(ddof=1) / np.sqrt(len(x)))


for fn in sys.argv[1:]:
    hdr, meta, D = load(fn)
    col = {h: D[:, i] for i, h in enumerate(hdr)}
    M = len(D)
    print("=" * 100)
    print(fn, " samples:", M)
    for m in meta:
        print("  ", m)
    Nf = col["N_f"]
    print("E N(f_n) = %s   [control copy: %s]" % (ms(Nf), ms(col["N_f0"])))
    print("paired Phi(y) - E N  (mean (s.e.)):")
    for h in hdr:
        if h.startswith("Phi_y"):
            print("   y=%-8s %s" % (h[5:], ms(col[h] - Nf)))
    print("per t (T = a t):  Psi(t)-EN | P(N(h_t)!=N(g)) | E N_in (gain) | E crit(B°) | E bd(dB) | E slack | min slack | #slack<0")
    for h in hdr:
        if h.startswith("Nht_T"):
            T = h[5:]
            Nht, Ng = col["Nht_T" + T], col["Ng_T" + T]
            Nin, crit, bd, sl = col["Nin_T" + T], col["crit_T" + T], col["bd_T" + T], col["slack_T" + T]
            print("   T=%-6s %s | %.4f | %s | %s | %s | %s | %d | %d" % (
                T, ms(Nht - Nf), np.mean(Nht != Ng), ms(Nin), ms(crit), ms(bd), ms(sl), sl.min(), np.sum(sl < 0)))
