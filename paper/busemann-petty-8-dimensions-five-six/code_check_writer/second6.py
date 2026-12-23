# Curated by Paata Ivanisvili
# independent floating point evaluation of the second proof for n = 6 (formulas of Section 7.5 of the paper) on all 105 cells of second_n6_certificates.json
import json, sys, numpy as np
from math import gamma as Ga, factorial, pi, sqrt
from numpy.polynomial.legendre import leggauss
n=6;nu2=1/5;nu4=3/35
kap=lambda k:pi**(k/2)/Ga(k/2+1);ph=kap(5)/(kap(6)*sqrt(8));Y6=1/(sqrt(12)*ph);M6=6/(sqrt(2*7*8)*ph)
gx,gw=leggauss(40);gx=(gx+1)/2;gw=gw/2
th=np.linspace(0,1,40001);I0=((1-th[:,None]*gx)**5*gw).sum(1);I2=((1-th[:,None]*gx)**5*gx**2*gw).sum(1);phi=np.sqrt(I2/I0)/(2*I0);chi=np.sqrt(I0/I2)
assert np.diff(phi).min()>-1e-12 and np.diff(chi).min()>-1e-12;phi=np.maximum.accumulate(phi)+1e-15*np.arange(len(phi))
chis=lambda v:np.interp(ph*v,phi,chi,left=sqrt(3))
ep=lambda p:Ga((p+1)/2)*Ga(3)/(sqrt(pi)*Ga((6+p)/2))
be=np.linspace(0,1,8001)
def Ib(p): X=be[:,None]+(1-be[:,None])*gx;return be**(p+1)/(p+1)+((X**p)*(1-gx)**5*gw).sum(1)*(1-be)
J0,J2=Ib(0),Ib(2);Phi=np.sqrt(J2/J0)/(2*J0);PS=(1,3,4,6,8,12,20)
Cb={p:(6+p)/(6*ep(p)*8**(p/2))*Ib(p)/J0*(J0/J2)**(p/2) for p in PS}
z=json.load(open(sys.argv[1]));K=z['K'];C=z['cells'];slack=9
for r in C+z['strips']:
    for p,i in zip(PS,r['ki']):
        A,l=K[str(p)][i];d=(A+l*Phi/ph-Cb[p]) if p>2 else (Cb[p]-A+l*Phi/ph);slack=min(slack,d.min()/abs(Cb[p]).max());assert l>=0
print('A_p, l_p admissible, relative slack',slack)
capm=lambda b:(12*b-8*np.sin(2*b)+np.sin(4*b))/(12*pi);bt=np.linspace(0,pi,200001);ct=capm(bt)
def Lam(mu,t): return 1.0 if mu>=1 else float(capm(min(pi,np.interp(mu,ct,bt)+t)))
def Gs(x,la,lb,Na,Nb,ki,R0):
    sm=sqrt(lb)/Na;G=[x**8-lb*x**6,la*x**6-x**8,x**6-Nb,Na-x**6]
    for p,i in zip(PS,ki):
        A,l=K[str(p)][i];G.append((x**(6+p)-(A+l*sm)*lb**(p/2)*x**6)/R0**p if p>2 else (A-l*sm)*la**.5*x**6-x**7)
    return np.array(G)
# covering
S=z['strips'];ok=S[0]['l1']==1 and all(a['l2']==b['l1'] for a,b in zip(S,S[1:])) and S[-1]['l2']>=8/3-1e-15;used=0
for s in S:
    la,lb=s['l1'],s['l2'];r0,R0=sqrt(3*la/8),sqrt(3.5*lb);x=np.linspace(r0,R0,20001);y=x**5-1;G=Gs(x,la,lb,1.0,sqrt(lb),s['ki'],R0)
    for c,sg in ((s['lo'],1),(s['hi'],-1)): ok&=min(c[2:])>=0 and (c[0]+c[1]*y+sg*x**6+np.array(c[2:])@G).min()>0
    c=[r for r in C if r['l1']==la and r['l2']==lb];used+=len(c);ok&=c[0]['N1']<=max(1,-s['lo'][0]) and c[-1]['N2']>=s['hi'][0] and all(a['N2']==b['N1'] for a,b in zip(c,c[1:]))
