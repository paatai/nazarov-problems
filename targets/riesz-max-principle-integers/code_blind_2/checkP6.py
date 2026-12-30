# Curated by Paata Ivanisvili
import numpy as np
rng=np.random.default_rng(1)
# (1) cancellation in T_a^# for |v|<<|u|
def K(v,s): return v*np.linalg.norm(v)**(-s-1)
def T(v,u,s,a):
    G=lambda r: r**(1-s-2*a)/(s-1+2*a)
    w=lambda r: r**(-2*a)
    return -w(np.linalg.norm(v-u))*K(v,s) @ K(v-u,s)-(1-a)*np.linalg.norm(v)**(-s-1)*(G(np.linalg.norm(v-u))-G(np.linalg.norm(u)))
for (s,d,a) in [(2,4,.3),(2.05,5,-.05),(3,6,.6)]:
    e=rng.normal(size=d); e/=np.linalg.norm(e); u=rng.normal(size=d); u/=np.linalg.norm(u)
    print((s,d,a),[ (T(q*e,u,s,a)-a*K(u,s) @ K(q*e,s))*q**(s-1) for q in (1e-1,1e-2,1e-3)])
# (2) drift formula and inequality, d=2,n=1, discrete measures, random projections P_y
n,d=1,2
def J(r,Y,m,Z,dz):
    D=((Z[:,None,:]-Y[None])**2).sum(-1); return (r**(n-d)*((np.exp(-D/2/r**2) @ m)*r**-n)**3).sum()*dz
for trial in range(5):
    N=6; Y=rng.normal(size=(N,2))*np.array([1.5,.4]); m=rng.random(N); r=.5
    g=np.linspace(-7,7,561); dz=(g[1]-g[0])**2; Z=np.stack(np.meshgrid(g,g),-1).reshape(-1,2)
    h=1e-4; dJ=(J(r*np.exp(-h),Y,m,Z,dz)-J(r*np.exp(h),Y,m,Z,dz))/(2*h)
    D=((Z[:,None,:]-Y[None])**2).sum(-1); W=np.exp(-D/2/r**2)*m; U=W.sum(1)*r**-n; pi=W/np.maximum(W.sum(1,keepdims=True),1e-300)
    yb=pi @ Y; dY=Y[None]-yb[:,None,:]; C=np.einsum('zi,zia,zib->zab',pi,dY,dY)/r**2
    tr=C[:,0,0]+C[:,1,1]; f1=2*(r**(n-d)*U**3*(n-tr)).sum()*dz
    th=rng.random(N)*np.pi; e=np.stack([np.cos(th),np.sin(th)],-1); Py=np.einsum('ia,ib->iab',e,e); P=np.einsum('zi,iab->zab',pi,Py)
    rhs=-(8/3)*(r**(n-d)*U**3*np.einsum('zab,zba->z',np.eye(2)-P,C)).sum()*dz
    print("dJ/dt %.6f formula %.6f lower bound %.6f"%(dJ,f1,rhs), dJ>=rhs)
