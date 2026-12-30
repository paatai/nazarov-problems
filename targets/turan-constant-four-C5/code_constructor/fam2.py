# Curated by Paata Ivanisvili
# As fam.py, but with the correct right side (4/|E|)|F|, F = -m/L + i(nu-lambda), nu = Im(q'/q)(b), b = min E = 0, L = 1; quotient for the better one of the two extreme lambda.
import numpy as np, sys, time
from rkl import *
from fam import lists, zeros
def ub2(lam,T,E,N=40):
    X,W,cap=eq(E,N); lam=np.sort(lam); m=len(T); leb=sum(b-a for a,b in E); res=[]
    X2=np.concatenate([X,[1e-7]])
    for top in (True,False):
        h,lq=hk(lam,T,X2,top); nu=lq[-1].imag; re=lq[-1].real; l=lam[-1] if top else lam[0]
        G=np.exp(W @ np.log(np.abs(h[:-1]))); A=np.sqrt(m*m+(l-nu)**2)
        res.append((G.sum()/(4*cap/leb)/A, np.abs(h[:-1]).sum(1).max()/A, re/m, (l-nu)/(max(lam)-min(lam))))
    return res
if __name__=="__main__":
    rng=np.random.default_rng(1); setprec(int(sys.argv[3])); E=eval(sys.argv[4]) if len(sys.argv)>4 else [(0,1)]
    for m in eval(sys.argv[1]):
        for s in eval(sys.argv[2]):
            rows=[]; t0=time.time()
            for nl,lam in lists(m,s*m,rng):
                for nz,T in zeros(m,rng):
                    try: r=ub2(np.array(lam),np.array(T),E)
                    except Exception as ex: print("fail",nl,nz,ex); continue
                    u=min(r[0][0],r[1][0]); p=min(r[0][1],r[1][1]); rows.append((u,p,nl,nz,r[0][2],max(r[0][0],r[1][0])))
            rows.sort(key=lambda r:-r[0]); pp=sorted(rows,key=lambda r:-r[1])
            print("m=%d s=%.2f: worst (UB') %.4f (%s; %s; Re q'/mq(0)=%.2f) | 2nd %.4f (%s; %s; %.2f) || worst pointwise %.4f (%s; %s) || worst of BOTH lambda %.4f [%.0fs]"%(m,s,rows[0][0],rows[0][2],rows[0][3],rows[0][4],rows[1][0],rows[1][2],rows[1][3],rows[1][4],pp[0][1],pp[0][2],pp[0][3],max(r[5] for r in rows),time.time()-t0),flush=True)
