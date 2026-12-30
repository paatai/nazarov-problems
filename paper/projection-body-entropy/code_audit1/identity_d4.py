# Curated by Paata Ivanisvili
# Theorem 1.2(a) for d=4, f = 1 + alpha x_1^2 (not projectively uniform): Delta(N) = I(N) + E I(N_{X_4}) + E log|det a| - E log|det X|
# both informations are computed directly from conditional densities (closed forms), Monte Carlo over the simplex law
import numpy as np
from scipy.special import gamma, eval_gegenbauer, roots_gegenbauer
from numpy.polynomial import legendre as Lg
al=6.0; rng=np.random.default_rng(17)
def om(k): return 2*np.pi**(k/2)/gamma(k/2)          # |S^{k-1}|
def cs(p,q): return .5*gamma((p+1)/2)*gamma((q+1)/2)/gamma((p+q)/2+1)   # int_0^{pi/2} cos^p sin^q
f=lambda x: 1+al*x[...,0]**2
M=3000000
X=rng.normal(size=(M,4,4)); X/=np.linalg.norm(X,axis=2,keepdims=True)
w=np.abs(np.linalg.det(X))*np.prod(f(X),axis=1); Zest=w.mean()*om(4)**4
idx=rng.choice(M,size=400000,p=w/w.sum()); X=X[idx]
det=np.abs(np.linalg.det(X)); inv=np.linalg.inv(X); A=np.transpose(inv,(0,2,1)); na=np.linalg.norm(A,axis=2); A=A/na[:,:,None]
deta=np.abs(np.linalg.det(A)); x1,x2,x4=X[:,0],X[:,1],X[:,3]; a1=A[:,0]; aX=1/na[:,0]
# --- one-point laws in dimension 4
def g4(t): # det Sigma on a^perp, t=a.e1 ; e=proj of e1, |e|^2=1-t^2
    s=1-t**2; b=4*np.pi/3; c=al*4*np.pi/15
    return (b+c*s)**2*(b+3*c*s)
nu=1.0; tg,wg=roots_gegenbauer(60,nu); wg=wg/wg.sum()
def cos_tr4(F): # 1/2 int |u.x| F dx on S^3, F even polynomial of degree <=8
    out=[]
    for l in range(0,9,2):
        P=lambda t:eval_gegenbauer(l,nu,t)/eval_gegenbauer(l,nu,1.0)
        c=np.sum(wg*F(tg)*P(tg))/np.sum(wg*P(tg)**2)
        th=np.linspace(0,np.pi,200001); tt=np.cos(th); # eigenvalue: 1/2 |S^2| int |t| P_l sin^2
        y=np.abs(tt)*P(tt)*np.sin(th)**2; lam=.5*om(3)*np.trapezoid(y,th); out.append((c*lam,l))
    return lambda t: sum(c*eval_gegenbauer(l,nu,t)/eval_gegenbauer(l,nu,1.0) for c,l in out)
hL=cos_tr4(lambda t:1+al*t**2); hPL=cos_tr4(g4)
vol=om(4)*np.sum(wg*hL(tg)*g4(tg))/4
print('Z estimate %.2f, 4!|L| = %.2f'%(Zest,24*vol))
pX=f(x1)*hPL(x1[:,0])/(4*vol); pa=g4(a1[:,0])*hL(a1[:,0])/(4*vol)
Dl=-np.log(pa)+np.log(pX)
# --- quotient densities N_T on S(E_T): value A+B (u.e)^2, e=proj of e1 to E_T, u.e=u_1
def quot(e_T2,m,n=4): # e_T2 = |proj of e1 on span T|^2 , returns A,B
    B=al*om(m)*cs(n-m+2,m-1); A=om(m)*cs(n-m,m-1)+al*om(m)*e_T2/m*cs(n-m,m+1); return A,B
# --- vertex law in dimension 3 for density A+B(u.e)^2, |e|^2=E2
def leg(l,t): return Lg.legval(t,[0]*l+[1])
lamb=[.5*2*np.pi*2*np.trapezoid(np.linspace(0,1,20001)*leg(l,np.linspace(0,1,20001)),np.linspace(0,1,20001)) for l in (0,2,4)]
gz,gw=Lg.leggauss(20)
def vert3(A,B,E2,ue2):   # density of a vertex at u, ue2=(u.e)^2
    k=B*E2
    G=np.pi**2*(A[:,None]+.75*k[:,None]*(1-gz**2))*(A[:,None]+.25*k[:,None]*(1-gz**2))
    t2=np.clip(ue2/np.maximum(E2,1e-300),0,1); t=np.sqrt(t2); h=0; I=0
    for i,l in enumerate((0,2,4)):
        c=(G*gw*leg(l,gz)).sum(1)*(2*l+1)/2; h=h+c*lamb[i]*leg(l,t)
    F=A+B*ue2
    # normalisation: int F h
    H=np.zeros_like(G)
    for i,l in enumerate((0,2,4)):
        c=(G*gw*leg(l,gz)).sum(1)*(2*l+1)/2; H+=c[:,None]*lamb[i]*leg(l,gz)
    Z=2*np.pi*((A[:,None]+k[:,None]*gz**2)*H*gw).sum(1)
    return F*h/Z
