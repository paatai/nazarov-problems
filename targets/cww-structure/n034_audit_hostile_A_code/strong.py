# Curated by Paata Ivanisvili
"""Audit: brute force test of Lemma 5.1(a),(c),(d) and Proposition 5.3 on complete sets J_s (not only near the arcs), zone 1 and zone 2, levels <=3."""
import numpy as np, sys
from scipy.interpolate import CubicSpline
from cand2 import *
PARz={1:(0.765,0.893),2:(0.685,0.815)}
def run(i,lev=3,npt=1200):
    C=Cand(i,1); T=Tch[i]; rho=Tch[i]/Tch[i-1]; K={1:634.6,2:138.6}[i]; eps=0.47/K; zm,zL=PARz[i]
    IR=C.IR[i]        # lam -> theta,V for the integer i in units of zone i ; lam range [-0.05,0.89]
    # H_i on J_i^R: build theta grid by parametrising with b of zone i-1
    Tp=Tch[i-1]; left=C.leftf(i-1)
    def pt(z,T,left):
        b=1-2*z; a=np.ones_like(z)
        for _ in range(80):
            R,P=RPh(T,a,b); a=left(R-P)[0]
        R,P=RPh(T,a,b); return TMh(T,a,b),left(R-P)[1]/2-psih(T,a,b),R
    zz=np.linspace(zch[i-1]-0.006,zch[i-1]+0.006,400); th,V,R=pt(zz,Tp,left); th=th/rho; V=V/rho**5; lam=R/rho**4
    s=(th<=1+1.2*eps)&(th>=1-1.2*eps); o=np.argsort(th[s]); Vi=CubicSpline(th[s][o],V[s][o]); li=CubicSpline(th[s][o],lam[s][o])
    # left partner for the right integer: a solves lam_i(a)=g(a,b): invert li
    tg=np.linspace(1-1.15*eps,1+1.15*eps,2001); lt=li(tg); inv=lambda l:np.interp(l,lt,tg)
    def left2(l): t=inv(l); return t,Vi(t)
    zz=np.linspace(zm-0.01,zL+0.01,600); th2,V2,R2=pt(zz,T,left2); o=np.argsort(th2); Vr=CubicSpline(th2[o],V2[o])
    thm=float(np.interp(zm,zz,th2)); thL=float(np.interp(zL,zz,th2))
    J={0.0:(1-eps,1+eps),1.0:(thL,thm)}; F={0.0:Vi,1.0:Vr}; u=lambda t:dFh(T,t,0.0)
    N=2**lev
    for l in range(1,lev+1):
        for k in range(N>>l,N,2*(N>>l)):
            s=k/N; p,q=(k-(N>>l))/N,(k+(N>>l))/N; A,B=J[p],J[q]; Js=(float(TMh(T,A[0],B[0])),float(TMh(T,A[1],B[1])))
            g=np.linspace(Js[0],Js[1],npt); Vs=np.empty(npt)
            for m,t in enumerate(g):          # minimise V=(V_p(a)+V_q(b))/2-psi over theta_a, b determined by theta_M=t
                lo,hi=A
                for rep in range(5):
                    a=np.linspace(lo,hi,61); b=2*t-a
                    for _ in range(40): b=b-(TMh(T,a,b)-t)/0.5
                    ok=(b>=B[0]-1e-12)&(b<=B[1]+1e-12); v=np.where(ok,(F[p](a)+F[q](np.clip(b,*B)))/2-psih(T,a,b),np.inf); j=int(np.argmin(v)); d=a[1]-a[0]; lo=max(A[0],a[j]-d); hi=min(A[1],a[j]+d)
                Vs[m]=v[j]
            J[s]=Js; F[s]=CubicSpline(g,Vs)
    # slopes: dV/dtheta = w lh(lam) -> lam(theta)
    lamf={s:(lambda t,f=F[s]:-np.log1p(-f(t,1)/wf(T,t)*T**4)/T**4) for s in F}
    labs=sorted(F); 
    ms=[]
    for s in labs:
        t=np.linspace(J[s][0],J[s][1],400)[5:-5]; l=lamf[s](t); ms.append((np.diff(l)/np.diff(t)).min())
    print('zone',i,'min slope of lambda in theta (=curvature/T^3) per label',['%.3f'%x for x in ms])
    sc=[]
    for a in range(len(labs)):
        for b in range(a+1,len(labs)):
            s,t=labs[a],labs[b]; lo,hi=max(J[s][0],J[t][0]),min(J[s][1],J[t][1])
            if lo<hi: x=np.linspace(lo,hi,50)[1:-1]; sc.append(((s,t),float((lamf[t](x)-lamf[s](x)).min())))
    print('  single crossing: overlapping pairs',len(sc),'min lam_t-lam_s (must be >0):',min(sc,key=lambda z:z[1]) if sc else None)
    # strong inequality in H: with Hs=Phi-V: units; H/c in units phi T^5 is u/T^4 - V : compare  E = 2 H_sigma(M)-H_s(a)-H_t(b) = V_s(a)+V_t(b)-2V_sigma(M)-2psi  (a,b inside J); extension: a left of J_s: H_s(a)=H_s(J^-)
    rng=np.random.default_rng(0); mn=[]; cnt=0
    M=2*N
    for s in labs:
        for t in labs:
            sg=(s+t)/2
            if sg not in F or t<s: continue
            n=4000; ta=J[s][0]+(1.02-J[s][0])*rng.random(n)**2; tb=J[t][0]+(1.02-J[t][0])*rng.random(n)**2
            n2=n//2; ta[:n2]=J[s][0]+(J[s][1]-J[s][0])*rng.random(n2); tb[:n2]=J[t][0]+(J[t][1]-J[t][0])*rng.random(n2)
            a1=np.minimum(ta,J[s][1]); b1=np.minimum(tb,J[t][1]); tm=TMh(T,ta,tb); m1=np.minimum(tm,J[sg][1]); assert (tm>=J[sg][0]-1e-9).all(),(s,t,sg)
            m1=np.maximum(m1,J[sg][0])
            # H/c scaled = u(theta)/T^4 - V ; use differences of u relative to a common point
            H=lambda k,x:(u(x))/T**4-F[k](x)
            E=2*H(sg,m1)-H(s,a1)-H(t,b1); mn.append(((s,t),float(E.min()))); cnt+=n
    print('  strong inequality (5.4): %d random tests, min E (units phi T^5):'%cnt,sorted(mn,key=lambda z:z[1])[:4])
run(1); run(2)
