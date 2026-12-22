# Curated by Paata Ivanisvili
"""Search and exactly verify finite-d certificates: beta rational; coefficients of (X'+e'+c)^k P(X_{l0}+X',e) >=0 (scaled variables), univariate ones for l<l0."""
import sys,json,time,os
from polya import *
def exact_ok(H,d,F,cf,l0,k,c,ps):
    P={}
    P=dict(ps[0])
    for a,p in zip(cf,ps[1:]): P=padd(P,p,a)
    _,A=build2(H,d,None,l0,k,c,[P]); return all(r[0]>=0 for r in A) , min((r[0] for r in A))
def run(H,d,out):
    F=nullspace_forms(H,0); ps=polys_fd(H,d,F); t0=time.time()
    for l0,k,c in ((3,0,'1'),(3,4,'1/20'),(3,8,'1/20'),(4,12,'1/20'),(4,18,'1/20'),(5,24,'1/20'),(5,32,'1/20'),(5,32,'1/50'),(6,40,'1/20')):
        _,A=build2(H,d,F,l0,k,Fr(c),ps); v,cf=solve(A)
        print("s=%d d=%d l0=%d k=%d c=%s margin %s (%.0fs)"%(2*H-1,d,l0,k,c,None if v is None else '%.4g'%v,time.time()-t0),flush=True)
        if v is not None and v>8e-4:
            for dig in range(2,16):
                r=[Fr(round(x*10**dig),10**dig) for x in cf]; ok,mn=exact_ok(H,d,F,r,l0,k,Fr(c),ps)
                if ok and mn>0:
                    B={(H,0):Fr(1)}
                    for a,f in zip(r,F):
                        for kk,vv in beta(f).items(): B[kk]=B.get(kk,0)+a*vv
                    out.append({"s":2*H-1,"d":d,"H":H,"l0":l0,"k":k,"c":c,"digits":dig,"null":[str(x) for x in r],"beta":{"%d,%d"%kk:str(vv) for kk,vv in B.items() if vv!=0}})
                    print("   EXACT certificate, digits %d"%dig,flush=True); return True
            print("   rounding failed")
    return False
if __name__=="__main__":
    fn=sys.argv[1]; out=json.load(open(fn)) if os.path.exists(fn) else []
    for spec in sys.argv[2:]:
        H,d=map(int,spec.split(':'))
        if any(o["s"]==2*H-1 and o["d"]>=d for o in out): continue
        run(H,d,out); json.dump(out,open(fn,"w"))
