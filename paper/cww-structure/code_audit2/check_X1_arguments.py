# Curated by Paata Ivanisvili
"""Records the smallest argument v (lambda-value/T^4) with which X1 (inverse of lambda_{i+1} on dom_1) is evaluated in the certificate (C5) and compares it with
lambda_{i+1}(e_{i+1})/T^4 = 0.09 ((sqrt3-e_{i+1})/T)^4 <= 0.09 rho^4: below this value the cut at `ye` in X1 would not be an enclosure."""
import sys, io, contextlib; sys.path.insert(0,'/tmp/aud/inst')
import run_zones, scaled, zone_ends
from scaled import *
scaled.ctx.prec=300; rec=[]
old=zone_ends.Ends.X1
def X1(s,L): rec.append((float(lo(L)),float(up(L)))); return old(s,L)
zone_ends.Ends.X1=X1
old0=zone_ends.Ends.X0; rec0=[]
def X0(s,L): rec0.append((float(lo(L)),float(up(L)))); return old0(s,L)
zone_ends.Ends.X0=X0
for Z in run_zones.zones():
    b=io.StringIO(); rec.clear(); rec0.clear()
    with contextlib.redirect_stdout(b): Z.C3(); Z.C4(); Z.C5()
    r4=float(up(sq(sq(s:=Z.rho)))); mn=min(a for a,_ in rec)
    print("zone %2d: calls %5d, smallest argument of X1 %.5f, limit 0.09 rho^4 = %.5f  %s ; X0 arguments in [%.4f,%.4f]"%(Z.i,len(rec),mn,.09*r4,"ok" if mn>.09*r4 else "NOT COVERED",min(a for a,_ in rec0) if rec0 else 0,max(b for _,b in rec0) if rec0 else 0),flush=True)
