# Curated by Paata Ivanisvili
"""N034 paper audit 1: arcs, slopes and values of B from the own model, compared with the table of Section 11; margins of (C5) (Proposition 6.3)."""
import numpy as np, sys
from math import erfc,sqrt,pi,exp
from model import *
T,z,G=chain(); cs=1/(2*(sqrt(pi/2)*erfc(1/sqrt(2))-exp(-1.5)*T[0]**5*G[0])); Phi=lambda x: sqrt(pi/2)*erfc(x/sqrt(2))
Zs=[]; L0=G0=None
ZC=[1.037,.80,.706,.677,.671,.669]
for i in range(9):
    Z=ZoneM(T[i],z[i],G[i],L0,G0,zc=ZC[min(i,5)]-.02,zE=z[i]+(.005 if i<3 else .0035)); Zs.append(Z); rho=T[i+1]/T[i]; L0,G0=Z.next(rho)
def arcs(Z,depth,lo,hi,n=5001):
    """optimal intervals [xi',xi''] of the labels on a fine grid by root search of D_k-max of the others"""
    full=np.concatenate([np.linspace(.004,lo,600,endpoint=False),np.linspace(lo,hi,n),np.linspace(hi,.30,500)[1:]]); X,D=Z.tree(full,depth); xg=full; N=Z.N; keys=sorted(D); M=np.array([D[k] for k in keys]); out={}
    dif=np.diff(M,axis=0)                                    # D_{k+1}-D_k decreases in xi
    win=(xg>=lo)&(xg<=hi); cr=[CubicSpline(-dif[j][win],xg[win])(0.) for j in range(N)]      # xi where the neighbours are equal
    return xg,keys,cr
if __name__=="__main__":
    dep=int(sys.argv[1]) if len(sys.argv)>1 else 8
    print("c_* = %.15f"%cs)
    for i in range(4):
        Z=Zs[i]; lp=[.1686,.1468,.1341,.13][i]; lm=[.1525,.119,.0985,.0922][i]; xg,keys,cr=arcs(Z,dep,lm-.012,lp+.012); N=Z.N; T4=T[i]**4
        # label k is optimal for xi between cr[k] (equal to k+1) and cr[k-1]
        for k in sorted(set([0,N//4,N//2,3*N//4,N])):
            hi=cr[k-1] if k>0 else None; low=cr[k] if k<N else None
            q=S3-T[i]*float(Z.S[k][0](hi)) if k>0 else None; r=S3-T[i]*float(Z.S[k][0](low)) if k<N else None
            print("i=%d s=%.2f  q=%s r=%s  lam(q)=%s lam(r)=%s"%(i,i+k/N,"%.8f"%q if q else "-","%.8f"%r if r else "-","%.7g"%(hi*T4) if q else "-","%.7g"%(low*T4) if r else "-"))
        # margins of (C5): exact values of the left sides of (6.5) in the model (domains slightly larger than in the paper)
        u=Z.u; f=lambda A,x: float(CubicSpline(xg,A)(x))
        for nm,x,side in (("b",lp,0),("c",lm,1)):
            base=0 if side==0 else N; tot=2*(f(Z.D[N//2],x)-f(Z.D[base],x)); ser=0
            for n in range(2,dep+1): k=N>>n if side==0 else N-(N>>n); A,B=Z.sol[k]; ser+=2**n*float(u.psih(f(A,x),f(B,x)))
            print("   (6.5) for (%s) at %.4f: %.5f ; best other label: %.2e"%(nm,x,tot+float(u.em(x))*ser,max(f(Z.D[k],x) for k in range(N+1) if k!=base)-f(Z.D[base],x)))
