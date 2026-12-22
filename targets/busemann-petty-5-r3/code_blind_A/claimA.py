# Curated by Paata Ivanisvili
# Blind reconstruction A, claim A: verification of the final numerical inequality (Section 6.5 of the report)
# on boxes in the parameters a=|D_4|^2, b=|D_6|^2, c=sum_{l>=8}|D_l|^2.  All bounds are monotone in the parameters,
# so the value at the unfavourable corner bounds the whole box.  Margins are far above rounding errors.
import numpy as np
from fractions import Fraction as Fr
from math import factorial
sq=np.sqrt
# ---- exact constants
def tau(l): k=l//2; return Fr((-1)**(k+1)*factorial(l-2),2**l*factorial(k-1)*factorial(k+1))
def P0(l): k=l//2; return Fr((-1)**k*factorial(l),2**l*factorial(k)**2)
print('tau_2..tau_12:',[str(tau(l)) for l in range(2,14,2)],' P_l(0):',[str(P0(l)) for l in range(2,14,2)])
K4=1/8; K6=sq(13)/64; K8=float(sq(float(Fr(4,3)-1-20*tau(2)**2-36*tau(4)**2-52*tau(6)**2)))
B4=3/64; B6=sq(13)*5/1024
B8=float(sq(32/(3*np.pi**2)-1-float(20*tau(2)**2*P0(2)**2+36*tau(4)**2*P0(4)**2+52*tau(6)**2*P0(6)**2)))
print('K8, B8 =',K8,B8)
# ---- gamma = max || g_H - <g_H> || for |H|=1, g_H(z)=3<Hz,z>^2-2|Hz|^2 (polynomial of degree 4: exact quadrature)
z,w=np.polynomial.legendre.leggauss(12); f=2*np.pi*np.arange(24)/24; Z,F=np.meshgrid(z,f,indexing='ij'); s=sq(1-Z**2)
U=np.stack([s*np.cos(F),s*np.sin(F),Z],-1).reshape(-1,3); W=np.repeat(w,24)/48
g=0
for th in np.linspace(0,2*np.pi,2881):
    lam=np.array([1,-1,0])/sq(2)*np.cos(th)+np.array([1,1,-2])/sq(6)*np.sin(th)
    q=3*((U**2)@lam)**2-2*(U**2)@lam**2; m=(W*q).sum(); assert abs(m+4/15)<1e-12
    g=max(g,sq((W*(q-m)**2).sum()))
GAM=0.3456; print('gamma =',g,' used:',GAM); assert g<GAM-5e-5
# ---- a priori bound for d and one-parameter iteration
def Fone(d):      # valid for a+b+c<=d, a<=3d/11
    H=min(sq(3*d/11)/8+sq(8*d/11/192),1/3); H=max(H,min(sq(d/192),1/3)); v=d/1536; e=d/64; c3=(6-8*H+3*H*H)/(1-H)**3
    return 1.5*(1+e)**4*(1+c3*v)*(1+4*e+(6+4*H+H*H)*(v+H*sq(v*d)))-1
H0=2/sq(3)-1; T=(H0*27/8+(1/3)*(1+H0)**-3)/(H0+1/3); d=(8/3)*((1+sq(5))/3)**4*T-1; print('a priori: d <=',d)
n=0
while Fone(d)<d-1e-6: d=Fone(d)+1e-9; n+=1
DS=0.655; print('after',n,'steps: d <=',d); assert d<DS and Fone(DS)<DS
# ---- boxes
def corner(a0,a1,b1,c1):
    e=b1/64+7*c1/1536-a0/24; H=K4*sq(a1)+K6*sq(b1)+K8*sq(c1); be=B4*sq(a1)+B6*sq(b1)+B8*sq(c1)
    v=a1/576+b1/4096+c1/16384; vb=a1/576*9/64+b1/4096*25/256+c1/16384*(35/128)**2
    return e,H,be,v,vb
def test(a0,a1,b0,b1,c0,c1):
    e,H,be,v,vb=corner(a0,a1,b1,c1); ok=e>=0; e=np.maximum(e,0)
    c3=(6-8*H+3*H*H)/(1-H)**3; J=(1+e)**4*(1+c3*v)
    d1=a1+b1+c1; E4=1+4*e+(6+4*H+H*H)*(v+H*sq(v*d1)); ok&=(a0+b0+c0<=1.5*J*E4-1)       # other boxes contain no solution
    S=J*(1+be)**2*(1+H); hmax=J*(1+be)**2
    A2=2*(1+H)*J*e/(1+e)+(3-2*H)/(1-H)**2*v
    m=(1+J*J)/2; dev=(J*J-1)/2+sq(4*v+(J*J*((1+be)**4-1)/be)**2*vb)
    k=4/15*(4*sq(3)-6)
    def lowerr(D):
        om=2*D/3; Hn=sq(2/3)*D; M=(np.exp(2*om)-1)/om*Hn; tr=2*Hn**2*np.exp(2*om)
        dt=np.exp(1.5*om)*(np.exp(2*om)*dev+m*sq((2*M**2+tr**2)/15)); low=1-om*A2-Hn**2/3*np.exp(2*om)*hmax**2
        return low-dt*GAM*15/4
    D=A2/(k*0.6); good=k*lowerr(D)*D>A2
    for _ in range(40): D=A2/(k*lowerr(D))*(1+1e-9)
    good&=k*lowerr(D)*D>A2
    om=2*D/3; Sp=np.cosh(np.arccosh(S)+D); X4=dev*np.exp(om/2)+4*m*np.sinh(om)**2
    s4=sq(90)*3/8*X4*np.exp(om)*hmax; t0=sq(1.185**2-1)
    crit=1.185+np.maximum(Sp-1.185,0)/np.maximum(1-s4/t0,1e-9)**2
    good&=(s4<t0)&(crit<10.24/6)
    return ok,good,dict(S=S,J=J,D=D,Sp=Sp,s4=s4,crit=crit,dev=dev,H=H,be=be)
na,nb,nc=0.002,0.005,0.005
aa=np.arange(0,3*DS/11,na); bb=np.arange(0,DS,nb); cc=np.arange(0,DS,nc)
tot=0; mx={}
for a0 in aa:
    b0,c0=[x.ravel() for x in np.meshgrid(bb,cc,indexing='ij')]; kp=a0+b0+c0<=DS; b0,c0=b0[kp],c0[kp]
    ok,good,r=test(a0,a0+na,b0,b0+nb,c0,c0+nc); tot+=ok.sum()
    if not good[ok].all(): j=np.where(ok&~good)[0]; print('FAIL',a0,b0[j[:3]],c0[j[:3]],{k:x[j[:3]] for k,x in r.items()}); break
    for k_ in ('S','J','D','Sp','s4','crit','H','dev'):
        if ok.any(): mx[k_]=max(mx.get(k_,0),r[k_][ok].max())
else: print('all',tot,'boxes pass;  6*1.185 =',6*1.185,'< 64/9 =',64/9)
print('largest values on the boxes:',{k:round(float(x),4) for k,x in mx.items()},' allowed: crit <',10.24/6)
