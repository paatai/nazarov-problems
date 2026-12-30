# Curated by Paata Ivanisvili
# crit.py + scale invariant extremality in the base point: u(x)-u(0) <= log(1-x) (x<a), u(x)-u(0) <= log(x-a) (x>1); optional: subsets [a',1],[a,e'] of E
import numpy as np, sys
from crit import *
def Fl(u): 
    v=np.abs(u); return np.where(v>0,u*np.log(np.where(v>0,v,1))-u,0.0)
def umat(P,x):  # u(x)=sum_j M_ij dS_j
    t=P['t']; return (Fl(x[:,None]-t[None,:-1])-Fl(x[:,None]-t[None,1:]))/P['d'][None,:]
def run2(P,rho=1.0,iters=80,sub=True,verbose=False):
    a=P['a'];n=P['n'];s=P['s'];t=P['t'];d=P['d'];bg=s/2/np.pi;N=n+1;iv=N+2
    mid=(t[:-1]+t[1:])/2; U0=umat(P,np.array([0.0]))[0]
    xl=mid[(mid<a)]; xr=mid[mid>1]; X=np.concatenate([xl,xr]); R=np.concatenate([np.log(1-xl),np.log(xr-a)])
    C=umat(P,X)-U0[None,:]
    rowsD=[C]; rh=[R]
    G=lil_matrix((n,iv)); Diff=lil_matrix((n,iv)); up=lil_matrix((2*N,iv)); hu=np.zeros(2*N)
    for j in range(n): G[j,j]=1; G[j,j+1]=-1; Diff[j,j]=-1; Diff[j,j+1]=1
    for j in range(N): up[j,j]=1; up[j,N]=-1; hu[j]=1; up[N+j,j]=-1; up[N+j,N]=1
    G=csr_matrix(G);Diff=csr_matrix(Diff);up=csr_matrix(up)
    # subsets: D(E',0) <= M + log(1/|E'|), M = tau - log(1/delta): D(E') - tau <= log(delta/|E'|)
    SR=[];SH=[]
    if sub:
        for (p,q) in [(a+f*(1-a),1.0) for f in (.1,.25,.5,.75,.9)]+[(a,1-f*(1-a)) for f in (.1,.25,.5)]:
            th=(np.arange(160)+.5)*np.pi/160; xx=(p+q)/2+(q-p)/2*np.cos(th)
            Um=umat(P,xx).mean(0); row=(csr_matrix((U0-Um)[None,:]) @ Diff).tolil(); row[0,N+1]=-1; SR.append(csr_matrix(row)); SH.append(np.log((1-a)/(q-p))+np.log(q))   # e' = q: hull length q
    CC=csr_matrix(C) @ Diff
    def lp(c_lin,c_val,dS0,rad):
        rows=[G,up,CC]+SR; h=[bg*d,hu,R+1e-9]+[[x] for x in SH]
        r1=(csr_matrix(-(P['Kb'][None,:])) @ Diff).tolil(); r1[0,N+1]=1; rows.append(csr_matrix(r1)); h.append([0.0])
        if c_lin is not None:
            r2=(csr_matrix(-(c_lin[None,:])) @ Diff).tolil(); r2[0,N+1]=1; rows.append(csr_matrix(r2)); h.append([c_val-c_lin @ dS0])
        if rad is not None: rows+=[Diff,-Diff]; h+=[dS0+rad,-dS0+rad]
        Aeq=csr_matrix(P['A0'][None,:]) @ Diff; o=np.zeros(iv); o[N+1]=-1; bn=[(None,None)]*iv; bn[0]=(0,0)
        return linprog(o,A_ub=vstack(rows),b_ub=np.concatenate([np.asarray(x,float) for x in h]),A_eq=Aeq,b_eq=[-rho],bounds=bn,method='highs')
    r=lp(None,None,None,None)
    if r.status!=0: return None
    dS=np.diff(r.x[:N]); D0=P['Kb'] @ dS; D,c,F0,g,c1=evalu(P,dS,rho); best=(min(D,c),D,c,F0,dS.copy()); rad=.2
    for k in range(iters):
        r=lp(g,c,dS,rad)
        if r.status!=0: rad/=2; continue
        dn=np.diff(r.x[:N]); Dn,cn,Fn,gn,_=evalu(P,dn,rho)
        if min(Dn,cn)>best[0]+1e-9: dS=dn;D,c,F0,g=Dn,cn,Fn,gn;best=(min(D,c),D,c,F0,dS.copy());rad=min(rad*1.5,.5)
        else: rad/=2.5
        if rad<1e-7: break
    return D0,best
if __name__=="__main__":
    a=float(sys.argv[1]); sub=(len(sys.argv)<=3 or sys.argv[3]=='1')
    for s in [float(x) for x in sys.argv[2].split(',')]:
        P=build(a,s,nE=60,no=50); o=run2(P,sub=sub); l4=np.log(4/(1-a))
        if o is None: print(f"delta={1-a:.3f} s={s} infeasible",flush=True); continue
        D0,b=o; print(f"delta={1-a:.3f} s={s:5.2f} sub={sub} LP D: {D0-l4:+.4f} joint: {b[0]-l4:+.4f} (D {b[1]-l4:+.4f}, cost {b[2]-l4:+.4f})",flush=True)
