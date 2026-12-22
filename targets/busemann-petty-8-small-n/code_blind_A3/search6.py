# Curated by Paata Ivanisvili
"""Floating-point SEARCH of the certificate for Theorem B_6 (R^6). Not rigorous; certificate6.json is checked by verify6.py.
x=rho; F=x^2, y=x^5-1, X=x^8-1; all functions of x are polynomials on finitely many intervals. The notation is that of the report."""
import numpy as np, cvxpy as cp, json, time, sys, warnings
from math import lgamma
from scipy.optimize import linprog
from numpy.polynomial.legendre import leggauss
warnings.filterwarnings('ignore')
n=6; nu2=1/5; nu4=3/35; D2=20; f9=lambda z: float('%.9g'%z)
kap=lambda m: np.pi**(m/2)/np.exp(lgamma(m/2+1))
phB=kap(5)/(kap(6)*np.sqrt(8))
def ep_(p): return np.exp(lgamma((p+1)/2)+lgamma(n/2)-lgamma(.5)-lgamma((n+p)/2))
TC=np.linspace(0,1,1201); m0=lambda t:(1+t+t**2+t**3+t**4+t**5)/6; m2=lambda t:(1+3*t+6*t**2+10*t**3+15*t**4+21*t**5)/168
t_=1-TC; M0=m0(t_); M2=m2(t_); BCU=np.sqrt(M2)/(2*M0**1.5)/phB; HCU=np.sqrt(M0/M2)      # a=theta*BCU(c), h>=q*HCU(c)
def Gam(a,x):
    b=a**7; lo=np.full_like(b,.05); hi=np.full_like(b,20.)
    for _ in range(50): m=(lo+hi)/2; d=b*(m**5+m**7)<2; lo=np.where(d,m,lo); hi=np.where(d,hi,m)
    y=np.maximum((lo+hi)/2,x); return b*(1/y-y)+(1-y**-6.)/3
# ---- moment constants: E rho^(6+p) <= (A+l s) lambda^(p/2) N (p>2), >= (A-l s).. for p=1
PS=(1,3,4,6,8,12,20); bet=np.r_[np.linspace(0,.98,393),np.linspace(.981,1,40)]; gX,gW=leggauss(80); gX=(gX+1)/2; gW=gW/2
def Ip(p): return np.array([b**(p+1)/(p+1)+(1-b)*(((b+(1-b)*gX)**p*(1-gX)**5)@gW) for b in bet])
J0,J2=Ip(0),Ip(2); PH=np.sqrt(J2/J0)/(2*J0)/phB; CP={p:Ip(p)/J0*(J0/J2)**(p/2)/(ep_(p)*n/(n+p)*(n+2)**(p/2)) for p in PS}
SG=[1,1.01,1.02,1.03,1.045,1.06,1.08,1.1,1.13,1.16,1.2,1.25,1.3,1.4,1.6]
def Ktab():
    from scipy.optimize import minimize_scalar
    T={}
    for p in PS:
        T[p]=[]
        for s in SG:
            c=CP[p]
            if p>2: o=minimize_scalar(lambda l:(c-l*PH).max()+l*s,bounds=(0,50*c.max()),method='bounded',options=dict(xatol=1e-9)); l=f9(o.x); A=f9((c-l*PH).max()*(1+2e-5)+1e-6)
            else: o=minimize_scalar(lambda l:-((c+l*PH).min()-l*s),bounds=(0,5),method='bounded',options=dict(xatol=1e-9)); l=f9(o.x); A=f9((c+l*PH).min()-1e-5)
            T[p].append((A,l))
    return T
KT=Ktab()
def Kbest(p,s):
    v=[(A+l*s if p>2 else -(A-l*s),i) for i,(A,l) in enumerate(KT[p])]; return min(v)[1]
def lpsup(F,y,G):
    o=linprog([1]+[0]*(1+G.shape[1]),A_ub=np.c_[-np.ones_like(y),-y,-G],b_ub=-F,bounds=[(None,None)]*2+[(0,None)]*G.shape[1],method='highs'); return o.x if o.status==0 else None
