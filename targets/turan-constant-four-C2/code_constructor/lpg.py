# Curated by Paata Ivanisvili
# LP with growth constraints only (no zero count): u subharmonic of type s/2, u(0)=0, u<=-L on E=[a,1], u<=log(1-x) for x<a, u<=log(x-a) for x>1. maximise L.
import numpy as np, sys
from crit import *
from crit2 import umat
def solve(a,s,cnt=False,rho=None,L=None,nE=50,no=60):
    P=build(a,s,nE=nE,no=no,**({} if L is None else dict(L=L))); t=P['t'];n=P['n'];d=P['d'];bg=s/2/np.pi;mid=(t[:-1]+t[1:])/2
    U0=umat(P,np.array([0.0]))[0]; U=umat(P,mid)-U0[None,:]
    inE=(mid>a)&(mid<1); N=n+1; iv=N+2
    Diff=lil_matrix((n,iv))
    for j in range(n): Diff[j,j]=-1; Diff[j,j+1]=1
    Diff=csr_matrix(Diff)
    A=[-Diff]; h=[bg*d]                       # omega>=0
    xl=mid<a; xr=mid>1
    A.append(csr_matrix(U[xl]) @ Diff); h.append(np.log(1-mid[xl]))
    A.append(csr_matrix(U[xr]) @ Diff); h.append(np.log(mid[xr]-a))
    B=(csr_matrix(U[inE]) @ Diff).tolil(); B[:,N+1]=1; A.append(csr_matrix(B)); h.append(np.zeros(inE.sum()))
    if cnt:
        up=lil_matrix((2*N,iv)); hu=np.zeros(2*N)
        for j in range(N): up[j,j]=1; up[j,N]=-1; hu[j]=1; up[N+j,j]=-1; up[N+j,N]=1
        A.append(csr_matrix(up)); h.append(hu)
    Aeq=beq=None
    if rho is not None: Aeq=csr_matrix(P['A0'][None,:]) @ Diff; beq=[-rho]
    o=np.zeros(iv); o[N+1]=-1; bn=[(None,None)]*iv; bn[0]=(0,0)
    r=linprog(o,A_ub=vstack(A),b_ub=np.concatenate(h),A_eq=Aeq,b_eq=beq,bounds=bn,method='highs')
    return None if r.status!=0 else -r.fun
if __name__=="__main__":
    for dl in [float(x) for x in sys.argv[1].split(',')]:
        l4=np.log(4/dl); a=1-dl; g=np.log((1+np.sqrt(a))/(1-np.sqrt(a)))
        print("delta=%.2f log(4/d)=%.4f g=%.4f |"%(dl,l4,g)," ".join("s=%.2g: %+.3f/%+.3f"%(s,(solve(a,s) or 9)-l4,(solve(a,s,cnt=True) or 9)-l4) for s in [float(x) for x in sys.argv[2].split(',')]),flush=True)
