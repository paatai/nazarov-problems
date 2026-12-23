# Curated by Paata Ivanisvili
# Own numerical tests of the formulas in Section 3: (1) Remark 3.4 (equality for a ball with two caps cut off), (2) Proposition 3.3 for ellipsoids, a cylinder-like and a cone-like body, (3) Lemma 3.5 for an arbitrary even zonal function rho
import numpy as np
from numpy.polynomial.legendre import leggauss
def quad(n,cuts=(),N=400):
    pts=np.array(sorted({0.,np.pi/2,*cuts})); X=[];W=[]; x,w=leggauss(N)
    for a,b in zip(pts[:-1],pts[1:]): X.append((b-a)/2*x+(a+b)/2); W.append((b-a)/2*w)
    th=np.concatenate(X); w=np.concatenate(W)*np.sin(th)**(n-2); return th,w/w.sum()
def tests(n,th,w,rho,h,rp,hp,ts,name):   # rp, hp: derivatives of log rho, log h with respect to the polar angle
    E=lambda f:(w*f).sum(); y,s=rp**2,rp*hp; D=1-rho/h; out=[]
    for t in ts: out.append(E((n-1)*np.maximum(t-rho,0)/rho-(rho<t)*y))
    for d in (-3,0,2):
        for m in (1,2,3): out.append(E((n-1)*rho**(d-1.)*D**m+rho**(d-1.)*(d*D**m-m*D**(m-1.)*(1-D))*y+m*rho**(d-1.)*D**(m-1.)*(1-D)*s))
    print(name,'n=%d min %.3e max %.3e; min(s-D) %.2e'%(n,min(out),max(out),(s-D).min()))
for n in (3,5,12):
    d=.8; tc=np.arccos(d); th,w=quad(n,(tc,)); cap=th<tc; c,sn=np.cos(th),np.sin(th); rho=np.where(cap,d/c,1.); h=np.where(cap,d*c+np.sqrt(1-d*d)*sn,1.); rp=np.where(cap,sn/c,0.); hp=np.where(cap,(-d*sn+np.sqrt(1-d*d)*c)/h,0.)
    tests(n,th,w,rho,h,rp,hp,[1.],'truncated ball (equality expected)')
    for q in (.6,1.7):
        th,w=quad(n); c,sn=np.cos(th),np.sin(th); u=sn**2+c**2/q**2; v=sn**2+q*q*c**2; tests(n,th,w,u**-.5,v**.5,-(sn*c*(1-1/q**2))/u,(sn*c*(1-q*q))/v,[.7,.9,1.1,1.5],'ellipsoid q=%.1f'%q)
    # double cone |x'|+|x_n|/q<=1
    q=1.3; tk=np.arctan(1/q); th,w=quad(n,(tk,)); c,sn=np.cos(th),np.sin(th); g=sn+c/q; h=np.maximum(sn,q*c); tests(n,th,w,1/g,h,-(c-sn/q)/g,np.where(sn>q*c,c/sn,-sn/c),[.8,1.,1.2],'double cone')
# Lemma 3.5
from scipy.special import eval_gegenbauer
rng=np.random.default_rng(0)
for n in (3,5,12):
    th,w=quad(n,N=600); x=np.cos(th); al=(n-2)/2; P=lambda l:eval_gegenbauer(l,al,x)/eval_gegenbauer(l,al,1.); dP=lambda l:-np.sin(th)*2*al*eval_gegenbauer(l-1,al+1,x)/eval_gegenbauer(l,al,1.) if l else 0*x
    E=lambda f:(w*f).sum(); L=60; nu=[1.]; 
    for l in range(2,L+1,2): nu.append(-nu[-1]*(l-1)/(n+l-3))
    lr=.06*P(2)-.05*P(4)+.04*P(6)+.02*P(8); dl=.06*dP(2)-.05*dP(4)+.04*dP(6)+.02*dP(8); rho=np.exp(lr); m=E(rho**(n-1.)); rho=rho/m**(1/(n-1))
    a=np.array([n-1,n+2,-3,7]); g=np.array([rho**k-1 for k in a*1.]); gd=np.array([k*rho**k for k in a*1.]); nrm=[E(P(l)**2)**.5 for l in range(0,L+1,2)]; G=np.array([[E(gi*P(l))/nrm[l//2] for gi in g] for l in range(0,L+1,2)])
    b1=sum(nu[l//2]*G[l//2,0]*P(l)/nrm[l//2] for l in range(0,L+1,2)); db=sum(nu[l//2]*G[l//2,0]*dP(l)/nrm[l//2] for l in range(0,L+1,2)); b=1+b1; psi=-db/b; y=dl**2; s=dl*psi; z=psi**2
    T0,T1=[(lambda A:A+A.T)(rng.normal(size=(4,4))) for _ in range(2)]; sg,ta=rng.normal(size=4),rng.normal(size=4); eta,Z=rng.normal(),abs(rng.normal()); e=np.eye(4)[0]
    lhs=E(np.einsum('ik,ij,jk->k',g,T0,g)+y*np.einsum('ik,ij,jk->k',gd,T1,gd)+2*b1*(sg@g)-2*b*s*(ta@gd)+eta*b1**2-Z*b**2*z); rhs=0
    for l in range(0,L+1,2):
        lam=l*(l+n-2); v=nu[l//2]; M=T0+lam*T1+v*(np.outer(e,sg)+np.outer(sg,e))+lam*v*(np.outer(e,ta)+np.outer(ta,e))+(eta*v*v-Z*lam*v*v)*np.outer(e,e); rhs+=G[l//2]@M@G[l//2]
    print('Lemma 3.5, n=%d: left %.12f right %.12f'%(n,lhs,rhs))
