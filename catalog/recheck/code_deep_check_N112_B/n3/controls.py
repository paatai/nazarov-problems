# Curated by Paata Ivanisvili
"""negative controls: a correct certificate (box [.381,.46]x[1.0523,1.25]) is changed in ten ways; both verifiers must accept numbers 0 and 6 and reject all others.  usage: controls.py v4|w4 [numbers]"""
import subprocess, sys
T = [("CERT " + c).strip("\n").split("\n") for c in open("certificates.txt").read().split("\nCERT ")[1:]]; o = [c for c in T if "joint 381/1000 23/50 10523/10000 5/4" in c[0]][0]
f = lambda i, j, g: lambda c: c.__setitem__(i, " ".join(str(g(float(t))) if q == j else t for q, t in enumerate(c[i].split())))
def box(new): return lambda c: c.__setitem__(0, " ".join(c[0].split()[:3] + new.split()))
D = [("original", lambda c: None), ("box enlarged so that it contains the ball", box("381/1000 23/50 1 5/4")), ("box enlarged in k", box("36/100 61/100 1 5/4")), ("T0: first entry with the wrong sign", f(3, 0, lambda t: -t)), ("T1: first entry with the wrong sign", f(4, 0, lambda t: -t)),
     ("area multiplier a1 times -1", f(7, 10, lambda t: -t)), ("mX0 larger by 20 percent (still valid)", f(7, 0, lambda t: 1.2 * t)), ("a too large (max h bound violated)", f(1, 0, lambda t: 1.1 * t)), ("one Bernstein coefficient negative", f(8, 5, lambda t: -1.0)), ("constant k0 larger by 100", f(7, 6, lambda t: t + 100)), ("linear term mX0 times -1", f(7, 0, lambda t: -t))]
GOOD = {0, 6}   # number 6 is a correct certificate: X>=1/b^2-1=-.14, so Phi grows by at most .2*999.5*.14=28, and the margin is at least 44
print("Curated by Paata Ivanisvili") if len(sys.argv) < 3 else None
sel = [int(t) for t in sys.argv[2:]] or range(len(D)); prog = {"v4": "./v4fast", "w4": "./w4"}[sys.argv[1]]
for i in sel:
    c = list(o); D[i][1](c); fn = "tmp_ctrl_%s.txt" % sys.argv[1]; open(fn, "w").write("\n".join(c) + "\n"); r = subprocess.run([prog, fn], capture_output=True, text=True); a = "verified 1 of 1" in r.stdout
    print("%s %d %-45s %s %s" % (sys.argv[1], i, D[i][0], "accepted" if a else "rejected", ("" if a else (r.stdout.split("\n")[0].split("FAILED")[-1].strip()[:90] or r.stderr.strip()[:90]))), "" if a == (i in GOOD) else "   <-- UNEXPECTED", flush=True)
