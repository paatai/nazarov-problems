# Curated by Paata Ivanisvili
# final LP: unknown gamma_nj, c_nj = r1^n gamma_nj (n<=N), c_nj = kappa r1^n delta_{j,jt} (n>N); alpha rational; constraints on fine grids; output rounded and re-checked
import numpy as np, sys, json
from scipy.optimize import linprog
from cert_check import bn, W_terms, Wfun, Rfun
N=int(sys.argv[1]); lam=np.array([float(z) for z in sys.argv[2].split(',')]); al=sys.argv[3]; epsW=float(sys.argv[4]); mR=float(sys.argv[5]); kappa=float(sys.argv[6]); r1=float(sys.argv[7]); jt=int(sys.argv[8]); dec=int(sys.argv[9]); out=sys.argv[10]
from fractions import Fraction
import mpmath as mp
J=len(lam); NT=100; ab=mp.mpf(Fraction(al).numerator)/Fraction(al).denominator
b=np.array([float(t) for t in bn(ab,NT)]); nv=N*J
vg=np.concatenate([[0],np.geomspace(.002,.05,16),np.linspace(.055,.6,56),np.linspace(.62,2,30),np.geomspace(2.1,300,45)])
Aub=[];bub=[]
for k in range(1,N+2):
    for v in vg:
        e=np.exp(-lam*v); r=np.zeros(nv); g=k*(b[k-1]-b[k])/r1**k; cof=-k*(1-e)+lam*e*(2-v*(1+4*lam))
        if k<=N: r[(k-1)*J:k*J]+=cof
        else: g+=kappa*cof[jt]
        if k>1: r[(k-2)*J:(k-1)*J]+=k*(1-e)/r1
        Aub.append(-r); bub.append(g-mR*(1+k*min(v,1.))/(1+.1*v))
yy=np.sort(np.concatenate([np.cos(np.pi*np.arange(41)/40),np.linspace(-.95,.95,20)])); qq=np.concatenate([[0],np.geomspace(.0004,.05,16),[.07,.1,.14,.2,.27,.35,.45,.57,.7,.85,1.]]); Y,Q=[z.ravel() for z in np.meshgrid(yy,qq)]
L2=np.concatenate([[1.],1+4*lam]); T=np.zeros((J+1,NT+1,len(Y)))
for j,l2 in enumerate(L2):
    P0=(1-Q)+Q*l2; h=[]
    for n,g in enumerate(W_terms((1-Q)*Y/P0,Q*l2/P0,NT)): h.append(g); T[j,n]=l2*P0**-1.5*(g-(h[n-2] if n>=2 else 0))
base=(b[:,None]*T[0]).sum(0)+kappa*sum(r1**n*(T[0,n]-T[jt+1,n]) for n in range(N+1,NT+1))
rem=lambda l2:(1-r1**2)*l2*((1-Q)*(1-r1*Y)+Q*l2*(1-r1**2))**-1.5
base+=kappa*((rem(1.)-(r1**np.arange(NT+1)[:,None]*T[0]).sum(0))-(rem(L2[jt+1])-(r1**np.arange(NT+1)[:,None]*T[jt+1]).sum(0)))
D=np.zeros((len(Y),nv))
for n in range(1,N+1):
    for j in range(J): D[:,(n-1)*J+j]=r1**n*(T[0,n]-T[j+1,n])
A=np.vstack([np.array(Aub),-D]); bb=np.concatenate([bub,base-epsW]); w=np.tile(np.ones(J),N)
res=linprog(np.ones(2*nv),A_ub=np.hstack([A,-A]),b_ub=bb,bounds=[(0,60)]*(2*nv),method='highs')
print(res.status,res.message)
if res.x is not None:
    G=np.round((res.x[:nv]-res.x[nv:]).reshape(N,J),dec); C=G*(r1**np.arange(1,N+1))[:,None]
    np.set_printoptions(linewidth=180,suppress=True); print('max gamma',np.abs(G).max(),'nonzeros',(G!=0).sum()); print(G)
    json.dump(dict(alpha=al,lam=[float(z) for z in lam],kappa=kappa,r1=r1,jt=jt,N=N,gamma=[[format(z,'.%df'%dec) for z in row] for row in G]),open(out,'w'),indent=0)
    v=np.concatenate([np.linspace(0,60,40001),np.geomspace(60,5000,300)]); m=[]
    for n in range(1,70):
        R=Rfun(n,v,b,C,lam,kappa,r1,jt,N); i=R.argmin(); m.append((R[i]/r1**n,n,v[i]))
    m.sort(); print('smallest R_n/r1^n',[(float(np.round(a,5)),n,float(np.round(x,3))) for a,n,x in m[:6]])
    YY,QQ=np.meshgrid(np.linspace(-1,1,301),np.linspace(0,1,301)); W=Wfun(YY,QQ,b,C,lam,kappa,r1,jt,N); i=np.unravel_index(W.argmin(),W.shape); print('min W',W.min(),'at',YY[i],QQ[i],'max',W.max())
