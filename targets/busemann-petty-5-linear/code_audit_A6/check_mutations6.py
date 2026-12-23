# Curated by Paata Ivanisvili
# Does verify_certs6.py reject wrong certificates of part A6, and does the covering fail without some of them?  usage: python3 check_mutations6.py ../code_A6/certs_n13.txt
import sys, os, copy, io, contextlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify_certs6 as VC, verify_cover6 as CO
f = VC.W.fmpq; certs = VC.read6(sys.argv[1]); idx = [i for i, C in enumerate(certs) if C.tr][::12]
def full(C):
    if not VC.spectral6(C)[0]: return "S"
    return "ok" if VC.W.condP3(C, None, maxbox=9000)[0] else "P"
def mut(C, nm):
    D = copy.copy(C)
    if nm == "no terms (i,t,q)": D.tr = []
    if nm == "q times 3/2": D.tr = [(i, t, w*f(3, 2)) for i, t, w in C.tr]
    if nm == "t replaced by -t+0.2": D.tr = [(i, f(1, 5)-t, w) for i, t, w in C.tr]
    if nm == "m3 = m5 = k0 = 0": D.m3 = D.m5 = D.k0 = f(0)
    if nm == "k0 larger by 0.01": D.k0 = C.k0+f(1, 100)
    if nm == "k0 smaller by 0.01": D.k0 = C.k0-f(1, 100)
    if nm == "R larger by 5%": D.R = C.R*f(105, 100)
    if nm == "r smaller by 5%": D.r = C.r*f(95, 100)
    if nm == "sign of tau": D.tau = [-x for x in C.tau]
    return D
print("# Curated by Paata Ivanisvili\n1. changed certificates, numbers %s (all with terms (i,t,q))" % idx)
for nm in ["unchanged", "no terms (i,t,q)", "q times 3/2", "t replaced by -t+0.2", "m3 = m5 = k0 = 0", "k0 larger by 0.01", "k0 smaller by 0.01", "R larger by 5%", "r smaller by 5%", "sign of tau"]:
    r = [full(mut(certs[i], nm)) for i in idx]; print("   %-24s accepted %d, rejected by (S) %d, by (P) %d" % (nm, r.count("ok"), r.count("S"), r.count("P"))); sys.stdout.flush()
print("2. covering")
for nm, L in (("without the certificates near the ball", [c for c in certs if not c.near]), ("without the 111 certificates with terms (i,t,q)", [c for c in certs if not c.tr])):
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): ok = CO.cover(13, L, limit=400000)
    except AssertionError: ok = False
    print("   %s: %s" % (nm, "still covered" if ok else "not covered"))
