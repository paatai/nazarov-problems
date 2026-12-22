# Curated by Paata Ivanisvili
# Which Young channels j are needed for a modest constant? margin of the program at lambda = c d with channels j <= jmax.
# usage: python3 jmax_test.py d D "c1,c2,..." "j1,j2,..."
import sys
from sos_core import build, margin
d, D = int(sys.argv[1]), int(sys.argv[2])
cs = [float(t) for t in sys.argv[3].split(",")]; js = [int(t) for t in sys.argv[4].split(",")]
for jm in js:
    P = build(d, D, jmax=jm)
    out = []
    for c in cs:
        m, _ = margin(P, c * d)
        out.append("%.2f: %s" % (c, "%.1e" % m if m is not None else "infeas/failed"))
    print("d=%d D=%d jmax=%d (%d entries): " % (d, D, jm, len(P.contrib)) + "  ".join(out), flush=True)