class Cell:
    def __init__(s,l1,l2,N1,N2,M=110,MF=1500,nl=24):
        s.l1,s.l2,s.N1,s.N2=l1,l2,N1,N2; s.r=np.sqrt(3*l1/8)*(1-1e-13); s.R=np.sqrt(3.5*l2)*(1+1e-13); smax=np.sqrt(l2)/N1; s.ki=[Kbest(p,smax) for p in PS]; s.K=[KT[p][i][0]+(1 if p>2 else -1)*KT[p][i][1]*smax for p,i in zip(PS,s.ki)]
        s.lev=np.round(np.linspace(1.05,s.R*.985,nl),3); L=np.r_[s.lev,s.lev+1e-7]; s.x=np.sort(np.r_[np.linspace(s.r,s.R,M),np.linspace(.9,1.1,21),L]); s.xf=np.sort(np.r_[np.linspace(s.r,s.R,MF),np.linspace(.97,1.03,61),L]); s.c={}
    def G(s,x): return np.array([x**8-s.l2*x**6,s.l1*x**6-x**8,x**6-s.N2,s.N1-x**6]+[(x**(6+p)-K*s.l2**(p/2)*x**6)/s.R**p if p>2 else K*s.l1**.5*x**6-x**7 for p,K in zip(PS,s.K)]).T
    def grid(s): 
        if 'g' not in s.c: s.c['g']=(s.x**5-1,s.G(s.x),s.xf**5-1,s.G(s.xf))
        return s.c['g']
    def empty(s):
        y,G,yf,Gf=s.grid(); m=G.shape[1]; o=linprog([-1]+[0]*(1+m),A_ub=np.c_[np.ones_like(y),-y,-G],b_ub=0*y,bounds=[(None,1)]+[(-1e5,1e5)]+[(0,1e5)]*m,method='highs')
        if o.status!=0 or o.x[0]<.3: return None
        z=[f9(v) for v in o.x[1:]]; t=(z[0]*yf+Gf@np.array(z[1:])).min(); return dict(kind='empty',E=z,t=float(t)) if t>.05 else None
    def sup(s,key,f):
        """certificate [m0,m1,b..] of E f<=m0, constant corrected on the fine grid"""
        if key not in s.c:
            y,G,yf,Gf=s.grid(); o=lpsup(f(s.x),y,G)
            if o is None: s.c[key]=None
            else:
                o=np.array([f9(v) for v in o]); m=(o[0]+o[1]*yf+Gf@o[2:]-f(s.xf)).min(); sc=max(1e-7,2e-5*abs(o[0])); o[0]=f9(o[0]-min(m,0)+sc); s.c[key]=[float(v) for v in o]
        return s.c[key]
    def par(s,gm):
        k=('p',gm)
        if k not in s.c:
            th2=min(1.,s.N2/np.sqrt(s.l1)); th1=s.N1/np.sqrt(s.l2); a=th2*BCU; xh=np.sqrt(s.l1/8)*HCU*s.N2**(-1/6); al_=np.linspace(min(th1,th2)*BCU[0],th2*BCU[0],10); a=np.r_[al_,a]; xh=np.r_[0*al_+xh[0]*0,xh]; Ga=Gam(a,xh)
            o=linprog([1,0],A_ub=np.c_[-np.ones_like(a),-(a-1)],b_ub=-(Ga-gm*(a-1)**2),bounds=[(0,None),(None,None)],method='highs'); de,al=f9(o.x[0]+4e-5),f9(o.x[1]); ph=de+al*(a-1)+gm*(a-1)**2
            z=np.unique(np.round(np.r_[np.linspace(.86,1.2,18),np.linspace(1.24,s.R*s.N2**(-1/6),14)],4)); g=(ph[None,:]-Gam(np.broadcast_to(a,(len(z),len(a))).copy(),np.maximum(xh[None,:],z[:,None]))).min(1)-3e-5; g=np.maximum.accumulate(np.maximum(0,g)); s.c[k]=(de,al,z,np.array([f9(v) for v in g]))
        return s.c[k]
bb=np.linspace(0,np.pi,40001); VV=(8/(3*np.pi))*(3*bb/8-np.sin(2*bb)/4+np.sin(4*bb)/32)
capV=lambda b: np.interp(np.minimum(b,np.pi),bb,VV); capb=lambda m: np.interp(m,VV,bb)
def broad(s,gm):
    k=('b',gm)
    if k not in s.c:
        de,al,z,g=s.par(gm); lev=s.lev; out=[]
        for xj in lev:
            c=s.sup(('t',xj),lambda x: (x>xj)*1.0); Mj=min(1.,max(c[0],1e-9)); u=z*s.N2**(1/6)/xj; ok=u<1; dg=np.diff(np.r_[0,g]); out.append((dg[ok]*capV(capb(Mj)+np.arccos(u[ok]))).sum()/Mj)
        s.c[k]=(lev,np.array(out)*(1-1e-6))
    return s.c[k]
