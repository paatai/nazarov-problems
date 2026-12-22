# L2 version: |int |D|G (A-Abar)| <= ||dG/dpsi||_2 ||A-Abar||_2 ; exact structure at x=0
from lp3 import *
def solve2(B,pts,Abox,rounds=14,cap=1e3,verbose=True,tol=1e-6,margin=0.0,l2=True,eq=None):
    data=[]
    for rho,x in pts:
        loc,ker=B.comp(rho,x); lo,hi=Abox(rho,x*c_,x); data.append((loc,ker,lo,hi))
    nc=len(B.oms)+2; rows=[];rhs=[]; n=B.n
    def worst(K,lo,hi):
        m=(lo+hi)/2; d=(hi-lo)/2
        if not l2: return np.where(K>0,lo,hi)
        nk=np.sqrt(np.sum(K*K)); return m-(np.sqrt(np.sum(d*d))*K/nk if nk>0 else 0)
    def add(ip,ic,A):
        loc,ker,lo,hi=data[ip]; r=loc[:,ic]+ker[:,ic]@A; rho,x=pts[ip]; q=x*x+(rho-1)**2
        sc=q+1e-3 if ic==0 else 1.; tt=x*x if ic==0 else margin*q
        rows.append(np.r_[-r[1:],tt]/sc); rhs.append(r[0]/sc)
    for ip in range(len(pts)):
        for ic in range(nc): add(ip,ic,(data[ip][2]+data[ip][3])/2)
    c=np.zeros(n+1); c[-1]=-1
    for it in range(rounds):
        res=linprog(c,A_ub=np.array(rows),b_ub=np.array(rhs),A_eq=None if eq is None else np.c_[eq[0],np.zeros(len(eq[0]))],b_eq=None if eq is None else eq[1],bounds=[(-cap,cap)]*n+[(None,10)],method='highs')
        if res.status!=0: print('LP status',res.status,res.message); return None
        z=np.r_[1.,res.x[:-1]]; t=res.x[-1]; w=0; new=0
        for ip in range(len(pts)):
            loc,ker,lo,hi=data[ip]; L=z@loc; K=np.tensordot(z,ker,1); q=pts[ip][1]**2+(pts[ip][0]-1)**2
            m=(lo+hi)/2; d=(hi-lo)/2
            val=L+K@m-(np.sqrt(np.sum(K*K,-1))*np.sqrt(np.sum(d*d)) if l2 else np.abs(K)@d)
            val[0]-=t*pts[ip][1]**2; val[1:]-=t*margin*q
            for ic in np.nonzero(val<-tol)[0]: add(ip,ic,worst(K[ic],lo,hi)); new+=1; w=min(w,val[ic])
        if verbose: print(f'  round {it}: t={t:.4f} new={new} worst={w:.2e} rows={len(rows)}',flush=True)
        if new==0 or w>-2e-5: break
    return t,z,data
if __name__=='__main__':
    B=Basis(TD,F,Phi,Th,np.linspace(0,np.pi/2,7)); pts=points(H0=.57)
    for name,bx in (('lagr noslope',box(False,lowL)),('lagr slope',box(True,lowL)),('true-ish noslope',box(False,lowT)),('true-ish slope',box(True,lowT))):
        t0=time.time(); r=solve2(B,pts,bx,verbose=False); print('L2',name,'t=',None if r is None else round(r[0],4),round(time.time()-t0,1),flush=True)
