# Curated by Paata Ivanisvili
"""Runs the certificates (C3)-(C6) for the zones i = 0,...,9 one by one and for all zones i >= 10 at once (T_i in the ball [0,T_10])."""
import sys, time, scaled, chain
from scaled import *
from zone_far import Far
def zones():
    d = chain.run(verbose=False); K = dm = dp = None
    for i in range(11):
        if i < 10: Z = Far(i, Scale(d["T"][i]), d["z"][i], d["G"][i], d["Lam"][i], d["ratio"][i], d["Lam"][i+1], K, dm, dp)
        else:
            S = Scale(d["T"][10], True); z = hull("0.7994812", "0.7994815"); L = chain.g_(S, z)
            Z = Far(10, S, z, hull("0.08197", "0.081975"), L, hull("0.200517", "0.200520"), L, K, dm, dp)
        yield Z; K, dm, dp = Z.Kn, Z.dmn, Z.dpn
if __name__ == "__main__":
    scaled.ctx.prec = 300; t0 = time.time(); ok = True; only = [int(a) for a in sys.argv[1:]]
    for Z in zones():
        print("zone %s" % (Z.i if Z.i < 10 else ">=10")); Z.C3()
        if not only or Z.i in only: Z.C4(); Z.C5(); Z.C6()
        ok = ok and Z.ok; print("   time %.0f s" % (time.time()-t0), flush=True)
    print("ALL CERTIFIED" if ok else "SOMETHING FAILED")
