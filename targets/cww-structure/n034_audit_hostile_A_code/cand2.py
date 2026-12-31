# Curated by Paata Ivanisvili
"""Audit: own floating point construction of the candidate (dual parametrisation), double precision, scaled variables."""
import numpy as np
from scipy.special import erfc
from scipy.optimize import brentq
from cand import RPh,TMh,psih,dFh,wf,Cheb,S3
Tch=[0.7320508075688772935,0.3245442906827847707,0.09866148121768861206,0.02258345200794477082,0.004669334433527119626,0.0009422554584224406398]
zch=[1.1227705739155690189,0.9116810632916081831,0.8289530321685150581,0.8059081814951828921,0.8007952115853423644,0.7997458431777172032]
Vst=[0.190178666009857024,0.128879948622509699,0.0946247860932639112,0.0847341510138662490,0.0825371950023398331,0.0820864208145568817]
c=1.286112477438938997772; ph3=np.exp(-1.5)
Phi=lambda x: np.sqrt(np.pi/2)*erfc(x/np.sqrt(2)); PhiS=Phi(S3)
DEG=26
class Cand:
    verbose=False
    def __init__(s,imax=3,n=6):
        s.IR={0:None}; s.IL={}; s.n=n; s.zones={}
        for i in range(imax):
            T=Tch[i]; rho=Tch[i+1]/T
            left=s.leftf(i)
            # right integer i+1 : functions of lam in units T_i ; window for use as right partner and (second window) for use as left function of zone i+1
            def solve(l,z0,T=T,left=left,i=i):
                l=np.asarray(l,float); zl=np.full_like(l,[1.0,0.763,0.683,0.663][min(i,3)]); zh=np.full_like(l,zch[i]+0.02)
                def aof(b):
                    a=np.ones_like(b)
                    for it in range(60):
                        R,P=RPh(T,a,b); a2=left(R-P)[0]; m=np.max(np.abs(a2-a)); a=a2
                        if m<2e-16: break
                    return a
                for it in range(40):
                    zm=(zl+zh)/2; b=1-2*zm; R,P=RPh(T,aof(b),b); up=R>l; zl=np.where(up,zm,zl); zh=np.where(up,zh,zm)
                b=1-(zl+zh)
                for it in range(4):
                    a=aof(b); R,P=RPh(T,a,b); e=1e-5; dR=(RPh(T,aof(b+e),b+e)[0]-RPh(T,aof(b-e),b-e)[0])/(2*e); b=b+(l-R)/dR
                a=aof(b); R,P=RPh(T,a,b); return TMh(T,a,b),left(R-P)[1]/2-psih(T,a,b)
            lo,hi=[(0.030,0.20),(0.012,0.155),(0.006,0.108),(0.005,0.097)][min(i,3)]
            zz=[1.09,0.83,0.75,0.72][min(i,3)]
            s.IL[i+1]=Cheb(lo,hi,lambda l:solve(l,zz),44)
            r4=rho**4; s.IR[i+1]=Cheb(0.02,0.62,lambda l:(lambda th,V:(th/rho,V/rho**5))(*solve(l*r4,zch[i])),30)
            ls=RPh(T,1.0,1-2*zch[i])[0]/r4; s.IR[i+1].c[1]=s.IR[i+1].c[1].copy(); s.IR[i+1].c[1][0]+=Vst[i+1]-float(s.IR[i+1](ls,1))      # the recursion for V is unstable (factor 1/(2 rho^5)); normalise V(a_{i+1})=V*_{i+1}
            s.zone(i)
    def leftf(s,i):
        if i==0: return lambda l:(np.ones_like(np.asarray(l,float)),np.full_like(np.asarray(l,float),Vst[0]))
        C=s.IR[i]; return lambda l:(C(l,0),C(l,1))
    def zone(s,i):
        T=Tch[i]; n=s.n; N=2**n; L=s.leftf(i); Rr=s.IL[i+1]; f={0:L,N:(lambda l,Rr=Rr:(Rr(l,0),Rr(l,1)))}
        lh=lambda l:-np.expm1(-l*T**4)/T**4
        W=lambda k,l:f[k](l)[1]-lh(l)*dFh(T,f[k](l)[0],0.0)
        mid0=[0.1587,0.1338,0.1160,0.1113][min(i,3)]; himax=[0.199,0.154,0.1075,0.0965][min(i,3)]
        def cross(k,m,lo,hi):
            wl,wh=float(W(k,lo)-W(m,lo)),float(W(k,hi)-W(m,hi))
            if wl*wh>0:
                print('no sign change zone',i,'labels',k,m,'lam',lo,hi,wl,wh); print([ (l,float(f[k](l)[0]),float(f[k](l)[1]),float(f[m](l)[0]),float(f[m](l)[1]),float(W(k,l)-W(m,l))) for l in np.linspace(lo,hi,7)])
            return brentq(lambda l:float(W(k,l)-W(m,l)),lo,hi,xtol=1e-17,rtol=1e-15,maxiter=300)
        br={(0,N):mid0}; s.tails=0
        for lev in range(1,n+1):
            st=N>>lev
            for k in range(st,N,2*st):
                A,B=f[k-st],f[k+st]; l0=br[(k-st,k+st)]; a0=float(A(l0)[0]); b0=float(B(min(l0,himax))[0]); R,P=RPh(T,a0,b0); g=float(R-P)
                if s.verbose: print('zone',i,'k',k,'l0',l0,'a0',a0,'b0',b0,'g',g,flush=True)
                def F(l,A=A,B=B):
                    l=np.asarray(l,float); a=np.full_like(l,a0); b=np.full_like(l,b0)
                    for it in range(200):
                        R,P=RPh(T,a,b); a2=A(l-P)[0]; b2=B(l-R)[0]; m=np.max(np.abs(a2-a))+np.max(np.abs(b2-b)); a,b=a2,b2
                        if m<2e-15: break
                    R,P=RPh(T,a,b); return TMh(T,a,b),(A(l-P)[1]+B(l-R)[1])/2-psih(T,a,b)
                C=Cheb(l0-0.36*g,l0+(0.36 if lev>1 or i<2 else 0.32)*g,F,DEG); s.tails=max(s.tails,max(C.tail)); f[k]=(lambda l,C=C:(C(l,0),C(l,1)))
                br[(k-st,k)]=cross(k-st,k,l0-0.355*g,l0+0.355*g); br[(k,k+st)]=cross(k,k+st,l0-0.355*g,min(l0+0.355*g,himax) if k+st==N else l0+0.355*g)
        bb=[br[(k,k+1)] for k in range(N)]
        th=[(float(f[k](bb[k])[0]),float(f[k+1](bb[k])[0]),float(f[k](bb[k])[1]),float(f[k+1](bb[k])[1])) for k in range(N)]
        s.zones[i]=dict(T=T,f=f,br=np.array(bb),th=np.array(th),N=N)
    def V(s,i,t):
        """V at theta=t in [theta(q_{i+1}),theta(r_i)] in units of zone i (t scalar)"""
        z=s.zones[i]; th=z['th']; T=z['T']; N=z['N']
        for k in range(N):
            tr,tq,vr,vq=th[k]         # right end of arc k (theta larger), left end of arc k+1
            if t>=tr:                  # in arc k
                if k==0: raise ValueError('left of r_i')
                A=z['f'][k]; lo,hi=z['br'][k],z['br'][k-1]; l=brentq(lambda l:float(A(l)[0])-t,lo-1e-9,hi+1e-9,xtol=1e-16); return float(A(l)[1]),k
            if t>tq: u=(dFh(T,t,tq))/(dFh(T,tr,tq)); return vq+(vr-vq)*u,(k,k+1)
        return None,N
    def B(s,x):
        if x>=S3: return c*Phi(x),'g'
        if x<=1: raise ValueError
        for i in sorted(s.zones):
            z=s.zones[i]; T=z['T']; t=(S3-x)/T; rR=S3-T*z['th'][0][0]; qR=S3-T*z['th'][-1][1]
            if rR<=x<qR or (i==0 and x<qR):
                if i==0 and x==1.0: return 0.5,0
                v,k=s.V(i,t); return c*(Phi(x)-ph3*T**5*v),(i,k)
            if i+1 in s.zones: rn=S3-Tch[i+1]*s.zones[i+1]['th'][0][0]
            else: rn=S3-Tch[i+1]*0.9999
            if qR<=x<rn:           # arc I_{i+1}: solve in b
                return s.arcint(i,x),(i,'int')
        return None
    def arcint(s,i,x):
        T=Tch[i]; L=s.leftf(i); t=(S3-x)/T
        def ab(b):
            a=1.0
            for it in range(100):
                R,P=RPh(T,a,b); a2=float(L(np.array(R-P))[0]); 
                if abs(a2-a)<1e-15: break
                a=a2
            return a
        f=lambda b:float(TMh(T,ab(b),b))-t
        b=brentq(f,1-2*(zch[i]+0.01),1-2*(zch[i]-0.12),xtol=1e-15); a=ab(b); R,P=RPh(T,a,b); v=float(L(np.array(R-P))[1])/2-float(psih(T,a,b)); return c*(Phi(x)-ph3*T**5*v)
if __name__=="__main__":
    import time; t0=time.time(); C=Cand(3,5); print('built',time.time()-t0)
    for i in C.zones:
        z=C.zones[i]; N=z['N']; T=z['T']
        for k in range(0,N+1,N//4):
            q=S3-T*z['th'][k-1][1] if k>0 else None; r=S3-T*z['th'][k][0] if k<N else None
            print('zone',i,'label',i+k/N,'q=',q,'r=',r,'lam(q)=',z['br'][k-1]*T**4 if k>0 else None,'lam(r)=',z['br'][k]*T**4 if k<N else None)
    for x in (1.05,1.1,1.2,1.3,1.4,1.5,1.6,1.7): print(x,C.B(x))
