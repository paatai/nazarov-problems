# Curated by Paata Ivanisvili
# Paper audit v3_1: numerical checks (evidence only) of formulas in Sections 2-5 and 7 of main.tex.
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
rng=np.random.default_rng(5)
# 1. (6.8), (6.10): kernel K, folding constant, expansion y*K1
def K(x,y,X,Yp): 
    r2=(x-X)**2+(y-Yp)**2; s2=r2+4*y*Yp
    return -(x-X)/(2*np.pi)*(r2**-1.5-s2**-1.5)
q=[]
for _ in range(200000):
    x,X=rng.normal(size=2); y,Yp=np.exp(rng.normal(size=2)*2); r=np.hypot(x-X,y-Yp)
    q.append(abs(K(x,y,X,Yp))/min(r**-2,y*Yp*r**-4))
print('sup |K|/min(r^-2, yy\'r^-4) =',round(max(q),4),'(finite, <= 3/(2pi)*2 =',round(3/np.pi,4),')')
z=np.array([1e-4,2e-4]); X,Yp=0.7,0.4; K1=3*X*Yp/(np.pi*np.hypot(X,Yp)**5)
print('K/(y K1) near 0:',K(z[0],z[1],X,Yp)/(z[1]*K1))
# 2. Lemma 5.1 (ii): the series
S=sum(1/(k*k/np.sqrt(2)-k) for k in range(3,2000001,2)); print('sum 1/(k^2 gamma_k) =',S,' times (1-1/sqrt2) =',S*(1-1/np.sqrt(2)),'< 1/6')
# 3. Lemma 3.2: B solves B_t - lam*y*B_y + kappa*Lambda B = 0.  For G = B_y: G_t - lam*(yG)_y + kappa*Lambda G = 0.
#    In Fourier variables: G^(xi,t) = 2 e^{-kt|xi|} beta(h xi), beta = transform of f0'/2, and (yG)_y -> -xi d/dxi G^.
from scipy.integrate import solve_ivp
kap,h0=0.01,0.1; lam=lambda t:1+0.08*np.sin(3*t)
c0=quad(lambda u:np.exp(-1/(1-u*u)),-1,1)[0]
beta=lambda x:quad(lambda u:np.exp(-1/(1-u*u))*np.cos(x*u),-1,1,epsabs=1e-13,epsrel=1e-13,limit=400)[0]/c0
def ode(t):
    if t==0: return 1.0,kap
    R=np.exp(quad(lam,0,t,epsabs=1e-14,epsrel=1e-14)[0])
    k=solve_ivp(lambda s,k:-lam(s)*k+kap,(0,t),[kap],rtol=1e-12,atol=1e-16,method='DOP853').y[0,-1]; return R,k
def Gh(x,t):
    R,k=ode(t); return 2*np.exp(-k*x)*beta(h0/R*x)
t=1.1; e=1e-4; res=[]
for x in (0.5,3.0,10.0,40.0,90.0):
    Gt=(Gh(x,t+e)-Gh(x,t-e))/(2*e); Gx=(Gh(x*(1+e),t)-Gh(x*(1-e),t))/(2*e*x)
    res.append(abs(Gt+lam(t)*x*Gx+kap*x*Gh(x,t))/(abs(Gt)+kap*x*Gh(x,t)))
print('front equation in Fourier variables: largest relative residual =',max(res),'  k~(t)/kappa at t=1.1:',ode(1.1)[1]/kap)
# 4. Lemma 3.3: random test of (a)-(d) with a smooth odd front (Poisson-smoothed clipped line)
at=np.arctan
def front(kt,h):                               # b_+=1, f0(u)=clip(u,-1,1) (concave on [0,oo))
    A=lambda y,c:((y-c)*at((y-c)/kt)-kt/2*np.log(((y-c)**2+kt**2)))/np.pi
    B=lambda y:(A(y,-h)-A(y,h))/h; return B
Q=[0,0,0,0]; cnt=0
for _ in range(6000):
    kt=10**rng.uniform(-4,-1); h=kt*10**rng.uniform(-3,2.5); d=h+kt; B=front(kt,h)
    y=d*10**rng.uniform(-2,3); Z=rng.choice([y*10**rng.uniform(-1,1),-y*10**rng.uniform(-2,2),y*(1+rng.normal()*0.1)])
    th=B(Z); w=th-B(y); ys=np.linspace(y,Z,4001); p=abs(np.trapezoid(th-B(ys),ys))
    if p<1e-13 or abs(w)<1e-10: continue
    cnt+=1; a=abs(y)+d
    Q[0]=max(Q[0],w*w*a/p)
    Q[1]=max(Q[1],(abs(w)*y-8*p)/np.sqrt(kt*p) if y>=4*h else abs(w)*y/np.sqrt(h*p))
    Q[2]=max(Q[2],kt*min(1,(Z-y)**2/a**2)/p)
    if y>=20*d and abs(w)<=0.5*(1-B(y)): Q[3]=max(Q[3],p*kt/(w*w*y*y))
print('Lemma 3.3: largest constants in (a)-(d):',[round(float(v),3) for v in Q],'cases',cnt)
# 5. I_3: folding identity on random odd w (discrete), and int H dx'
def H(r,y,Yp): return min(1/r,y*Yp/r**3)
w1=[]
for yv,Yp in ((1.0,1.3),(1.0,0.2),(1.0,5.0),(1.0,1.001)):
    v=2*quad(lambda x:H(np.hypot(x,yv-Yp),yv,Yp),0,np.inf,limit=400,points=None)[0]; bd=(1+np.log(max(1,yv/abs(yv-Yp)))) if .5<=Yp/yv<=2 else min(yv,Yp)/max(yv,Yp); w1.append(round(v/bd,3))
print('int H dx\' / bound:',w1)
m=14; pts=np.column_stack([rng.uniform(-1,1,m),rng.uniform(.05,1,m)]); ww=rng.normal(size=m); Ph=lambda z:np.exp(-z[:,0]**2)*np.cos(z[:,1])
P2=np.vstack([pts,pts*[1,-1]]); W2=np.r_[ww,-ww]; F=Ph(P2); s=0
for i in range(2*m):
    for j in range(2*m):
        if i!=j:
            d_=P2[i]-P2[j]; s+=F[i]*W2[i]*W2[j]*(-d_[0]/(2*np.pi*np.hypot(*d_)**3))
f=Ph(pts); s2=sum(ww[i]*ww[j]*K(*pts[i],*pts[j])*(f[i]-f[j]) for i in range(m) for j in range(m) if i!=j)
print('folding: int Phi w u2[w] =',s,'  iint_{y,y\'>0} w w\' K (Phi-Phi\') =',s2)
# 6. intro: int p dy = (1/2) int (eta-B^-1)^2 dq for monotone fronts
B=np.tanh; eta=lambda y:np.tanh(1.7*y+0.3+0.2*np.sin(y)); 
Zf=lambda th:np.arctanh(th); I=quad(lambda y:(Zf(eta(y))-y)*eta(y)-np.log(np.cosh(Zf(eta(y))))+np.log(np.cosh(y)),-8,8,limit=400)[0]
J=0.5*quad(lambda q_:(brentq(lambda y:eta(y)-q_,-60,60)-np.arctanh(q_))**2,-0.999999,0.999999,limit=400)[0]
print('int p dy =',round(I,5),' (1/2) int (eta-B^-1)^2 dq =',round(J,5))