def solve(s,gm,x1,ep,x2,dd,ey,final=False):
    x=s.x; y,G,yf,Gf=s.grid(); F=lambda x:x*x; X=lambda x:x**8-1; qu=s.sup('F+',F); qd=s.sup('F-',lambda x:-x*x)
    if qu is None or qd is None: return -9.,None
    w0=f9((qu[0]-qd[0])/2); hh=f9((qu[0]+qd[0])/2*(1+1e-6)+1e-8); de,al,z,g=s.par(gm); v1=s.N1**(2/3); v2=s.N2**(2/3); Nh=f9((s.N1+s.N2)/2)
    cX=s.sup(('X',x1),lambda x:np.maximum(X(x)-X(x1),0)); BX=max(cX[0],0.); GG=lambda x:x**5-1-dd*X(x); G2=GG(x2); gn=lambda x:np.where(x>x2,G2,GG(x)); cY=s.sup(('Y',x2,dd),lambda x:np.abs(GG(x)-gn(x))); Bf=max(cY[0],0.); lev,B=broad(s,gm); cy=v2*gm*(nu2**2-nu4**2)
    def base(x,y): return x**4+8*(x*x-w0)**2-8*hh*hh-Nh**(2/3)-(2/3)*Nh**(-1/3)*(x**6-Nh)-v2*(de+gm*nu4**2*y*y)-cy*(1+1/ey)*D2*Bf*np.abs(GG(x)-gn(x))
    Xh=lambda x:np.minimum(X(x),X(x1)); Xf=lambda x:np.maximum(X(x)-X(x1),0); st=lambda x:np.array([(x>xj)*b for xj,b in zip(lev,B)]).T*v1
    best=None
    for it in range(3 if final else 1):
        c=cp.Variable(2);d0=cp.Variable();mu=cp.Variable();be=cp.Variable(G.shape[1],nonneg=True);om=cp.Variable(len(lev),nonneg=True);t=cp.Variable()
        LL=base(x,y)-t-mu*y+G@be+st(x)@om; rows=[np.sqrt(5*(1+ep))*(F(x)-c[0]*Xh(x)-c[1]),np.sqrt(cy*(1+ey))*(gn(x)-d0),np.sqrt(5*(1+1/ep)*D2*BX*Xf(x))*c[0]]
        pr=cp.Problem(cp.Maximize(t),[cp.SOC(LL+1,cp.vstack([2*q for q in rows]+[LL-1]),axis=0),cp.sum(om)<=1])
        try: pr.solve(solver=cp.CLARABEL)
        except Exception: return -9.,None
        if t.value is None: return -9.,None
        k,k0=map(f9,c.value); e0=f9(float(d0.value)); m1=f9(float(mu.value)); b=np.array([f9(max(0,v)) for v in be.value]); o=np.array([f9(max(0,v)*(1-1e-7)) for v in om.value]); o[o<1e-6]=0; u=s.xf
        val=base(u,yf)-m1*yf+Gf@b+st(u)@o-5*(1+ep)*(F(u)-k*Xh(u)-k0)**2-cy*(1+ey)*(gn(u)-e0)**2-5*(1+1/ep)*D2*BX*Xf(u)*k*k; tt=float(val.min())
        if best is None or tt>best[0]: best=(tt,dict(kind='cell',Nh=Nh,g=[de,al,gm],z=[float(v) for v in z],gl=[float(v) for v in g],x1=x1,ep=ep,cX=cX,x2=x2,dd=dd,ey=ey,cY=cY,cu=qu,cd=qd,w0=w0,hh=hh,F=[k,k0,e0,m1],b=[float(v) for v in b],lev=[float(v) for v,q in zip(lev,o) if q>0],om=[float(v) for v in o if v>0],cM=[s.sup(('t',v),None) for v,q in zip(lev,o) if q>0],t=tt))
        if not final or tt>float(t.value)-1e-5: break
        i=[j for j in range(1,len(u)-1) if val[j]<=val[j-1] and val[j]<=val[j+1] and val[j]<float(t.value)-1e-6][:12]+[0,len(u)-1]; x=np.sort(np.r_[x,u[i]]); y=x**5-1; G=s.G(x)
    return best
ST=dict(dd=[.04,-.04],x2=[.08,-.08],x1=[.08,-.08],gm=[1.12,1/1.12],ey=[1.5,1/1.5],ep=[1.5,1/1.5]); MUL=('gm','ey','ep')
def improve(s,z,best,target,tmax=6):
    t0=time.time(); imp=True
    while imp and best[0]<target and time.time()-t0<tmax:
        imp=False
        for k in ('gm','dd','x1','x2','ey','ep'):
            for f in ST[k]:
                q=dict(z); q[k]=f9(z[k]*f) if k in MUL else f9(z[k]+f); v=solve(s,**q)
                if v[0]>best[0]+1e-5: best=v; z=q; imp=True; break
            if best[0]>=target: break
    return best,z
if __name__=='__main__':
    t0=time.time(); P0=dict(gm=20.,x1=1.58,ep=.15,x2=1.5,dd=.3,ey=.3)
    for l1,l2,N1,N2 in ((1.05,1.05,1.0106,1.0106),(1.05,1.052,1.0104,1.0112),(1.05,1.055,1.0106,1.0125),(1.02,1.022,1.0040,1.0045),(1.08,1.085,1.0165,1.018),(1.2,1.21,1.044,1.05),(1.6,1.65,1.12,1.14),(2.,2.1,1.2,1.23)):
        s=Cell(l1,l2,N1,N2); e=s.empty(); p=dict(P0); p['gm']=20. if l1<1.07 else 17. if l1<1.15 else 12. if l1<1.4 else 6. if l1<1.8 else 2.
        a=solve(s,**p); b,z=improve(s,p,a,9.,8); b2=solve(s,final=True,**z); print(l1,l2,N1,N2,'empty' if e else '','start %.4f'%a[0],'improved %.4f final %.4f'%(b[0],b2[0]),z,'%.1fs'%(time.time()-t0),flush=True)
