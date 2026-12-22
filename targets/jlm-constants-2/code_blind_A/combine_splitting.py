# Combines the two batches of splitting runs: out_splitting_part1.txt (first version of the script, "mean (spread)"
# of two runs, i.e. single runs mean +- spread/2) and out_splitting.txt (final version, single runs listed).
# Prints log of the mean of the estimates of P (unbiased for P) and the range of the single runs.
import re
import numpy as np

runs, info = {}, {}
for line in open("out_splitting_part1.txt"):
    m = re.match(r"\s*([\d.]+)\s+(\d+)\s+([+-]\d+) \|\s*(-[\d.]+) \(\s*([\d.]+)\)", line)
    if m:
        c, d = float(m[4]), float(m[5])
        runs.setdefault((float(m[1]), int(m[2])), []).extend([c - d / 2, c + d / 2])
for line in open("out_splitting.txt"):
    m = re.match(r"\s*([\d.]+)\s+(\d+)\s+([+-]\d+) \|\s*(-[\d.]+) \(([^)]*)\) \|\s*(\S+)\s+(\S+) \|\s*(\S+)\s+(\S+) \|", line)
    if m:
        key = (float(m[1]), int(m[2]))
        runs.setdefault(key, []).extend(float(x) for x in m[5].split(","))
        info[key] = (int(m[3]), float(m[6]), float(m[7]), float(m[8]))
print("| r | N | N − r² | log P (runs combined) | single runs | explicit bounds | −S_r(N) |")
print("|---|---|---|---|---|---|---|")
for key in sorted(info):
    e = np.array(runs[key])
    X, L, U, S = info[key]
    lme = e.max() + np.log(np.mean(np.exp(e - e.max())))
    assert L <= lme <= U
    print("| %g | %d | %+d | %.1f | %.1f … %.1f (%d) | [%.1f, %.1f] | %.1f |" % (key[0], key[1], X, lme, e.min(), e.max(), len(e), L, U + 0.0, S))
