# Curated by Paata Ivanisvili
# minimax LP: K=sum a_i P_{z_i}>=1 on [0,1]; adversary: zero measure mu on {(u,|v|)}: strip counts <= 1+s r/2pi, near-optimality constraints; M_eff = sup int K^ dmu
import numpy as np, sys
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack, identity
v0=float(sys.argv[1]); real_only=(len(sys.argv)>2 and sys.argv[2]=='real')
X=120.
g=np.geomspace(.03,X,34); uu=np.unique(np.round(np.concatenate([-g,np.linspace(0,1,34)+1e-4,1+g]),6))
vv=np.array([0.]) if real_only else np.concatenate([[0.],np.geomspace(.02,X,26)])
W=np.array([(a,b) for a in uu for b in vv]); U,V=W[:,0],W[:,1]
cs=np.linspace(-.3,1.3,17); Ys=np.geomspace(.04,20,20); pts=[(c,Y) for c in cs for Y in Ys]
Khat=np.array([ (Y+V)/np.pi/((U-c)**2+(Y+V)**2) for c,Y in pts]).T
gx=np.linspace(0,1,81); Pk=np.array([[Y/np.pi/((x-c)**2+Y*Y) for c,Y in pts] for x in gx])
# strips: endpoints between grid points
b=np.concatenate([[uu[0]-1e-3],(uu[1:]+uu[:-1])/2,[uu[-1]+1e-3]]); nb=len(b)
ST=[(i,j) for i in range(nb) for j in range(i+1,nb)]
iu=np.searchsorted(uu,U)
Sm=np.zeros((len(W),len(ST)),dtype=np.float32)
for k,(i,j) in enumerate(ST): Sm[(iu>=i)&(iu<j),k]=1
Slen=np.array([b[j]-b[i] for i,j in ST])
# growth constraints at x outside (points) : u(x)=int(log|x-w|-log|w|+Re x/w)dmu - x <= ell(x); use cell means to avoid log singularities
def F(x,w): z=x-w; return ((z)*(np.log(z+0j))-z).real     # antiderivative of log|x-w| (Re)
def meanlog(al,be): 
    w=U+1j*V+1e-12j; z1=be-w; z0=al-w
    I=(z1*np.log(z1)-z0*np.log(z0)).real-(be-al); return I/(be-al)
lw=np.log(np.abs(U+1j*V)); inv=(1/(U+1j*V)).real
gg=np.geomspace(.05,60,22); cells=[(-gg[i+1],-gg[i]) for i in range(len(gg)-1)]+[(1+gg[i],1+gg[i+1]) for i in range(len(gg)-1)]+[(i/10,(i+1)/10) for i in range(10)]
def ellmean(a,b):
    if b<=0: h=lambda t:(1-t)*np.log(1-t)-(1-t); return -(h(b)-h(a))/(b-a)
    if a>=1: h=lambda t:t*np.log(t)-t; return (h(b)-h(a))/(b-a)
    return 0.
Gm=np.array([meanlog(a,b)-lw+(a+b)/2*inv for a,b in cells]).T; Gr=np.array([ellmean(a,b)+(a+b)/2 for a,b in cells])
ends=np.unique(np.concatenate([np.linspace(0,1,11),-np.geomspace(.1,30,8),1+np.geomspace(.1,30,8)])); JJ=[(a,b) for a in ends for b in ends if b>a]
def LJ(a,b):
    if a>=0: return np.log(b/(b-a))
    if b<=0: return np.log(-a/(b-a))
    return 0.
Jm=np.array([meanlog(a,b)-lw+(a+b)/2*inv for a,b in JJ]).T; Jr=np.array([v0+LJ(a,b)-(a+b)/2 for a,b in JJ])
na,ns,ng,nj=len(pts),len(ST),len(cells),len(JJ); print("w",len(W),"a",na,"strips",ns,"growth",ng,"J",nj,flush=True)
# constraint for each w: Khat a <= Sm nu + Gm lam - Jm mu
A1=np.hstack([Khat,-Sm,-Gm,Jm]); A2=np.hstack([-Pk,np.zeros((len(gx),ns+ng+nj))]); A=np.vstack([A1,A2]); bb=np.concatenate([np.zeros(len(W)),-np.ones(len(gx))])
for s in [float(t) for t in sys.argv[3].split(',')]:
    c=np.concatenate([np.zeros(na),1+s*Slen/2/np.pi,Gr,Jr])
    r=linprog(c,A_ub=A,b_ub=bb,bounds=(0,None),method='highs')
    if r.status!=0: print(s,r.message); continue
    M=r.fun; print("s=%5.2f M_eff=%.4f (1+s/2pi=%.4f) excess=%.4f"%(s,M,1+s/2/np.pi,np.log(M)-.5*np.log(1+s*s/4)),flush=True)
