"""Summarise out_law*_n*.txt produced by saw_max (columns: M_n count log2count/n turns free closed bif free_min minbif maxbif;
the turn statistics refer to the first maximal SAW found). Run: python3 summarize.py > summary_A.txt"""
import glob
import re
import statistics as st

LAWS = {0: "Bern(1/2)", 1: "Bern(0.2)", 2: "Bern(0.8)", 3: "unif{0,1,2}", 4: "{0:.5,1:.3,3:.2}"}
rows = []
for f in glob.glob("out_law*_n*.txt"):
    law, n = map(int, re.findall(r"out_law(\d+)_n(\d+)", f)[0])
    data = [list(map(float, l.split())) for l in open(f) if l.strip() and not l.startswith("#")]
    if data:
        rows.append((law, n, data))
print("law  n  samples | med log2(count)/n  min  P(count=1) | turns/n free/turns(1st) bif/n(1st) | maxbif/n  P(maxbif=0)")
for law, n, d in sorted(rows):
    lg = [r[2] for r in d]
    turns = [r[3] for r in d]
    free = [r[4] / r[3] for r in d if r[3] > 0]
    bif = [r[6] for r in d]
    mb = [r[9] for r in d]
    print(f"{law} {LAWS[law]:>16} {n:3d} {len(d):4d} | {st.median(lg):.3f} {min(lg):.3f} {sum(1 for r in d if r[1] == 1) / len(d):.2f} | "
          f"{st.mean(turns) / n:.2f} {st.mean(free):.2f} {st.mean(bif) / n:.3f} | {st.mean(mb) / n:.3f} {sum(1 for x in mb if x == 0) / len(d):.2f}")
