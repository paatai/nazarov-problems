# Curated by Paata Ivanisvili
# Check of Lemma 37 of constructor_A7.md for d=3: V_{phi+w}-V_phi against I_{(2as+s^2) e x e}, a = d_e phi - m_phi(e);
# the difference should be O(1/lambda) in C^0 (oscillating part), the terms themselves are of size lambda^{-1/2} and 1.
import numpy as np
rng=np.random.default_rng(3)
# phi = odd cubic + quintic polynomial (not harmonic: general smooth odd function)
# phi = odd harmonic cubic polynomial, so that m_phi = -3/2 phi
def phi(x): X,Y,Z=x[:,0],x[:,1],x[:,2]; return 0.9*X*Y*Z+0.5*(X**3-3*X*Y*Y)+0.6*(X*X-Y*Y)*Z+0.4*X*(5*Z*Z-np.sum(x*x,1))
def phi_grad(x):
    X,Y,Z=x[:,0],x[:,1],x[:,2]; r2=np.sum(x*x,1); G=np.zeros_like(x)
    G[:,0]=0.9*Y*Z+1.5*(X*X-Y*Y)+1.2*X*Z+0.4*(5*Z*Z-r2)-0.8*X*X
    G[:,1]=0.9*X*Z-3*X*Y-1.2*Y*Z-0.8*X*Y
    G[:,2]=0.9*X*Y+0.6*(X*X-Y*Y)+0.4*X*(10*Z)-0.8*X*Z; return G
th0=np.array([0.45,0.35,0.0]); th0[2]=np.sqrt(1-th0 @ th0); rad=0.25
def y1(x): return x[:,0]/(1+x[:,2])
def e_len(x):      # gradient of y1 on the sphere
    G=np.zeros_like(x); G[:,0]=1/(1+x[:,2]); G[:,2]=-x[:,0]/(1+x[:,2])**2
    G-=np.sum(G*x,1)[:,None]*x; l=np.linalg.norm(G,axis=1); return G/l[:,None],l
def chi(x):
    r2=np.sum((x-th0)**2,1)/rad**2; o=np.zeros(len(x)); I=r2<1; o[I]=np.exp(1-1/(1-r2[I])); return o
def chi_l(x): return chi(x)/e_len(x)[1]
def grad_num(f,x,h=1e-5):
    G=np.zeros_like(x)
    for d in range(3):
        E=np.zeros(3); E[d]=h; G[:,d]=(f(x+E)-f(x-E))/(2*h)
    return G
def q(y): return 0.6*np.cos(2*np.pi*y)+0.35*np.sin(4*np.pi*y)
def Q(y): return 0.6*np.sin(2*np.pi*y)/(2*np.pi)-0.35*np.cos(4*np.pi*y)/(4*np.pi)
def circle(u,N):
    a=np.array([1.,0,0]) if abs(u[0])<0.8 else np.array([0,1.,0]); a=a-(a @ u)*u; a/=np.linalg.norm(a); b=np.cross(u,a)
    t=2*np.pi*(np.arange(N)+0.5)/N; return np.cos(t)[:,None]*a+np.sin(t)[:,None]*b
def m_phi(U): return -1.5*phi(U)
for lam in (40,80,160,320,640,1280):
    N=int(40*lam); D1=[];D2=[];D3=[]
    P=[]
    while len(P)<60:
        x=th0+rng.normal(size=3)*rad/2.5; x/=np.linalg.norm(x)
        if np.linalg.norm(x-th0)<rad: P.append(x)
    P=np.array(P); us=e_len(P)[0]; us=us+rng.normal(size=us.shape)*0.0; us/=np.linalg.norm(us,axis=1)[:,None]
    for u in us:
        x=circle(u,N); up=chi(x)>0; um=chi(-x)>0
        dphi=phi_grad(x) @ u; dw=np.zeros(N); ten=np.zeros(N); ten2=np.zeros(N)
        for S,I in ((1,up),(-1,um)):
            if not I.any(): continue
            z=S*x[I]; e,l=e_len(z); s=chi(z)*q(lam*y1(z)); gw=s[:,None]*e+Q(lam*y1(z))[:,None]/lam*grad_num(chi_l,z)
            dw[I]=gw @ u                       # w odd: grad w is even as a vector
            de=np.sum(phi_grad(z)*e,1); a=de-m_phi(e); ten[I]=(2*a*s+s*s)*(e @ u)**2; ten2[I]=(2*de*s+s*s)*(e @ u)**2
        w0=2*np.pi/N; V=lambda f: w0*np.sum(f*f)-(w0*np.sum(f))**2/(2*np.pi)
        D1.append(V(dphi+dw)-V(dphi)); D2.append(w0*np.sum(ten)); D3.append(w0*np.sum(ten2))
    D1=np.array(D1);D2=np.array(D2);D3=np.array(D3); print(lam,"max|dV| %.3f  max|dV-I_T| %.5f   lambda*diff %.3f   without the m-term: %.4f, times sqrt(lambda) %.3f"%(abs(D1).max(),abs(D1-D2).max(),lam*abs(D1-D2).max(),abs(D1-D3).max(),lam**.5*abs(D1-D3).max()),flush=True)
