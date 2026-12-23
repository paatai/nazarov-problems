# Curated by Paata Ivanisvili
# Numerical check of the formula of constructor_A3.md, Lemma 1.1:
#  (Delta_u+2) int_{C_u} e^y phi(y_tau) = int_{C_u} e^y { -phi'' det Hess y - phi'' y_n^2 y_tt + phi'' y_n^2 + (phi - y_t phi')(y_nn + y_n^2) + 2 phi } dt
# and of its form for phi = sqrt(1+s^2) in terms of q = Hess p + p g, p = e^{-y}.
import numpy as np
rng=np.random.default_rng(3)
M=np.array([[1.3,.2,.1],[.2,.8,-.15],[.1,-.15,1.1]]); T4=rng.normal(size=(5,3)); T4/=np.linalg.norm(T4,axis=1,keepdims=True); c4=rng.normal(size=5)*.12
def Y(x):      # smooth even function on R^3\0, homogeneous of degree 0: y = -1/2 log(x^T M x/|x|^2) + sum c (v.x)^4/|x|^4 ; value, gradient, Hessian (ambient)
    r2=(x*x).sum(-1); Mx=x@M; m=(Mx*x).sum(-1); I=np.eye(3)
    f=-.5*np.log(m/r2); g=-Mx/m[...,None]+x/r2[...,None]
    h=-M/m[...,None,None]+2*np.einsum('...i,...j->...ij',Mx,Mx)/(m**2)[...,None,None]+I/r2[...,None,None]-2*np.einsum('...i,...j->...ij',x,x)/(r2**2)[...,None,None]
    for v,c in zip(T4,c4):
        a=x@v; f=f+c*a**4/r2**2; g=g+c*(4*a**3/r2**2)[...,None]*v-c*(4*a**4/r2**3)[...,None]*x
        h=h+c*((12*a**2/r2**2)[...,None,None]*np.outer(v,v)-(16*a**3/r2**3)[...,None,None]*(np.einsum('i,...j->...ij',v,x)+np.einsum('...i,j->...ij',x,v))-(4*a**4/r2**3)[...,None,None]*I+(24*a**4/r2**4)[...,None,None]*np.einsum('...i,...j->...ij',x,x))
    return f,g,h
N=400; t=np.arange(N)*2*np.pi/N
def frame(u):
    a=np.array([1.,0,0]) if abs(u[0])<.8 else np.array([0,1.,0]); e1=np.cross(a,u); e1/=np.linalg.norm(e1); return e1,np.cross(u,e1)
def circ(u):
    e1,e2=frame(u); return np.cos(t)[:,None]*e1+np.sin(t)[:,None]*e2,-np.sin(t)[:,None]*e1+np.cos(t)[:,None]*e2
def I(u,phi):
    th,ta=circ(u); f,g,h=Y(th); return (np.exp(f)*phi((g*ta).sum(1))).mean()*2*np.pi
def lap(F,u,h=2e-3):
    e1,e2=frame(u); r=lambda e,s: np.cos(s)*u+np.sin(s)*e
    d=lambda e:(-F(r(e,2*h))+16*F(r(e,h))-30*F(u)+16*F(r(e,-h))-F(r(e,-2*h)))/(12*h*h); return d(e1)+d(e2)
def rhs(u,phi,d1,d2):
    th,ta=circ(u); f,g,h=Y(th); n=np.broadcast_to(u,th.shape)          # Hess on the sphere = ambient Hessian of the 0-homogeneous extension on tangent vectors
    q=lambda a,b: np.einsum('ij,ijk,ik->i',a,h,b); yt=(g*ta).sum(1); yn=(g*n).sum(1); ytt=q(ta,ta); ynn=q(n,n); ytn=q(ta,n); det=ytt*ynn-ytn**2
    v=np.exp(f)*(-d2(yt)*det-d2(yt)*yn**2*ytt+d2(yt)*yn**2+(phi(yt)-yt*d1(yt))*(ynn+yn**2)+2*phi(yt)); return v.mean()*2*np.pi
def rhs_q(u):
    th,ta=circ(u); f,g,h=Y(th); n=np.broadcast_to(u,th.shape); rho=np.exp(f); p=1/rho; q0=lambda a,b: np.einsum('ij,ijk,ik->i',a,h,b)
    gt=g-(g*th).sum(1)[:,None]*th; X=(gt**2).sum(1); e1=gt/np.sqrt(X)[:,None]; e2=np.cross(th,e1)
    Q=lambda a,b: p*((a*b).sum(1)-q0(a,b)+(gt*a).sum(1)*(gt*b).sum(1)); q11,q22,q12=Q(e1,e1),Q(e2,e2),Q(e1,e2); c=(ta*e1).sum(1); s=(ta*e2).sum(1)
    C=lambda k:(1+X*c*c)**(-k/2); v=rho*(2*C(-1)+C(1)*X*s*s+rho*C(3)*(c*c*q11+(1+2*X)*s*s*q22+2*(1+X)*s*c*q12)-rho**2*C(3)*(q11*q22-q12**2)); return v.mean()*2*np.pi
ph=(lambda s:np.sqrt(1+s*s),lambda s:s/np.sqrt(1+s*s),lambda s:(1+s*s)**-1.5); th4=(lambda s:s**4,lambda s:4*s**3,lambda s:12*s*s); ex=(np.cosh,np.sinh,np.cosh)
for k in range(4):
    u=rng.normal(size=3); u/=np.linalg.norm(u)
    out=[]
    for (a,b,c) in (ph,th4,ex): F=lambda w:I(w,a); out.append((lap(F,u)+2*F(u),rhs(u,a,b,c)))
    print("u#%d"%k," ".join(f"[{x:.8f} {y:.8f}]" for x,y in out)," q-form:",f"{rhs_q(u):.8f}")
