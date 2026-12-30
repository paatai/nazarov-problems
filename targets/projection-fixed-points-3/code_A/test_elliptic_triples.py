# Curated by Paata Ivanisvili
# triple level: F(t)=E_theta |x1[p2,p3]+x2[p3,p1]+x3[p1,p2]|, p_i=B_i e^{-tD_i}theta_i, D_i=d_i diag(1,-1), x_i=a_i - theta^T C_i(t) theta,
# C_i(t)=e^{-tD}Gam e^{tD}+t D' (Gam traceless, D'=dp_i diag(1,-1)). convex in t?
import numpy as np, sys, time
rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); kap=float(sys.argv[3])
n2,n1=72,720; t2=2*np.pi*(np.arange(n2)+.5)/n2; t1=2*np.pi*(np.arange(n1)+.37)/n1
def pts(t,B,d,a,Gam,dp,th):
    c,s=np.cos(th),np.sin(th); e=np.exp(-t*d); p=np.stack([e*c,s/e],1) @ B.T
    # theta^T e^{-tD}Gam e^{tD} theta
    q=(Gam[0,0]*c*c+Gam[1,1]*s*s+(Gam[0,1]*np.exp(-2*t*d)+Gam[1,0]*np.exp(2*t*d))*c*s)+t*dp*(c*c-s*s)
    return p,a-q
cr=lambda p,q: p[...,0]*q[...,1]-p[...,1]*q[...,0]
def F(t,par):
    P=[pts(t,*par[i],th) for i,th in ((0,t1),(1,t2),(2,t2))]; (p1,x1),(p2,x2),(p3,x3)=P
    c23=cr(p2[:,None],p3[None]); v=x2[:,None,None]*p3[None]-x3[None,:,None]*p2[:,None]   # D = x1 c23 + [v,p1]  with x2[p3,p1]+x3[p1,p2] = [x2 p3 - x3 p2, p1]
    D=c23[...,None]*x1+v[...,0:1]*p1[:,1]-v[...,1:2]*p1[:,0]; return np.abs(D).mean()
t0=time.time(); k=0; bad=0; worst=9
while time.time()-t0<T:
    par=[]
    for i in range(3):
        B=np.linalg.qr(rng.normal(size=(2,2)))[0] @ np.diag(np.exp(np.array([1,-1])*rng.normal()*rng.choice([0,.4,1]))) @ np.linalg.qr(rng.normal(size=(2,2)))[0]; B/=np.sqrt(abs(np.linalg.det(B))); B*=np.exp(rng.normal()*.5)
        G=rng.normal(size=(2,2))*kap; G-=np.eye(2)*np.trace(G)/2; par.append((B,rng.normal()*.7*rng.choice([0,1],p=[.1,.9]),rng.normal()*rng.choice([.3,1,3]),G,rng.normal()*kap))
    h=.12; v=[F(t,par) for t in (-h,0,h)]; r=(v[0]+v[2]-2*v[1])/h**2/v[1]; k+=1; bad+=(r<-3e-3)
    if r<worst: worst=r; print(k,'second derivative/value',round(r,5),'d',[round(p[1],2) for p in par],'a',[round(p[2],2) for p in par],flush=True)
print('kap',kap,'tests',k,'bad',bad,'worst',worst)