# --- I(N), d=4
wed=np.sqrt(1-np.einsum('ij,ij->i',x1,x2)**2)
def p_x2(a,x): # f(x) x^T Sigma^{-1} x /3 on a^perp
    t=a[:,0]; s=1-t**2; b=4*np.pi/3; c=al*4*np.pi/15; lp=b+c*s; le=b+3*c*s
    xe2=x[:,0]**2/np.maximum(s,1e-300)          # squared cosine between x and e (e.x = x_1)
    return f(x)*((1-xe2)/lp+xe2/le)/3
l=x2-np.einsum('ij,ij->i',x1,x2)[:,None]*x1; l/=np.linalg.norm(l,axis=1,keepdims=True)
A1,B1=quot(x1[:,0]**2,1); I0=np.log(p_x2(a1,x2)*wed**3/aX)-np.log(vert3(A1,B1*np.ones(len(A1)),1-x1[:,0]**2,l[:,0]**2))
# --- I(N_{X4}) in E=X4^perp, dimension 3
def pr(x): y=x-np.einsum('ij,ij->i',x,x4)[:,None]*x4; return y/np.linalg.norm(y,axis=1,keepdims=True)
y1,y2=pr(x1),pr(x2); A4,B4=quot(x4[:,0]**2,1); E2=1-x4[:,0]**2
# a1 in E ; circle a1^perp in E ; e_c = proj of e1 on span(x4,a1)^perp
s=np.clip(E2-a1[:,0]**2,1e-300,None); lp=np.pi*(A4+.25*B4*s); le=np.pi*(A4+.75*B4*s); c2=np.clip(y2[:,0]**2/s,0,1)
py2=(A4+B4*y2[:,0]**2)*((1-c2)/lp+c2/le)/2
wd=np.sqrt(1-np.einsum('ij,ij->i',y1,y2)**2); ay=np.abs(np.einsum('ij,ij->i',a1,y1))
l2=y2-np.einsum('ij,ij->i',y1,y2)[:,None]*y1; l2/=np.linalg.norm(l2,axis=1,keepdims=True)
# vertex law for N_{(x4,y1)} on a circle: density C+D cos^2, vertex density ~ F(w) int |sin| F
eT2=x4[:,0]**2+y1[:,0]**2; A2,B2=quot(eT2,2); e2=np.clip(1-eT2,1e-300,None); k=B2*e2; q=np.clip(l2[:,0]**2/e2,0,1)
# int_0^{2pi}|sin(phi-psi)|(A+k cos^2 phi)dphi = 4A + k*(4/3)(1+ sin^2 psi)... computed by quadrature
ph=(np.arange(720)+.5)*2*np.pi/720; psi=np.arccos(np.sqrt(q)); 
def inner(psi):
    r=np.empty(len(psi))
    for b in range(0,len(psi),20000):
        S=np.abs(np.sin(ph[None,:]-psi[b:b+20000,None])); r[b:b+20000]=(S*np.cos(ph)**2).mean(1)*2*np.pi
    return r
J=inner(psi); Fw=A2+k*q; num=Fw*(4*A2+k*J)
# normalisation: int F(w)(4A+kJ(w)) dw, J = 8/3 - ... use trig: J(psi)=(4/3)(1+sin^2 psi)
Jex=(4/3)*(1+np.sin(psi)**2); assert np.abs(J-Jex).max()<1e-3
Zc=2*np.pi*(A2*4*A2)+ (4*A2*k*np.pi) + k*A2*(4/3)*(2*np.pi+np.pi) + k*k*(4/3)*(np.pi+np.pi/4)
I1=np.log(py2*wd**2/ay)-np.log(Fw*(4*A2+k*Jex)/Zc)
rhs=I0+I1+np.log(deta)-np.log(det); n=len(Dl)
print('Delta=%.5f  I(N)=%.5f  E I(N_X4)=%.5f  E Lambda=%.5f'%(Dl.mean(),I0.mean(),I1.mean(),(np.log(det)-np.log(deta)).mean()))
print('Delta - right side = %.5f +- %.5f'%((Dl-rhs).mean(),(Dl-rhs).std()/np.sqrt(n)))
