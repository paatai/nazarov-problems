# Curated by Paata Ivanisvili
"""Audit: own certificates for (G1), (G2) of Theorem 8.1 (interval arithmetic of ivec.py, own parametrisation) and the constants p_min, p_c.
Phi is enclosed by scipy erfc widened by 1e-13 relative (library error < 1e-15 relative)."""
import numpy as np
from scipy.special import erfc
from ivec import IV,dn,up,S3
import own_chain
from ownlib import arb,SP2,RT2,PH3
import ownlib as L
d=own_chain.run(verbose=False); T1=d['T'][1]; c=d['c']; a1=L.S3-T1
Phi=lambda x:SP2*(x/RT2).erfc()
B1=c*(Phi(a1)-d['V'][1]*PH3*T1**5); pc=(arb('0.5')-B1)/(Phi(arb(1))-Phi(a1)); pmin=c*(-arb('0.169')*(L.S3-1)**4).exp()
print('chain',d['ok'],'c',c.str(15),'B(a1)',B1.str(12),'p_c',pc.str(10),'p_min',pmin.str(8),' p_c*phi(1)<0.76:',bool(pc*(-arb(1)/2).exp()<arb('0.76')),' M(1,3.5)<a_1:',bool(arb('4.5')/(4+arb('2.5')**2).sqrt()<a1))
pmin_=float(pmin.lower())*(1-1e-14); pc_=float(pc.upper())*(1+1e-14); c_=float(c.upper())*(1+1e-14)
def PhiU(x): return np.sqrt(np.pi/2)*erfc(x/np.sqrt(2))*(1+1e-13)
def PhiL(x): return np.sqrt(np.pi/2)*erfc(x/np.sqrt(2))*(1-1e-13)
def adapt(test,lo,hi,maxd=60):
    n=0
    for k in range(maxd):
        if len(lo)==0: return True,n,k
        n+=len(lo); ok=test(IV(lo[:,0],hi[:,0]),IV(lo[:,1],hi[:,1])); lo=lo[~ok]; hi=hi[~ok]
        w=(hi-lo)/np.array([W0,1.0]); i=np.argmax(w,1); r=np.arange(len(lo)); m=(lo[r,i]+hi[r,i])/2; l2=lo.copy(); h1=hi.copy(); h1[r,i]=m; l2[r,i]=m
        lo=np.concatenate([lo,l2]); hi=np.concatenate([h1,hi])
    return False,n,(lo[:3],hi[:3])
def geom(b,a):
    h=(b-a)*IV(0.5); dd=1+h.sq(); m2m1=(a*b-1)/dd; m2=(1+m2m1.meet(IV(np.full_like(m2m1.l,0.0),np.full_like(m2m1.l,1.0)))) if False else 1+m2m1
    return h,dd,m2m1,m2
def t1(b,a):           # boxes in (b,a); points with ab<1 are not needed
    h,dd,e,m2=geom(b,a); lhs=pmin_*(1+b*h)*((-m2)*IV(0.5)).exp()/(dd*dd.sqrt()); rhs=2*a/(1+a.sq()).sq()
    return ((lhs-rhs).l>0)|(up(a.h*b.h)<1)
W0=2.5; g=np.linspace(1,3.5,11); f=np.linspace(0,1,11); lo=np.array([(x,y) for x in g[:-1] for y in f[:-1]]); hi=np.array([(x,y) for x in g[1:] for y in f[1:]])
print('(G1)',adapt(t1,lo,hi))
def t2(b,t):           # a = 1/b + t(1-1/b), t in [0,1]
    ib=b.inv(); a=ib+t*(1-ib); a=IV(np.maximum(a.l,1/b.h*(1-1e-15)),np.minimum(a.h,1.0)); h=(b-a)*IV(0.5); dd=1+h.sq(); e=t*(b-1)/dd; m=(1+e).sqrt()
    U1=(np.exp(-0.5)*(1+1e-15)*e/(1+m)).h; U2=PhiU(1.0)-PhiL(m.h); U=np.minimum(U1,U2)
    r=IV(np.zeros_like(U),up(up(2*pc_*np.maximum(U,0))+up(c_*PhiU(b.l))))/a.sq(); return (1/(1+a.sq())-r).l>0
W0=16.5; g=np.linspace(3.5,20,34); lo=np.array([(x,y) for x in g[:-1] for y in f[:-1]]); hi=np.array([(x,y) for x in g[1:] for y in f[1:]])
print('(G2)',adapt(t2,lo,hi))
