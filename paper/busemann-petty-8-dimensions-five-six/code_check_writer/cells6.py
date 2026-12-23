# Curated by Paata Ivanisvili
# independent floating point evaluation of Proposition 5.1 (formulas of the paper) on cells of the n = 6 certificate file; compare with verify6.txt
import json, sys, numpy as np
from math import gamma as Ga, factorial, pi, sqrt, log, exp
from numpy.polynomial.legendre import leggauss
n=6;m=n-1;d2=(n-1)*(n+2)/2;nu2=1/(n-1);nu4=3/((n-1)*(n+1))
kap=lambda k:pi**(k/2)/Ga(k/2+1);ph=kap(n-1)/(kap(n)*sqrt(n+2));Y=1/(sqrt(12)*ph);M_=n/(sqrt(2*(n+1)*(n+2))*ph)
gx,gw=leggauss(40);gx=(gx+1)/2;gw=gw/2
th=np.linspace(0,1,20001);I0=((1-th[:,None]*gx)**(n-1)*gw).sum(1);I2=((1-th[:,None]*gx)**(n-1)*gx**2*gw).sum(1);phi=np.sqrt(I2/I0)/(2*I0);chi=np.sqrt(I0/I2)
o=np.argsort(phi);phs=phi[o];chs=np.maximum.accumulate(chi[o])
def chistar(v): i=np.searchsorted(phs,ph*v,side='right')-1;return np.where(i>=0,np.maximum(chs[np.maximum(i,0)],sqrt(3)),sqrt(3))
ep=lambda p:Ga((p+1)/2)*Ga(n/2)/(sqrt(pi)*Ga((n+p)/2));cp=lambda p:(n+p)/(n*ep(p))*factorial(p)*factorial(n)/factorial(n+p)*((n+1)/2)**(p/2)
be=np.linspace(0,1,4001)
def Ib(p): # int_0^b x^p + int_b^1 x^p ((1-x)/(1-b))^{n-1}
    X=be[:,None]+(1-be[:,None])*gx;return be**(p+1)/(p+1)+((X**p)*(1-gx)**(n-1)*gw).sum(1)*(1-be)
J0,J2=Ib(0),Ib(2);Phi=np.sqrt(J2/J0)/(2*J0);Cb={p:(n+p)/(n*ep(p)*(n+2)**(p/2))*Ib(p)/J0*(J0/J2)**(p/2) for p in (1,3,4,6,8,12)}
def joint(p,s):
    L=np.linspace(0,{1:3,3:3,4:6,6:16,8:40,12:180}[p],1501);v=[(Cb[p]-l*Phi/ph).max()+l*s if p>2 else -((Cb[p]+l*Phi/ph).min()-l*s) for l in L];return min(v)
