"""Paper audit 1 (version 3): checks of two statements of Section 8.6 against the shipped logs in ../code/large_search.

(1) "For the 1-separated sets in these families no ratio to the consecutive integers below 0.67 was found":
    list every logged ratio below 0.70 together with the smallest gap of the set, when the log reports it.
(2) "fewer than ten gaps of size between 1.5 and 1.8": the gaps > 1.01 of the dense optima with V = 8.

usage: python3 logs_check.py > logs_check.txt
"""
import os
import re

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code", "large_search")

print("(1) logged ratios below 0.70")
for name in sorted(os.listdir(D)):
    if not (name.startswith("log_") and name.endswith(".txt")) or name == "log_free.txt":
        continue
    for line in open(os.path.join(D, name)):
        if line.startswith("#") or line.startswith("  ") or "Warning" in line:
            continue
        mg = re.search(r"minGap=([0-9.]+)", line)
        for m in re.finditer(r"(ratio_int|ratio|sturm|period2|dil)[ =(]+([0-9]\.[0-9]+)", line):
            r = float(m.group(2))
            if r < 0.70:
                sep = "" if mg is None else ("  minGap=%s (1-separated: %s)" % (mg.group(1), float(mg.group(1)) >= 1))
                print("  %-18s %-9s %.4f%s | %s" % (name, m.group(1), r, sep, line.strip()[:70]))

print("\n(2) dense optima, V = 8: gaps > 1.01 as logged")
for line in open(os.path.join(D, "log_dense.txt")):
    if line.startswith("N=") and "V=8.00" in line:
        n = re.search(r"#gaps>1.01=(\d+)", line).group(1)
        sizes = [float(x) for x in re.search(r"sizes \[([^\]]*)\]", line).group(1).split(",")]
        big = sorted(x for x in sizes if x > 1.01)
        print("  %s: #gaps>1.01 = %s, logged large gaps %s, below 1.5: %s"
              % (line.split()[0], n, big, [x for x in big if x < 1.5]))
print("  (the log lists at most 8 gaps; for N=64 the ninth gap is 1.530 in the unshipped out_dense.json)")
