# Curated by Paata Ivanisvili
# Does verify_certs3.py reject wrong certificates of the type of part A3?  usage: python3 check_mutations3.py ../code_A3/certs_n5.txt
import sys, copy
from flint import fmpq
import verify_certs3 as W
certs = W.read3(sys.argv[1]); idx = [i for i in (1, 12, 25, 40, 60, 80, 100, 120, len(certs)-1) if i < len(certs)]
def full(C):
    ok, msg = W.spectral3(C)
    if not ok: return "S"
    sk = None
    if C.near:
        sk = W.near_ball3(C)
        if sk is None: return "N"
    return "ok" if W.condP3(C, sk, maxbox=8000 if not C.near else 60000)[0] else "P"
f = fmpq
def mut(C, nm):
    D = copy.copy(C)
    if nm == "R larger by 8%": D.R = C.R*f(108, 100)
    if nm == "r smaller by 8%": D.r = C.r*f(92, 100)
    if nm == "T0 times 0.9": D.T0 = [[x*f(9, 10) for x in r] for r in C.T0]
    if nm == "T0 times 1.1": D.T0 = [[x*f(11, 10) for x in r] for r in C.T0]
    if nm == "T1 times 1.5": D.T1 = [[x*f(3, 2) for x in r] for r in C.T1]
    if nm == "T1 times 0.5": D.T1 = [[x*f(1, 2) for x in r] for r in C.T1]
    if nm == "sign of tau": D.tau = [-x for x in C.tau]
    if nm == "sign of sigma": D.sig = [-x for x in C.sig]
    if nm == "Z times 1.3": D.Z = C.Z*f(13, 10)
    if nm == "Z times 0.7": D.Z = C.Z*f(7, 10)
    if nm == "no terms w_j (Lemma 1 not used)": D.F = []; D.nF = 0
    if nm == "no terms k_j (Proposition 2 not used)": D.hat = []; D.nt = 0
    if nm == "w_j times 2": D.F = [(a, k, 2*w) for a, k, w in C.F]
    return D
print("# Curated by Paata Ivanisvili\nchanged certificates, numbers %s of %s" % (idx, sys.argv[1]))
for nm in ["unchanged", "R larger by 8%", "r smaller by 8%", "T0 times 0.9", "T0 times 1.1", "T1 times 1.5", "T1 times 0.5", "sign of tau", "sign of sigma", "Z times 1.3", "Z times 0.7", "no terms w_j (Lemma 1 not used)", "no terms k_j (Proposition 2 not used)", "w_j times 2"]:
    r = [full(mut(certs[i], nm)) for i in idx]; print("   %-40s accepted %d, rejected by (S) %d, near the ball %d, by (P) %d" % (nm, r.count("ok"), r.count("S"), r.count("N"), r.count("P"))); sys.stdout.flush()