PC=[1,3,4,6,8,12,20,40];PJ=[1,3,4,6,8,12]
from scipy.integrate import quad
capm=lambda b:(12*b-8*np.sin(2*b)+np.sin(4*b))/(12*pi)
bt=np.linspace(0,pi,200001);ct=capm(bt)
Lam=lambda mu,t:capm(min(pi,np.interp(mu,ct,bt)+t))
def cell(c):
    la,lb,Na,Nb,rr,tf=c['cell'];Nb=min(Nb,sqrt(lb));sa,sb=Na**(1/n),Nb**(1/n);r0=sqrt(3*la/(n+2));R0=sqrt((n+1)*lb/2);smin=max(1,sqrt(la)/Nb);smax=sqrt(lb)/Na;r1=max(r0,(rr or .8)*sa)
    x=np.linspace(r0,R0,60001);y=x**(n-1)-1;Q=x**(n+2)-1
    H=[(x**(n+2)-lb*x**n)/R0**2,(la*x**n-x**(n+2))/R0**2,x**n-Nb,Na-x**n]
    for p in PC: H.append((x**(n+p)-cp(p)*lb**(p/2)*x**n)/R0**p if p>2 else (cp(p)*la**.5*x**n-x**(n+1))/R0)
    for p in PJ: k=joint(p,smax);H.append((x**(n+p)-k*lb**(p/2)*x**n)/R0**p if p>2 else (-k*la**.5*x**n-x**(n+1))/R0)
    H=np.array(H);rhs=lambda t:t[0]*y+np.array(t[1])@H
    m0=lambda f,t:(f-rhs(t)).max()
    om0=lambda x:np.sqrt(r1)*(np.sqrt(x*(x+r1))*(x/2-3*r1/4)+3*r1**2/4*np.log((np.sqrt(x)+np.sqrt(x+r1))/sqrt(r1)));om=om0(x)-om0(1.0)
    N1=min(m0(x**n,c['N1']),Nb);b=m0(-om,c['b']);b1=max(0,-m0(om,c['bp']));dl,bt_,C=c['maj'];cc,k,c2,k2=c['p']
    LS=lambda z,F:np.where(abs(z)<=F,z*z,2*F*abs(z)-F*F)
    def S(key,z):
        s=1e9;i=0
        while key+str(i) in c: s=min(s,sqrt(max(m0(LS(z,sqrt(d2)*s),c[key+str(i)]),1e-14)));i+=1
        return s
    So=S('Sw',om-cc*Q-k);Sy=S('Sy',y-c2*Q-k2)
    v=np.linspace(Y/smax,M_*min(1,N1/sqrt(la)),20001);hh=sqrt(la/(n+2))*chistar(smin*v)/sb;M=dl+bt_*(v-1)+C*(v-1)**2
    E=lambda v,x:v**(n+1)*(1-x)+(1-x**(-n))/n
    g=[]
    for i in range(61): z=np.maximum(np.maximum(hh,0 if i==0 else 1+i/50),1/v);g.append((M-E(v,z)).min())
    g=np.maximum.accumulate(np.array(g));gam=lambda t:g[np.where(t<1.02,0,np.clip(np.floor((t-1)*50+1e-9),0,60).astype(int))]
    X=np.linspace(r0/sb,1,3001)[:-1];P=np.empty(3000);q=M-g[0]
    for i,t in enumerate(X): w=hh<=t;P[i]=((q[w]-(1-t**-n)/n)/v[w]**(n+1)).min()-(1-t) if w.any() else P[i-1] if i else 1
    P=np.minimum.accumulate(np.maximum(P,0));Pf=lambda t:np.where(t<1,P[np.clip(((t-X[0])/(X[1]-X[0])).astype(int),0,2999)],0)
    kk=r1/(r1+x);gg=np.full_like(x,9)
    for vv in np.r_[1,1+np.linspace(0,1,1500)[1:]**1.5*(R0/r0-1)]: w=vv<=np.maximum(1,x/r0);t=vv-1-kk*(vv*vv-1)+vv*Pf(x/(sa*vv));gg=np.where(w,np.minimum(gg,t),gg)
    W=4*(n+2)*(om**2+(b+b1)*om+b*b1)-(2*n+8)*LS(om-cc*Q-k,sqrt(d2)*So)+x**(n-1)*gg
    lev=[t for t in np.r_[np.arange(1.04,1.6,.05),np.arange(1.6,sqrt(3.5*lb)*(1+1e-14)-.02,.1)]]
    if c['broad']: mu={j:m0((x>X_)*1.,c['mx%d'%j]) for j,X_ in enumerate(lev) if 'mx%d'%j in c}
    def gm(wts,sc):
        if not c['broad']: return gam(x/sb)
        s=np.full_like(x,g[0])
        for i,j,w in wts:
            w=w/sc;yi=1+.02*(i+1)
            if j<0: s=s+w*(x>=sb*yi)
            else: s=s+w*Lam(mu[j],np.arccos(sb*yi/lev[j]))/mu[j]*(x>lev[j])
        return s
    U0=dl+C*(nu4**2*y**2+(nu2**2-nu4**2)*LS(y-c2*Q-k2,sqrt(d2)*Sy))
    T=m0(U0-gm(c['T'][2] if len(c['T'])>2 else [],1),c['T']);D1=max(0,-m0(-W,c['D']));DT=N1**((n-1)/n)*(1+T)-1
    r='N1 %.7f b %.6f b1 %.6f S %.6f %.6f T %.7f D1 %.7f DT %.7f'%(N1,b,b1,So,Sy,T,D1,DT)
    if 'F' in c and D1<=DT:
        t,w0,N0=c['fin']['th'],c['fin']['w0'],c['fin']['N0'];a0=min(log(1+D1)-t*D1,log(1+DT)-t*DT);U=U0-gm(c['F'][2] if len(c['F'])>2 else [],1/(1+w0));F=a0+t*W-(n-1)/n*(log(N0)-1+x**n/N0)-log(1+w0)-(U-w0)/(1+w0);r+=' E F >= %.7f'%-m0(-F,c['F'])
    return r
L=json.load(open('../code/p8_n6_certificates.json'));V={l.split()[0]:l.strip() for l in open(sys.argv[1]) if l[:1].isdigit() and 'N1' in l}
for i in map(int,sys.argv[2:]): print(i,cell(L[i]));print('   ',V.get(str(i),'-')[:260])
