# Curated by Paata Ivanisvili
"""First verification: exact rational check (ver2.check) of every leaf of the given jsonl files.  usage: verify_exact.py [--text] certificates.jsonl"""
import sys, json, time
import verify_exact_lib as ver2
if "--text" in sys.argv: ver2.TEXT_FORMAT = True; sys.argv.remove("--text"); print("literal format of the text required")
t0 = time.time(); cnt = {}; bad = 0
for fn in sys.argv[1:]:
    for i, line in enumerate(open(fn)):
        if line.startswith("#"): continue
        c = json.loads(line)
        if c["kind"] == "empty": ok = ver2.box_data(c) is None
        elif c["kind"] == "todo": ok = False
        else: ok = ver2.check(c, verbose=True)
        cnt[(c["kind"], ok)] = cnt.get((c["kind"], ok), 0) + 1
        if not ok: bad += 1; print("NOT VERIFIED:", fn, i, c["kind"], {t: c[t] for t in ("k0", "k1", "u", "v", "c0", "c1")}, c.get("rs"), flush=True)
print("leaves:", {"%s %s" % (a, "verified" if b else "FAILED"): n for (a, b), n in sorted(cnt.items())}, "time %.0f s" % (time.time() - t0))
print("ALL VERIFIED" if not bad else "%d NOT VERIFIED" % bad)
