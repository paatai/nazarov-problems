# Curated by Paata Ivanisvili
# search for few-term extensions (see lp2_i1.py); real ratios R1, lambda's from small sets
import numpy as np, sys, itertools, time
from scipy.optimize import linprog
from scan_i1 import r0,A1,C1,s2
ns=np.array(list(range(1,31))+[35,40,50,70,100,200]); vg=np.concatenate([[0],np.geomspace(.03,200,32)])
PH=np.linspace(-np.pi/4,np.pi/4,17); RR=np.geomspace(.1,100,24); aa=(RR[None,:]*np.cos(PH)[:,None]).ravel(); bb=(RR[None,:]*np.sin(PH)[:,None]).ravel(); WW=(1+aa**2+bb**2)**1.5
def Sr(rho,L): return WW*L*L*(1-rho**2)*(aa*aa-2*rho*aa*bb+bb*bb+(1-rho**2)*L*L)**(-1.5)
def solve(rs_,lam,bound=40,sl=0.):
    I=len(rs_);J=len(lam);nv=I*J+2*J+2;ia=nv-2;ie=nv-1
    Aeq=[];beq=[]
    for i in range(I): r=np.zeros(nv); r[i*J:(i+1)*J]=1; Aeq.append(r); beq.append(0)
    r=np.zeros(nv); r[I*J:I*J+J]=1; Aeq.append(r); beq.append(.5)
    r=np.zeros(nv); r[I*J+J:I*J+2*J]=1; r[ia]=2*(A1-(1+s2)*C1); Aeq.append(r); beq.append(1.5-4*s2*C1)
    for j in range(J):
        if lam[j]>0: r=np.zeros(nv); r[[i*J+j for i in range(I)]]=1; r[I*J+j]=2; Aeq.append(r); beq.append(0)
    N,Vv=np.meshgrid(ns,vg,indexing='ij'); N=N.ravel();Vv=Vv.ravel(); G=np.zeros((len(N),nv)); rm=max(rs_)
    for j in range(J):
        e=np.exp(-lam[j]*Vv); q=-N-2*lam[j]+Vv*lam[j]*(1+4*lam[j])
        for i in range(I): G[:,i*J+j]=e*(np.where(N==1,1.,rs_[i]**(N-1.))*N+rs_[i]**(N*1.)*q)
        z=r0**(N-1)*N+r0**N*q; G[:,I*J+j]=2*e*z.real; G[:,I*J+J+j]=-2*e*z.imag
    G/= (rm**N*(1+N*np.minimum(Vv,1)))[:,None]
    S=np.zeros((len(aa),nv))
    for j in range(J):
        L=np.sqrt(1+4*lam[j])
        for i in range(I): S[:,i*J+j]=Sr(rs_[i],L)
        z=Sr(r0,L); S[:,I*J+j]=2*z.real; S[:,I*J+J+j]=-2*z.imag
    S2=-S; S2[:,ie]=1; c=np.zeros(nv); c[ie]=-1
    res=linprog(c,A_ub=np.vstack([-G,S2]),b_ub=np.concatenate([-sl/(1+Vv)*(N>1),np.zeros(len(aa))]),A_eq=np.array(Aeq),b_eq=np.array(beq),bounds=[(-bound,bound)]*(nv-2)+[(.3,2.),(-9,9)],method='highs')
    return res,ia,ie
if __name__=='__main__':
    t0=time.time(); out=[]
    for rs_ in ([0,.6,.85],[0,.7,.9],[0,.5,.75,.9],[0,.6,.8,.92],[.4,.7,.85,.94],[0,.4,.6,.75,.85,.93]):
        for lam in ([0,.2,.6],[0,.3,1.],[0,.15,.5,1.5],[0,.25,.75,2.],[0,.1,.3,1.,3.],[0,.2,.5,1.,2.,4.]):
            res,ia,ie=solve(rs_,lam); e=res.x[ie] if res.x is not None else None; out.append((e if e is not None else -99,rs_,lam,res.x[ia] if e is not None else None))
    out.sort(key=lambda z:-z[0])
    for z in out[:14]: print(np.round(z[0],4),z[1:])
    print('time',time.time()-t0)