print('covering:',ok and used==len(C))
bad=0;mn={'cell':9,'ball':9};hs=9
for r in C:
    la,lb,Na,Nb=r['l1'],r['l2'],r['N1'],r['N2'];r0,R0=sqrt(3*la/8),sqrt(3.5*lb);x=np.linspace(r0,R0,60001);y=x**5-1;Q=x**8-1;G=Gs(x,la,lb,Na,Nb,r['ki'],R0);sb=Nb**(1/6);smax=sqrt(lb)/Na;smin=max(1,sqrt(la)/Nb)
    if r['kind']=='empty': bad+=not((r['E'][0]*y+np.array(r['E'][1:])@G).min()>0 and min(r['E'][1:])>=0);continue
    m0=lambda f,c:c[0]+c[1]*y+np.array(c[2:])@G-f   # must be >= 0
    chk=lambda f,c:min(c[2:])>=0 and m0(f,c).min()>-1e-9
    x1,x2,d=r['x1'],r['x2'],r['dd'];Qt=np.maximum(Q-(x1**8-1),0);Qh=Q-Qt;YY=y-d*Q;Yh=np.where(x<x2,YY,(x2**5-1)-d*(x2**8-1));Yt=YY-Yh
    ok=chk(-x**2,r['cd']) and chk(Qt,r['cX']) and chk(abs(Yt),r['cY']) and all(chk((x>X)*1.,c) for X,c in zip(r['lev'],r['cM'])) and sum(r['om'])<=1+1e-15
    BQ,BY=max(0,r['cX'][0]),max(0,r['cY'][0])
    ball=r['kind']=='ball'
    if ball: de,bt_,CC=0,0,r['C']
    else: de,bt_,CC=r['g'];ok&=chk(x**2,r['cu']) and r['w0']+r['hh']>=r['cu'][0] and r['w0']-r['hh']<=-r['cd'][0]
    # (7.1): M(v) - gamma_i >= sup over x >= max(hhat, z_i)
    v=np.linspace(Y6/smax,M6/smin,40001);hh=sqrt(la/8)*chis(smin*v)/sb;M=de+bt_*(v-1)+CC*(v-1)**2;zz=[0]+list(r['z']);gg=[0]+list(r['gl']);ok&=all(a<=b for a,b in zip(gg,gg[1:]))
    lo,hi=np.full_like(v,.3),np.full_like(v,4.)
    for _ in range(60): m=(lo+hi)/2;w=v**7*(m**5+m**7)<2;lo=np.where(w,m,lo);hi=np.where(w,hi,m)
    for a,g in zip(zz,gg):
        X=np.maximum(np.maximum(hh,a),lo);s=(M-g-(v**7*(1/X-X)+(1-X**-6.)/3)).min();hs=min(hs,s);ok&=s>-1e-9
    k=r['k'] if ball else r['F'][0];k0,d0=(1,0) if ball else r['F'][1:3];e,e1=r['ep'],r['ey']
    E1=(1+e)*(x**2-k*Qh-k0)**2+20*(1+1/e)*k*k*BQ*Qt;E2=(1+e1)*(Yh-d0)**2+20*(1+1/e1)*BY*abs(Yt)
    Br=np.zeros_like(x)
    for X,o,c in zip(r['lev'],r['om'],r['cM']):
        mu=min(1,c[0]);t=0;p=0
        for a,g in zip(r['z'],r['gl']):
            if a*sb<X: t+=(g-p)*Lam(mu,np.arccos(a*sb/X))
            p=g
        Br+=o*t/mu*(x>X)
    if ball:
        m1=-r['cd'][0];ok&=m1<=1
        F=x**4+8*(x**4-(1+m1)*x**2+m1)-5*E1-1-2/3*(x**6-1)-Nb**(2/3)*CC*(nu4**2*y**2+(nu2**2-nu4**2)*E2)+Na**(2/3)*Br-16/5*(1-m1)*y;t=(F[abs(x-1)>1e-3]/(x[abs(x-1)>1e-3]-1)**2).min();ok&=t>.5
    else:
        N0=r['Nh'];F=x**4+8*(x**2-r['w0'])**2-8*r['hh']**2-5*E1-N0**(2/3)-2/3*N0**(-1/3)*(x**6-N0)-Nb**(2/3)*(de+CC*(nu4**2*y**2+(nu2**2-nu4**2)*E2))+Na**(2/3)*Br
        t=(F-r['F'][3]*y+np.array(r['b'])@G).min();ok&=t>0 and min(r['b'])>=0
    mn[r['kind']]=min(mn[r['kind']],t)
    if not ok or abs(t-r['t'])>2e-2*abs(r['t'])+1e-4: bad+=not ok;print('look',r['kind'],la,Na,'ok' if ok else 'NOT OK','value',t,'stored',r['t'])
print(len(C),'cells, not confirmed:',bad,'; smallest E F:',mn['cell'],'; smallest F/(x-1)^2 (first kind):',mn['ball'],'; smallest slack in (7.1):',hs)
print('delta,beta,C ranges',[ (min(q),max(q)) for q in zip(*[r['g'] for r in C if r['kind']=='cell'])],'x1',min(r['x1'] for r in C if 'x1' in r),max(r['x1'] for r in C if 'x1' in r),'levels',max(len(r['lev']) for r in C if 'lev' in r))
