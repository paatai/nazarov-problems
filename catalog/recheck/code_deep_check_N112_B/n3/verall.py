# Curated by Paata Ivanisvili
"""runs a verifier on every certificate of a list; results are kept in cache_<tool>.txt under the hash of (program source, certificate), so that only new ones are run.
usage: verall.py list.txt tool seconds      tool = v4 (program ./v4fast, source v4.cpp) or w4 (./w4, w4.cpp);   writes out_<tool>.txt for cover3.py"""
import sys, hashlib, subprocess, time, os
LST, tool, TL = sys.argv[1], sys.argv[2], float(sys.argv[3]); prog, src = {"v4": ("./v4fast", "v4.cpp"), "w4": ("./w4", "w4.cpp")}[tool]; T0 = time.time()
S = hashlib.md5(open(src, "rb").read()).hexdigest()[:8]; cf = "cache_%s.txt" % tool; C = {}
if not os.path.exists(cf): open(cf, "w").write("Curated by Paata Ivanisvili\n")
if os.path.exists(cf):
    for l in open(cf):
        w = l.split(" ", 2)
        if len(w) == 3: C[w[0]] = (w[1], w[2].strip())
out, bad, left = [], 0, 0
B = open(LST).read().split("\nCERT ")[1:]
from fractions import Fraction as Fr
cost = {}
if os.path.exists("costs.txt"):                      # cheap certificates first (order only)
    for l in [l for l in open("costs.txt") if l[0] != "#"]: w = l.split(); cost[tuple(Fr(t) for t in w[:4])] = float(w[4])
for c in sorted(B, key=lambda t: 0 if "empty" in t.split("\n")[0] else cost.get(tuple(Fr(q) for q in t.split("\n")[0].split()[2:6]), 500.0)):
    h, body = c.split("\n", 1) if "\n" in c else (c, ""); w = h.split(); body = "\n".join(l for l in body.split("\n") if l and l[0] != "#"); key = S + hashlib.md5((" ".join(w[1:]) + "\n" + body).encode()).hexdigest()[:16]
    if key not in C:
        if time.time() - T0 > TL: left += 1; continue
        fn = "tmpv_%s.txt" % tool; open(fn, "w").write("CERT %s\n%s\n" % (h, body)); t = time.time(); r = subprocess.run([prog, fn, "v"], capture_output=True, text=True).stdout; ok = "verified 1 of 1" in r; d = " ".join(r.split("\n")[0:2] if ok else r.split("\n")).strip()
        C[key] = ("ok" if ok else "FAILED", d); open(cf, "a").write("%s %s %s\n" % (key, C[key][0], d)); print("%s %s %.0f s %s" % (h, C[key][0], time.time() - t, d[:160]), flush=True)
    r = C[key]; bad += r[0] != "ok"; out.append("cert %s %s %s | %s" % (w[0], w[1], r[0], r[1]))
n = len(out); open("out_%s.txt" % tool, "w").write("Curated by Paata Ivanisvili\n# %s, source %s md5 %s...\n" % (prog, src, S) + "\n".join(out) + "\nverified %d of %d\n" % (n - bad, n + left)); print("%s: %d ok, %d failed, %d not yet run" % (tool, n - bad, bad, left))
