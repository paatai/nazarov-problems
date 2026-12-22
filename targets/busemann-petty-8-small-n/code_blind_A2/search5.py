# Curated by Paata Ivanisvili
"""Floating-point SEARCH of the certificate for Theorem B_5 (R^5). Not rigorous; certificate5.json is checked by verify5.cpp and verify5.py.
x=rho; y=x^4-1; X=x^7-1; W(x)=int_1^x t sqrt(ra/(ra+t))dt; Q=(W'(1)/4)y-W>=0; I=[ra,sqrt(3 l2)].
Moment functions with E<=0:  G1=x^5-N2, G2=N1-x^5, G3=x^7-l2x^5, G4=l1x^5-x^7, G5=c0(rb)-(1-x)_+^2 (only if rb is given)."""
import numpy as np, cvxpy as cp, json, time, sys, warnings
from scipy.optimize import linprog
warnings.filterwarnings('ignore')
def om(t,r): return np.sqrt(r)*(2/3*(r+t)**1.5-2*r*np.sqrt(r+t))
c0=lambda b:1.5*((1-b)*(1-b*b)-(1-b**3)/3+2*b*np.log(b)+b*(1-b*b)+b-b*b)
C=np.linspace(0,1,1500)
def mm(c):
    c=np.asarray(c,float); s=np.where(c<1e-3,1e-3,c); m0=(1-(1-s)**5)/(5*s); m2=1/3-c+6*c*c/5-4*c**3/6+c**4/7; m0=np.where(c<1e-3,1-2*c+2*c*c,m0); return m0,m2
M0,M2=mm(C); BC=8*np.sqrt(7)/15*np.sqrt(M2)/M0**1.5; HQ=np.sqrt(M0/M2)
def curve(l1,l2,N1,N2):
    th2=min(N2/np.sqrt(l1),1.0); th1=N1/np.sqrt(l2); a=th2*BC; x=np.sqrt(l1/7)*HQ*N2**-.2; yy=np.maximum(1/a,x); G=a**6*(1-yy)+(1-yy**-5)/5
    al=np.linspace(min(th1,th2)*BC[0],th2*BC[0],12); return np.r_[al,a],np.r_[al**6-1.2*al**5+.2,G],th2
def parab(a,G,gam):
    o=linprog([1,0],A_ub=np.c_[-np.ones_like(a),-(a-1)],b_ub=-(G-gam*(a-1)**2),bounds=[(0,None),(None,None)],method='highs'); return o.x
def lpsup(F,y,G):
    o=linprog([1]+[0]*(1+G.shape[1]),A_ub=np.c_[-np.ones_like(y),-y,-G],b_ub=-F,bounds=[(None,None)]*2+[(0,None)]*G.shape[1],method='highs'); return o.x if o.status==0 else None
def grid(ra,l2,n): 
    x=np.linspace(ra,np.sqrt(3*l2),n-1); return np.sort(np.r_[x,1.0])
def funcs(x,l1,l2,N1,N2,ra,rb):
    y=x**4-1; X=x**7-1; W=om(x,ra)-om(1.,ra); a1=np.sqrt(ra/(1+ra)); Q=a1/4*y-W
    G=np.c_[x**5-N2,N1-x**5,x**7-l2*x**5,l1*x**5-x**7,(c0(rb)-np.maximum(1-x,0)**2) if rb else 0*x-1]; return y,X,W,Q,G
NX=170
class P5:
    def __init__(s):
        n=NX; s.K=cp.Parameter(n);s.Y=cp.Parameter(n);s.sy=cp.Parameter(n);s.X=cp.Parameter(n);s.G=cp.Parameter((n,5));s.w=cp.Parameter(n)
        s.c=cp.Variable(2);s.d=cp.Variable(2);s.mu=cp.Variable();s.be=cp.Variable(5,nonneg=True);s.t=cp.Variable(); L=s.K-s.t-s.mu*s.Y+s.G@s.be
        s.pr=cp.Problem(cp.Maximize(s.t),[cp.SOC(L+1,cp.vstack([2*(s.w-s.c[0]*s.X-s.c[1]),2*np.sqrt(3/64)*(s.sy-s.d[0]*s.X-s.d[1]),L-1]),axis=0)])
