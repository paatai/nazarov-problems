# Curated by Paata Ivanisvili
# Light sanity checks for the audit of targets/packing-cantor-sums-5 (N191). One core.
import numpy as np, math, sys
def setup(a,b):
    da=math.log(2)/math.log(1/a); db=math.log(2)/math.log(1/b)
    return da,db,da+db,math.log(1/a)/math.log(1/b)
def strings(r,m):            # values (1-r)(1+sum_{i=1}^m d_i r^i) and number of nonzero entries
    v=np.array([1-r]); t=np.array([0],dtype=np.int16)
    for i in range(1,m+1):
        s=(1-r)*r**i
        v=np.concatenate([v,v-s,v+s]); t=np.concatenate([t,t+1,t+1])
    o=np.argsort(v,kind='stable'); return v[o],t[o]
def tilted(a,b,mu,kap,lam,ms,rho):
    da,db,s,th=setup(a,b); wp=2/(1-2*b); out=[]
    for m in ms:
        mp=math.ceil(m*th); u,tu=strings(a,m); v,tv=strings(b,mp)
        R=(2+lam)*a**m+a**(m+1)+mu*b**(mp+1)
        lo=np.searchsorted(u,mu*v-R,'left'); hi=np.searchsorted(u,mu*v+R,'right')
        cw=np.concatenate([[0],np.cumsum(2.0**(-(1-kap)*tu))])
        S=float(np.sum(2.0**(-(1-kap)*tv)*(cw[hi]-cw[lo])))
        tot=0.0; den=0.0; T0=rho*(m+mp)
        for k in range(0,m+1):
            ck=np.concatenate([[0],np.cumsum((tu==k))]).astype(float); c=ck[hi]-ck[lo]
            w=c*2.0**(-(k+tv.astype(float))); tot+=float(w.sum()); den+=float(w[(k+tv)>=T0].sum())
        out.append((m,mp,S,tot,den))
    return out
if __name__=="__main__":
    for (a,b) in [(1/4,1/5),(1/8,8**(-(1+5**.5)/2)),(0.32,0.12)]:
        da,db,s,th=setup(a,b); kap=min(1,math.log2(2**(1/s)-1))
        print("a=%.4f b=%.4f s=%.4f theta=%.4f kappa=%.4f D=%.4f"%(a,b,s,th,kap,s*math.log2(1+2**kap)))
        for mu in [(1-a)/(1-b),0.9*(1-a)/(1-b),1.0,0.77]:
            ms=[m for m in (2,4,6,8,10,12) if m*math.log(3)<14.6]
            r=tilted(a,b,mu,kap,1.0,ms,0.35)
            print(" mu=%.4f "%mu+"  ".join("m=%d: tilt %.2f all %.3f dense %.4f"%(m,S,t,d) for m,mp,S,t,d in r))
