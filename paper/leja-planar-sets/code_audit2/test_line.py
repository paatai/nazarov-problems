# Curated by Paata Ivanisvili
# Lemma 4.1 (a)-(c), (4.4) on circular arcs, (4.6) and Step 2 of Lemma 4.3 on straight and curved corners
import numpy as np
rng=np.random.default_rng(5);N=2000000
a=np.exp(rng.uniform(-12,0,N));b=np.exp(rng.uniform(-12,0,N));al=b/(a+b);be=a/(a+b)
def Phi(x): return al*np.log(abs(x+a))+be*np.log(abs(x-b))-np.log(abs(x))
P=lambda a,b:-np.log(a)-np.log(b)-np.log(np.minimum(a,b))
xi=.8*b*np.exp(rng.exponential(1.5,N)); eta=rng.uniform(-1,1,N)*xi*(1/200)/np.sqrt(1-1/200**2); x=xi+1j*eta;t=abs(x)
print('(a) max of Phi t(t+a)/(ab) (must be <= -0.05):',(Phi(x)*t*(t+a)/(a*b)).max())
z=np.exp(rng.uniform(-14,2,N)+1j*rng.uniform(-np.pi,np.pi,N));t=abs(z)
k=t<=b; print('(b) max of Phi-log4-P(a,t)+P(a,b), t<=b:',(Phi(z)-np.log(4)-P(a,t)+P(a,b))[k].max(),'   (c) max of Phi 2t^2/(ab):',(Phi(z)*2*t*t/(a*b)).max())
# (4.4): circle of radius R, y_s = R(e^{is/R}-1), curvature 1/R = kappa0
for R in (1.,.3):
    rho=.2*R; A=rho*np.exp(rng.uniform(-10,-1,N));B=rho*np.exp(rng.uniform(-10,-1,N)); s=rng.choice([-1,1],N)*rho/2*np.exp(rng.uniform(-10,0,N)); Y=lambda q:R*(np.exp(1j*q/R)-1)
    al_,be_=B/(A+B),A/(A+B); Psi=al_*np.log(abs(Y(s)-Y(-A)))+be_*np.log(abs(Y(s)-Y(B)))-np.log(abs(Y(s))); Ph=al_*np.log(abs(s+A))+be_*np.log(abs(s-B))-np.log(abs(s))
    k=np.isfinite(Psi)&(abs(s-B)>1e-9*B)&(abs(s+A)>1e-9*A); r=(Psi-Ph)/np.minimum(A*B/abs(s),1); print('(4.4) circle R=%.1f: sup (Psi-Phi)/min(ab/|s|,1) = %.4f (R=1: kappa0=1)'%(R,r[k].max()))
# (4.6) and Step 2 at a corner with angle w, straight sides, and with sides of curvature +-1
for w in (np.pi/3,np.pi/2,2*np.pi/3,np.pi/18,0.95*np.pi):
    chi=1+np.cos(w); c5=min(chi/4,1/40); A=np.exp(rng.uniform(-12,-3,N));B=np.exp(rng.uniform(-12,-3,N)); s=.8*B*np.exp(rng.exponential(2,N)); k=s<.05; A,B,s=A[k],B[k],s[k]; ep=A*B/(A+B)
    for cu1,cu2 in ((0,0),(1,-1),(-1,1)):
        g=lambda q,th,cu: np.exp(1j*th)*(q if cu==0 else (np.exp(1j*cu*q)-1)/(1j*cu))
        X=g(s,0,cu2);Psi=B/(A+B)*np.log(abs(X-g(A,w,cu1)))+A/(A+B)*np.log(abs(X-g(B,0,cu2)))-np.log(abs(X)); PhR=B/(A+B)*np.log(s+A)+A/(A+B)*np.log(abs(s-B)+1e-300)-np.log(s)
        m=abs(s-B)>1e-9*B; e=(Psi-PhR+chi*ep*s/(s+A)**2)/ep; f=Psi*4*abs(X)/(c5*ep); sm=m&(s<.01*c5*4)
        print('angle %.2f pi, curvatures (%d,%d): sup error in (4.6)/eps = %.3f; Step 2: sup Psi 4t/(c5 eps) = %.2f (must be <= -1 for small s)'%(w/np.pi,cu1,cu2,e[m].max(),f[sm].max()))
