# Curated by Paata Ivanisvili
# pairing (1.2) for a discrete measure on two crossing lines (n=1, d=2): independence of B, sign I_Q=-int phi R1_B0, scaling; separation of the sets in report 1, Section 3
import numpy as np
rng=np.random.default_rng(1); n=1
def K(u):
    r=np.sqrt((u**2).sum(-1,keepdims=True)); r[r==0]=np.inf; return u/r**(n+1)
h=0.02; t=np.arange(-6,6,h)+h/2
X=np.concatenate([np.c_[t,0*t],np.c_[0*t+.3,t]+np.array([0,.01])]); w=np.full(len(X),h)*(1+0.3*np.sin(3*X[:,0]+X[:,1]))
def lip(x,c,r): return np.maximum(0,1-np.sqrt(((x-c)**2).sum(-1))/r)
f=lip(X,np.array([.4,0.]),.8)-0; g=lip(X,np.array([-.5,0.]),.6); f=f-g*(f @ w)/(g @ w)
D=X[:,None]-X[None]; KK=K(D)
def pair(f,c,R,X=X,w=w,KK=KK):
    B=(((X-c)**2).sum(-1)<R*R)
    a=0.5*np.einsum('ijk,ij,i,j->k',KK[np.ix_(B,B)],f[None,B]-f[B,None],w[B],w[B])
    b=np.einsum('ijk,j,i,j->k',KK[~B],f,w[~B],w); return a+b,a
for c,R in (((0,0),3.),((0,0),5.),((.5,.4),3.5),((1.,-1.),4.4)): print("B",c,R,pair(f,np.array(c),R)[0])
F=((X**2).sum(-1)<9); R1=np.einsum('ijk,j->ik',KK[:,F],w[F]); print("I_Q",pair(f,np.zeros(2),3.)[1],"-int f R1_F",-(f*w) @ R1)
r=2.5; p2=pair(f,np.zeros(2),3./r,X=X/r,w=w/r**n,KK=K(D/r))[0]; print("scaling",p2,pair(f,np.zeros(2),3.)[0]/r**n)
# gluing remark: separation constants
q=lambda j: np.array([2.0**-j,4.0**-j])
ok=all(np.linalg.norm(q(i)-q(j))-(4.0**-i+4.0**-j)/4>=4.0**-i/2 for i in range(1,40) for j in range(i+1,41)); print("separation of the glued sets ok:",ok)
