# Curated by Paata Ivanisvili
import sys,time,json
from lpfull import *
from cert13 import grid, poly_xe
def lp(A,b,fixed,m):
    """maximize margin with some coefficients fixed"""
    free=[j for j in range(m) if j not in fixed]
    bb=b+sum(A[:,j]*float(v) for j,v in fixed.items()) if fixed else b.copy()
    AA=A[:,free]
    if len(free)==0: return bb.min(),{}
    # orthogonalize
    U,s,Vt=np.linalg.svd(AA,full_matrices=False)
    n=len(bb); Q=U*np.sqrt(n)
    r=linprog(np.r_[np.zeros(len(free)),-1.0],A_ub=np.c_[-Q,np.ones(n)],b_ub=bb,bounds=[(-1e7,1e7)]*len(free)+[(None,1e3)],method='highs')
    if r.status!=0: return -9,{}
    y=Vt.T@((r.x[:-1]*np.sqrt(n))/s); return -r.fun,{j:y[i] for i,j in enumerate(free)}
if __name__=="__main__":
    H,K=int(sys.argv[1]),int(sys.argv[2]); keep=float(sys.argv[3]) if len(sys.argv)>3 else 0.5
    F=nullspace_forms(H,K); pts=grid(); rows=matrix(H,None,K,pts,F)
    M=np.array([[float(v.mid()) for v in r] for r in rows]); b=M[:,0]; A=M[:,1:]; m=A.shape[1]
    print("cond",np.linalg.cond(A/np.abs(A).max(axis=0)), "colmax",np.abs(A).max(axis=0))
    m0,sol=lp(A,b,{},m); print("start",m0); fixed={}
    order=sorted(range(m),key=lambda j:-np.abs(A[:,j]).max()*1.0)
    if len(sys.argv)<=4: order=order[::-1]
    for idx,j in enumerate(order):
        target=m0*(1-(1-keep)*(idx+1)/m); done=False
        for den in (1,2,3,4,5,6,8,10,12,16,20,25,30,40,50,60,80,100,200,500,1000,2000,5000,10000,20000,50000,100000):
            best=None
            c0=round(sol[j]*den)
            for num in (c0,c0-1,c0+1):
                f=dict(fixed); f[j]=Fr(num,den); mm,s2=lp(A,b,f,m)
                if mm>=target and (best is None or mm>best[0]): best=(mm,f,s2)
            if best: fixed=best[1]; mm=best[0]; sol=dict(best[2]); done=True; print("coef",j,"=",fixed[j],"margin %.5f"%mm,flush=True); break
        if not done: print("failed at",j); break
    json.dump({"H":H,"K":K,"c":[str(fixed[j]) for j in range(m)]},open("round_%d_%d.json"%(H,K),"w"))
