# Curated by Paata Ivanisvili
"""Driver for zone.py: certified facts for all zones.  Zones 0..6 with the exact chain values, "zone 7" = all i>=7 (T in [0,0.00004]).
Usage: python3 run_zones.py            (needs chain_enclosures.json and left_slopes.json, written by chain.py and leftfun.py)"""
import sys, json
from zone import *
from leftfun import load_chain
LP = ["0.1686", "0.1468", "0.1341", "0.13", "0.13", "0.13", "0.13", "0.13", "0.13"]        # Lambda_i^+
LMs = ["0.1525", "0.119", "0.0985", "0.0922", "0.0906", "0.0902", "0.0902", "0.0902"]      # Lambda_i^-
YC = [0.452, 0.365, 0.336, 0.332, 0.331, 0.331, 0.331, 0.331]                              # x_c=s3-T_i*y_c
Y5 = ["0.4461", "0.335", "0.305", "0.302", "0.30", "0.30", "0.30", "0.30"]
Y4 = ["0.96", "0.92", "0.88", "0.88", "0.88", "0.88", "0.88", "0.88"]
def setup():
    T, z = load_chain(); K0 = json.load(open('left_slopes.json'))
    TT = I(0, "0.00004"); zz = I("0.79947", "0.7995"); F = {}
    assert T[7] < arb("0.00004")                                 # z_j in zz for j>=7 : chain.py
    r = yh(ONE, 1-2*zz, TT); p = psih(ONE, 1-2*zz, TT)
    w = arb(0).union(hi(2*p)*arb("1.01"))                        # F_j=2 sum_k 2^k psih_{j+k} (T_{j+k}/T_j)^5 <= 2 sup psih/(1-2*0.2006^5)
    assert 1/(1-2*hi(r)**5) < arb("1.01")
    for _ in range(4): w = 2*p+2*r**5*w
    F[7] = w; Z = []
    for j in range(6, -1, -1):
        r = T[j+1]/T[j]; F[j] = 2*psih(ONE, 1-2*z[j], T[j])+2*r**5*F[j+1]
    for i in range(7):
        Z.append(Zone(i, T[i], T[i+1]/T[i], z[i], F[i], F[i+1], arb(K0.get(str(i), 1e9)), arb(K0[str(i+1)])))
    Z.append(Zone(7, TT, yh(ONE, 1-2*zz, TT), zz, F[7], F[7], arb(K0['7']), arb(K0['7'])))
    return Z
if __name__ == "__main__":
    Z = setup(); done = {}
    todo = [int(x) for x in sys.argv[1:]] or [1, 0, 2, 3, 4, 5, 6, 7]
    if 0 in todo and 1 not in todo: Z[1].graph(YC[1]); Z[1].levels(); Z[1].ends(LP[1], LMs[1])
    for i in todo:
        s = Z[i]; print("ZONE", i if i < 7 else ">=7", ": T=%s F_i=%s lambda_i(a_i)/T^4=%s Y(N_i) in [1-%s,1+%s]" % (s.T.str(8), s.F.str(8), s.l0.str(6), s.dm.str(3, radius=False), s.dp.str(3, radius=False)), flush=True)
        s.graph(YC[i]); s.levels(); s.ends(LP[i], LMs[i]); s.far(LP[i+1], Y5[i], Y4[i], nxt=Z[1] if i == 0 else None)
        print("  CERTIFIED zone %s : x_c=%s q_{i+1}<=%s e_{i+1}<=%s" % (i if i < 7 else ">=7", (S3-s.T*s.yc).str(8), (S3-s.T*s.yL).str(8), (S3-s.T*s.ye).str(8)), flush=True)
    print("ALL ZONES CERTIFIED" if len(todo) == 8 else "done")
