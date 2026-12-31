# Curated by Paata Ivanisvili
# Lemma 7(c): decay per layer of the harmonic measure (from infinity) of the arcs A_lam in the skeleton K_0 = [-3,0] u arcs (boundary elements, graded).
import numpy as np, sys
def panels(p,P0,M,na,ns):
    X=1+P0/p; al=2/np.sqrt(p); r=X**(np.arange(M)-M); A=[];B=[];lab=[]
    u=np.linspace(0,1,na+1); g=u**3; g=np.unique(np.concatenate([g*.5,1-.5*g[::-1]]))            # graded to both ends of [0,1]
    for l in range(M):
        for s in (1,-1): z=r[l]*np.exp(1j*s*(np.pi+(al-np.pi)*g)); A.append(z[:-1]);B.append(z[1:]);lab+= [l]*(len(g)-1)
    e=-np.concatenate([[0],r,[3.0]]); u=np.linspace(0,1,ns+1); h=u**3; h=np.unique(np.concatenate([h*.5,1-.5*h[::-1]]))
    for i in range(len(e)-1): z=e[i]+(e[i+1]-e[i])*h+0j; A.append(z[:-1]);B.append(z[1:]);lab+=[100+i]*(len(h)-1)
    return X,al,r,np.concatenate(A),np.concatenate(B),np.array(lab)
def seglog(z,a,b):                                             # mean of log|z-w| over the segment [a,b]
    L=np.abs(b-a); q=(z[:,None]-a[None,:])/((b-a)/L)[None,:]; x,y=q.real,q.imag
    F=lambda s: s*.5*np.log(np.maximum(s*s+y*y,1e-300))-s+y*np.arctan(s/np.where(y==0,1e-300,y))
    return (F(x)-F(x-L[None,:]))/L[None,:]
def solve(p,P0,M,na=70,ns=24):
    X,al,r,a,b,lab=panels(p,P0,M,na,ns); m=(a+b)/2; n=len(m); S=np.ones((n+1,n+1)); S[:n,:n]=seglog(m,a,b); S[n,n]=0
    q=np.linalg.solve(S,np.append(np.zeros(n),1.0)); mu=q[:n]; cap=-q[n]; g=lambda z: seglog(np.atleast_1d(z).astype(complex),a,b) @ mu+q[n]
    return X,al,r,mu,lab,g
print("   p   P0      X   alpha  M | decay/layer a=-dlog g/dlam (corridor axis) |  a*sqrt(p)/P0 | mass ratio | chain argument with explicit Harnack factors: 1.31")
for p,P0,M,mesh in [(16,16,5,(40,14)),(16,16,5,(80,28)),(36,18,5,(80,28)),(100,36,5,(80,28)),(400,36,6,(80,20)),(400,64,6,(80,20)),(900,36,6,(80,20)),(900,64,6,(80,20)),(1600,64,6,(80,20)),(3600,64,6,(80,20))]:
    X,al,r,mu,lab,g=solve(p,P0,M,*mesh); neg=-mu[mu<0].sum(); z=r*1.0; G=np.log(g(z)); a=np.diff(G)[1:-2].mean(); m=np.array([mu[lab==l].sum() for l in range(M)]); ra=np.diff(np.log(m))[1:-2].mean()
    a2=None
    print("%5d %4d %7.3f %6.3f %3d | %.4f   (pi log X/(2 alpha)=%.4f) | %.3f | %.4f | neg mass %.1e, smallest layer mass %.1e"%(p,P0,X,al,M,a,np.pi*np.log(X)/(2*al),a*np.sqrt(p)/P0,ra,neg,m.min()),flush=True)
