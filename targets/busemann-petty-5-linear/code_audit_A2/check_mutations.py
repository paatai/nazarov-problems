# Curated by Paata Ivanisvili
# (1) Does the independent verifier reject wrong certificates?  (2) Does the covering fail if certificates are removed?  (3) Small claims of the text.
import sys, copy, math
src = open('verify_certs.py').read().replace('if __name__ == "__main__": main()', ''); exec(src)
import verify_cover as vc
fn = '../code_A2/certs_n6.txt'; certs = read(fn)
def full(C):
    ok, msg = spectral(C)
    if not ok: return "rejected by (S): "+msg
    sk = None
    if C.near:
        sk = near_ball(C)
        if sk is None: return "rejected near the ball"
    ok, nb, w = condP(C, sk, maxbox=6000); return "accepted" if ok else "rejected by (P)"
def mut(C, name):
    D = copy.copy(C); D.T0 = [r[:] for r in C.T0]; D.T1 = [r[:] for r in C.T1]; D.tau = C.tau[:]; D.sig = C.sig[:]; D.hat = [h[:] for h in C.hat]; D.om = [o[:] for o in C.om]
    f = fmpq
    if name == "unchanged": pass
    elif name == "R larger by 8%": D.R = C.R*f(108, 100)
    elif name == "r smaller by 8%": D.r = C.r*f(92, 100)
    elif name == "T0 times 1.1": D.T0 = [[x*f(11, 10) for x in r] for r in C.T0]
    elif name == "T0 times 0.9": D.T0 = [[x*f(9, 10) for x in r] for r in C.T0]
    elif name == "tau times 1.25": D.tau = [x*f(5, 4) for x in C.tau]
    elif name == "sign of tau": D.tau = [-x for x in C.tau]
    elif name == "sign of sigma": D.sig = [-x for x in C.sig]
    elif name == "Z times 1.3": D.Z = C.Z*f(13, 10)
    elif name == "Z times 0.7": D.Z = C.Z*f(7, 10)
    elif name == "no terms k_j (Proposition 2 not used)": D.hat = []; D.nt = 0
    elif name == "no terms omega_j": D.om = []; D.nom = 0
    elif name == "c-interval 3 times longer": D.c2 = C.c1+3*(C.c2-C.c1)
    elif name == "k_j times 1.5": D.hat = [[t, w*f(3, 2)] for t, w in C.hat]
    return D
names = ["unchanged", "R larger by 8%", "r smaller by 8%", "T0 times 1.1", "T0 times 0.9", "tau times 1.25", "sign of tau", "sign of sigma", "Z times 1.3", "Z times 0.7", "no terms k_j (Proposition 2 not used)", "no terms omega_j", "c-interval 3 times longer", "k_j times 1.5"]
print("# Curated by Paata Ivanisvili\n1. Changed certificates (numbers 0, 1, 2, 8, 20, 45, 80, 110, 123 of certs_n6.txt)")
for nm in names:
    res = [full(mut(certs[i], nm)) for i in (0, 1, 2, 8, 20, 45, 80, 110, 123)]
    print("   %-40s accepted %d, rejected by (S) %d, near the ball %d, by (P) %d" % (nm, res.count("accepted"), sum('(S)' in r for r in res), res.count("rejected near the ball"), res.count("rejected by (P)")))
print("2. Covering with certificates removed")
L = [tuple(C.fl) for C in certs]
import io, contextlib
for i in (0, 1, 5, 60, 118):
    b = io.StringIO()
    with contextlib.redirect_stdout(b): ok = vc.cover(6, L[:i]+L[i+1:])
    print("   without certificate %d c=[%.3f,%.3f] r=%.4f R=%.4f: %s" % ((i,)+L[i]+("still covered" if ok else "not covered",)))
print("3. sup over I of (V_sharp/V_flat)^(1/2), floating point:", end=" ")
from scipy.optimize import brentq
for n in (6, 7):
    def V1(q): return sum(q**k*math.comb(n-1, k)*math.factorial(k+2)*math.factorial(n-1-k)/math.factorial(n+2) for k in range(n))/(sum(q**k for k in range(n))/n)
    def Vf(I): a = (n*I-1)/(n-1); u = 1-a; return (a**3/3+u*(a*a/n+2*a*u/(n*(n+1))+2*u*u/(n*(n+1)*(n+2))))/I
    m = max((math.sqrt(V1(q)/Vf(sum(q**k for k in range(n))/n)), q) for q in [j/20000 for j in range(20001)]); print("n=%d: %.6f" % (n, m[0]), end="; ")
print()
