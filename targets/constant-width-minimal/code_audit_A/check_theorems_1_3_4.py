# Audit of Sections 4, 6, 7 of constructor_A.md.  Evidence only.
import numpy as np
from math import gamma,pi,e,sqrt,log,exp,erfc,lgamma,acos,cos,sin
rng=np.random.default_rng(3)
kap=lambda n:pi**(n/2)/gamma(n/2+1)
# --- Lemma 3 and the product step for the Reuleaux triangle of width 2 (brute force: K = 3 arcs, 1500 points)
V=np.array([(2/sqrt(3)*cos(a),2/sqrt(3)*sin(a)) for a in (pi/2,pi/2+2*pi/3,pi/2+4*pi/3)])
bd=[]
for i in range(3):
    c=V[i]; a,b=V[(i+1)%3]-c,V[(i+2)%3]-c; t0=np.arctan2(a[1],a[0]); t1=np.arctan2(b[1],b[0]); d=(t1-t0+pi)%(2*pi)-pi
    th=t0+d*np.linspace(0,1,400); bd.append(c+2*np.stack([np.cos(th),np.sin(th)],1))
K=np.concatenate(bd)
def F(Y):
    out=np.empty(len(Y))
    for i in range(0,len(Y),4000): out[i:i+4000]=np.sqrt(((Y[i:i+4000,None,:]-K[None])**2).sum(-1)).max(1)
    return out
g=np.linspace(-8,8,401); dA=(g[1]-g[0])**2; X,Yy=np.meshgrid(g,g); f=F(np.stack([X.ravel(),Yy.ravel()],1))
vol=(f<=2).sum()*dA; R=2/sqrt(3)
print('Reuleaux: area %.4f exact %.4f; min F = %.4f (circumradius %.4f)'%(vol,2*(pi-sqrt(3)),f.min(),R))
ss=np.linspace(1.3,6,48); mu=np.array([(f<=s).sum()*dA for s in ss]); L=np.log(mu); print('  max second difference of log mu (grid noise ~ 1e-3): %.4f'%np.diff(L,2).max())
per=2*pi; th=per/(2*(pi-sqrt(3))); print('  slope at 2: perimeter/area = %.3f <= n/(2-R) = %.3f <= 1.71 n = %.2f'%(th,2/(2-R),3.42))
t=th+.5; I=(np.exp(t*(2-f))).sum()*dA; print('  int exp(t(2-F)) / Vol = %.3f <= 8n = 16 at t = theta+1/2 = %.3f'%(I/vol,t))
# splitting of the maximum over a product set, k=3
bad=0
for _ in range(200):
    y=rng.normal(size=(3,2))*1.5; q=K[rng.integers(0,len(K),(20000,3))]; m=((y[None]-q)**2).sum((1,2)).max(); bad+=m>(F(y)**2).sum()+1e-9
print('  sum F(y_i)^2 is an upper bound for all product points: violations',bad)
# Chernoff bound against Monte Carlo volume of W={sum F(y_i)^2<=4k} for k=2: Vol <= (int e^{t(2-F)})^k
n0=400000; box=3.2; y=rng.uniform(-box,box,(n0,2,2)); FF=F(y.reshape(-1,2)).reshape(n0,2); vW=((FF**2).sum(1)<=8).mean()*(2*box)**4
print('  k=2: Vol W = %.2f >= Vol K^2 = %.2f; bound %.1f'%(vW,vol**2,I**2))
# ball: Lemma 3 explicit, kappa_n n! e^t/t^n at t=n
for n in (1,2,5,20,100): print('  ball n=%d: int/Vol = %.2f <= 8n = %d'%(n,exp(lgamma(n+1)+n-n*log(n)),8*n),end=';')
print()
# --- one more dimension: 4 kappa_M/kappa_{M+1} <= 2 sqrt(M+2)
print('kappa ratio ok:',all(4*exp(lgamma((M+3)/2)-lgamma((M+2)/2))/sqrt(pi)<=2*sqrt(M+2) for M in range(1,5000)))
# --- Proposition 4: Theta for the segment, the ball and the triangle
from scipy.optimize import minimize_scalar
th1=minimize_scalar(lambda t:4*t+.5*log(pi/t)+log(erfc(sqrt(t))),bounds=(.01,5),method='bounded'); print('Theta([-1,1]) = %.4f'%(exp(th1.fun)/sqrt(2*pi*e)))
r=np.linspace(0,30,300001)[1:]
for n in (1,2,10,100,1000):
    def J(t):
        l=(n-1)*np.log(r)+t*(4-(1+r)**2); m=l.max(); return m+log(np.exp(l-m).sum()*(r[1]-r[0]))+log(n)+n/2*log(pi)-lgamma(n/2+1)
    b=minimize_scalar(lambda u:J(exp(u)),bounds=(-3,log(5*n+5)),method='bounded'); print('Theta(B^%d) = %.4f'%(n,sqrt(n/(2*pi*e))*exp(b.fun/n)),end='; ')
