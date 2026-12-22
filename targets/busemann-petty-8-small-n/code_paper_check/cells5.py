# Curated by Paata Ivanisvili
# independent floating point evaluation of Proposition 5.1 (P = 0, S = infinity, delta = beta = 0) on the n = 5 certificate file
import json, numpy as np
from math import gamma as Ga, factorial, pi, sqrt, log, exp
from numpy.polynomial.legendre import leggauss
n=5;d2=14;nu2=1/4;nu4=1/8
kap=lambda k:pi**(k/2)/Ga(k/2+1);ph=kap(n-1)/(kap(n)*sqrt(n+2));Y=1/(sqrt(12)*ph);M_=n/(sqrt(2*(n+1)*(n+2))*ph)
gx,gw=leggauss(40);gx=(gx+1)/2;gw=gw/2
th=np.linspace(0,1,20001);I0=((1-th[:,None]*gx)**(n-1)*gw).sum(1);I2=((1-th[:,None]*gx)**(n-1)*gx**2*gw).sum(1);phi=np.sqrt(I2/I0)/(2*I0);chi=np.sqrt(I0/I2)
o=np.argsort(phi);phs=phi[o];chs=np.maximum.accumulate(chi[o])
def chistar(v): i=np.searchsorted(phs,ph*v,side='right')-1;return np.where(i>=0,np.maximum(chs[np.maximum(i,0)],sqrt(3)),sqrt(3))
ep=lambda p:Ga((p+1)/2)*Ga(n/2)/(sqrt(pi)*Ga((n+p)/2));cp=lambda p:(n+p)/(n*ep(p))*factorial(p)*factorial(n)/factorial(n+p)*((n+1)/2)**(p/2)
PC=[1,3,4,6,8,12,20,40];PJ=[1,3,4,6,8,12]
L=json.load(open('/tmp/bp56w/run/p8_n5_certificates.json'));cnt={'D':0,'F':0,'empty':0};worst=9;bad=0;mF=9
for c in L:
    if 'region' in c or 'Ntop' in c: continue
    la,lb,Na,Nb=c['cell'];Nb=min(Nb or 9,sqrt(lb));sb=Nb**(1/n);r0=sqrt(3*la/(n+2));R0=sqrt((n+1)*lb/2);smin=max(1,sqrt(la)/Nb);smax=sqrt(lb)/Na
    x=np.linspace(r0,R0,40001);y=x**(n-1)-1;Q=x**(n+2)-1
    H=[(x**(n+2)-lb*x**n)/R0**2,(la*x**n-x**(n+2))/R0**2,x**n-Nb,Na-x**n]
    for p in PC: H.append((x**(n+p)-cp(p)*lb**(p/2)*x**n)/R0**p if p>2 else (cp(p)*la**.5*x**n-x**(n+1))/R0)
    if 'K' in c:
        for p,k in zip(PJ,c['K']): H.append((x**(n+p)-k*lb**(p/2)*x**n)/R0**p if p>2 else (k*la**.5*x**n-x**(n+1))/R0)
    H=np.array(H);rhs=lambda m1,e:m1*y+np.array(e[:len(H)])@H[:len(e)]
    m0=lambda f,t:(f-rhs(t[1],t[2])).max()
    if 'empty' in c: cnt['empty']+=1;bad+=not m0(0*x,c['empty'])<0;continue
    om0=lambda x:np.sqrt(r0)*(2/3*(x+r0)**1.5-2*r0*(x+r0)**.5);om=om0(x)-om0(1.0)
    N1=min(1+c['N1'][0],Nb);b=c['b'][0];b1=max(0,-c['b1'][0]);bad+=not(m0(x**n-1,c['N1'])<=c['N1'][0]+1e-12 and m0(-om,c['b'])<=b+1e-12 and m0(om,c['b1'])<=c['b1'][0]+1e-12);C=c['C'];g1,g2=c['g'];st=np.array(c['st']) if c['steps'] else None
    v=np.linspace(Y/smax,M_*min(1,N1/sqrt(la)),20001);hh=sqrt(la/(n+2))*chistar(smin*v)/sb;M=C*(v-1)**2;E=lambda v,x:v**(n+1)*(1-x)+(1-x**(-n))/n
    gam=(lambda t:st[np.clip(np.floor((t-1)*50+1e-9),0,len(st)-1).astype(int)]) if c['steps'] else (lambda t:g1*np.maximum(t-1,0)**2/(1+g2*np.maximum(t-1,0)))
    for t in np.linspace(.7,R0,60): z=np.maximum(hh,t);worst=min(worst,(M-E(v,z)-gam(z)).min()/1)   # (5.7) with P = 0
    U=lambda c2,k2:C*(nu4**2*y**2+(nu2**2-nu4**2)*(y-c2*Q-k2)**2);T=c['T'][0];bad+=not m0(U(c['Tp'][2],c['Tp'][3]),c['T'])<=T+1e-12
    W=lambda cc,k:4*(n+2)*(om**2+(b+b1)*om+b*b1)-(2*n+8)*(om-cc*Q-k)**2
    D1=max(0,-c['D1'][0]) if 'D1' in c else 0;bad+=('D1' in c) and not m0(-W(*c['D1p']),c['D1'])<=c['D1'][0]+1e-12;DT=N1**((n-1)/n)*(1+T)-1
    if c['final'][0][0]=='D1>DT': cnt['D']+=1;bad+=not D1>DT;continue
    q=c['final'][0][2];t,al=q['clog'],q['al'];N0,w0=q['sc'];cc,k,c2,k2=q['p'];cnt['F']+=1;bad+=not min(log(1+D1)-al-t*D1,log(1+DT)-al-t*DT)>-1e-12
    F=al+t*W(cc,k)-(n-1)/n*(log(N0)-1+x**n/N0)-log(1+w0)-(U(c2,k2)-gam(x/sb)-w0)/(1+w0)
    e=q['eta'];z=(F+rhs(q['m1'],e[:-1])+e[-1]*(U(c['Tp'][2],c['Tp'][3])-c['T'][0])).min();mF=min(mF,z);bad+=not z>=q['m0']-1e-12
print(cnt,'not confirmed:',bad,'; smallest slack in (5.7):',worst,'; smallest lower bound of E F:',mF)
