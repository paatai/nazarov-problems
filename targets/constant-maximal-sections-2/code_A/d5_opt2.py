# Curated by Paata Ivanisvili
# weight omega(s) = 1 + s^-2 - nu P_2(s) - nu4 P_4(s) ; right side from the test function f = const - nu1 P_2(cos 3psi) - ...
import numpy as np, sys, d5_simple as S
npsi=S.npsi; psi=S.psi; ph=S.ph; wpsi=np.pi/npsi*np.pi/3*np.sin(ph)/2; b=S.b; eps=S.eps; s=S.s; ws=S.ws; xs=S.xs
Ts=np.array([0.02,0.05,0.1,0.2,0.3,0.45,0.6,0.8,1.0,1.3,1.7])
def P0(k):
    v=1.0
    for a in range(k//2): v*=-(0.5+a)/(2+a)
    return v
def chat(k): return 2*P0(k)/(4-k*(k+3))
c0=chat(0)
P2=lambda x:(3*x*x-1)/2; P4=lambda x:(35*x**4-30*x*x+3)/8
def rhs(T,nu,nu4):
    d=np.arctan(T); ex=(1-np.cos(d))*np.ones(npsi)
    for v,P,k in ((nu,P2,6),(nu4,P4,12)):
        q=lambda p:P(np.cos(3*p)); dq=(q(psi+1e-5)-q(psi-1e-5))/2e-5; ex=ex-v*chat(k)/c0*(q(psi+d)-q(psi)*np.cos(d)-dq*np.sin(d))
    return b/np.cos(d)*ex
def ratio(be,nu,nu4,parts=False):
    f=(2*b-be)*wpsi; hs=np.cumsum(f)-f/2; R=np.full((len(Ts),npsi),np.nan); om=1+s**-2-nu*P2(s)-nu4*P4(s); R9=np.zeros_like(R)
    for a,T in enumerate(Ts):
        L=np.zeros(npsi); L9=np.zeros(npsi)
        for k in range(len(s)):
            sg=xs*np.sin(eps[k]); q=ws[k]*max(om[k],0)*(T*(S.DD[k]-2*hs[:,None]*sg**2)-be[:,None]*sg**2+b[:,None]*sg**4).max(1); L+=q; L9+=q*(s[k]>0.9)
        ok=(np.arctan(T)<=np.pi/3-psi+0.01); r=rhs(T,nu,nu4); R[a]=np.where(ok,L/r,np.nan); R9[a]=np.where(ok,L9/r,np.nan)
    return (R,R9) if parts else R
if __name__=="__main__":
    np.set_printoptions(precision=3,suppress=True,linewidth=230)
    for nu,nu4 in ((0,0),(1,0),(1.5,0),(2,0),(2.5,0),(1.5,0.5),(2,0.5),(2,-0.5)):
        be=0.15+(0.25-0.15*np.pi/3)*1.5*S.S3
        for it in range(16):
            R=ratio(be,nu,nu4); m=np.fmax.reduce(R,0); m=np.where(np.isnan(m),0,m); m=np.maximum(m,m[::-1]); m=np.maximum(m,0.05); mm=m.max(); neg=np.nanmin(R)
            be=be*m**0.5; be=np.maximum(be,0.02); be*=0.25/np.sum(wpsi*be)
        R,R9=ratio(be,nu,nu4,True); print("nu",nu,nu4,"max ratio",round(mm,4),"min",round(neg,3),"max part s>0.9:",round(np.nanmax(R9),4),"omega(1)",2-nu-nu4); print("   beta",be[1:npsi//2:2],flush=True)