b=minimize_scalar(lambda t:log((np.exp(t*(4-f**2))).sum()*dA),bounds=(.1,3),method='bounded'); print('Theta(Reuleaux) = %.4f, eff. radius %.4f'%(sqrt(exp(b.fun)/(pi*e)),sqrt(vol/pi)))
# --- Lemma 5 on S^2 (N=3): octant (w=pi/2) and the spherical Reuleaux triangle of width w<pi/2, its polar (width pi-w)
G=rng.normal(size=(1500000,3)); nG=np.sqrt((G**2).sum(1))
def tri(w):      # vertices at pairwise distance w
    c=cos(w); a=sqrt((1+2*c)/3); s_=sqrt(1-a*a); return np.array([[s_*cos(2*pi*i/3),s_*sin(2*pi*i/3),a] for i in range(3)])
def sph_reuleaux(w,m=150):
    v=tri(w); pts=[v]
    for i in range(3):
        a,b,c=v[i],v[(i+1)%3],v[(i+2)%3]; u=(b-cos(w)*a)/sin(w); u2=(c-cos(w)*a)/sin(w); ang=acos(np.clip(u@u2,-1,1)); u3=(u2-cos(ang)*u)/sin(ang)
        ph=np.linspace(0,ang,m); pts.append(cos(w)*a+sin(w)*(np.cos(ph)[:,None]*u+np.sin(ph)[:,None]*u3))
    return np.concatenate(pts)
def m(Kp):
    out=np.full(len(G),np.inf)
    for i in range(0,len(Kp),50): out=np.minimum(out,(G@Kp[i:i+50].T).min(1))
    return out
for name,Kp,c,exact in [('octant, w=pi/2',sph_reuleaux(pi/2),0.,1/8),('Reuleaux, w=1.2',sph_reuleaux(1.2),cos(1.2),None),('polar of it, w=pi-1.2',sph_reuleaux(1.2),None,None)]:
    mk=m(Kp); psi=mk-(c*nG if c is not None else 0); v=(psi>=0).mean(); s=np.linspace(-1.5,3,46); gs=np.log([(psi>=-t_).mean() for t_ in s])
    i0=np.argmin(abs(s)); t0=(gs[i0+1]-gs[i0])/(s[1]-s[0]); A=8*(t0+1)+sqrt(8*(3+log(1/v))); t_=t0+1/A
    print('%s: v=%.4f%s; concavity defect on -0.6<=s<=3: %.4f; t0=%.2f; E exp(t psi)=%.3f <= (4tA+1)v=%.2f; best t gives %.3f'%(name,v,'' if exact is None else ' (exact %.4f)'%exact,np.diff(gs[9:],2).max(),t0,np.exp(t_*psi).mean(),(4*t_*A+1)*v,min(np.exp(q*psi).mean() for q in np.linspace(.1,4,40))))