PR=P5(); f9=lambda z:float('%.9g'%z)
def sub(l1,l2,N1,N2,ra,rb,gams):
    xf=grid(ra,l2,900); yf,Xf,Wf,Qf,Gf=funcs(xf,l1,l2,N1,N2,ra,rb)
    # empty?  maximize eta: al*y+be.G>=eta, normalised
    o=linprog([-1]+[0]*6,A_ub=np.c_[np.ones_like(yf),-yf,-Gf],b_ub=0*yf,bounds=[(None,1)]+[(-1e4,1e4)]+[(0,1e4)]*5,method='highs')
    if o.status==0 and o.x[0]>.02:
        z=o.x; return dict(kind='empty',l1=l1,l2=l2,N1=N1,N2=N2,ra=ra,rb=rb,E=[f9(v) for v in z[1:]],t=z[0],rel=9.)
    q=lpsup(Qf,yf,Gf); q[0]=max(q[0],0)*1.002+2e-6; p=lpsup(-Qf,yf,Gf); p[0]=p[0]*(1 if p[0]>0 else .998)+2e-6     # p[0]>=E(-Q): -p[0]<=E Q<=q[0]
    w0=f9((p[0]-q[0])/2); hh=f9((q[0]+p[0])/2*1.0001+1e-8)      # E W=-E Q in [w0-hh,w0+hh]
    ac,Gc,th2=curve(l1,l2,N1,N2); v2=N2**.8; Nh=f9((N1+N2)/2); vh=Nh**.8; sl=.8*Nh**-.2      # v=N^(4/5)<=vh+sl(N-Nh)
    x=grid(ra,l2,NX); y,X,W,Q,G=funcs(x,l1,l2,N1,N2,ra,rb); best=None
    PR.Y.value=y;PR.X.value=X;PR.G.value=G;PR.w.value=np.sqrt(18)*W
    for gm in gams:
        de,al=parab(ac,Gc,gm); de+=1.2e-5; PR.K.value=1+28*(W-w0)**2-28*hh*hh-vh-sl*(x**5-Nh)-v2*(de+gm*y*y/64); PR.sy.value=np.sqrt(v2*gm)*y
        try: PR.pr.solve(solver=cp.CLARABEL)
        except Exception: continue
        if PR.t.value is None: continue
        if best is None or PR.t.value>best['t']:
            s=np.sqrt(18); sg=np.sqrt(v2*gm) if gm>0 else 1.; best=dict(kind='cell',l1=l1,l2=l2,N1=N1,N2=N2,Nh=Nh,ra=ra,rb=rb,g=[f9(de),f9(al),f9(gm)],w0=w0,hh=hh,Q=[f9(v) for v in q],P=[f9(v) for v in p],F=[f9(PR.c.value[0]/s),f9(PR.c.value[1]/s),f9(PR.d.value[0]/sg),f9(PR.d.value[1]/sg),f9(PR.mu.value)]+[f9(max(0,v)) for v in PR.be.value],t=float(PR.t.value))
    if best is None: return None
    k,k0,d,d0,mu=best['F'][:5]; de,al,gm=best['g']; F=1+28*(Wf-w0)**2-28*hh*hh-18*(Wf-k*Xf-k0)**2-vh-sl*(xf**5-Nh)-v2*(de+gm*(yf*yf+3*(yf-d*Xf-d0)**2)/64)-mu*yf+Gf@np.array(best['F'][5:]); best['t']=float(F.min()); best['rel']=best['t']/(N1-1) ; return best
def Nrange(l1,l2):
    """multipliers for -lo[0]<=N<=hi[0]; the constants are raised where the inequality fails between the grid points"""
    f=lambda x:(x**4-1,np.c_[x**7-l2*x**5,l1*x**5-x**7]); x=grid(np.sqrt(3*l1/7),l2,1500); xx=grid(np.sqrt(3*l1/7),l2,60000); y,G=f(x); yy,GG=f(xx); r=[]
    for sg in (-1,1):
        o=lpsup(sg*x**5,y,G); o[0]+=2e-6; o=np.array([f9(v) for v in o]); m=(o[0]+o[1]*yy+GG@o[2:]-sg*xx**5).min()
        if m<=0: o[0]=f9(o[0]-m+1e-6)
        r.append([float(v) for v in o])
    return r
