# Curated by Paata Ivanisvili
# Audit: search for non-elliptic solutions by least squares from random starts (evidence only; polygons with N vertices).
#   mode "buoy"    : B_delta(K) = lambda K, K without symmetry, centre of homothety 0; h_0 = 1, h_2 = 0, unknowns: Fourier coefficients k = 1,3,...,7 and D.
#   mode "flot"    : t_delta = lambda h for K without symmetry. Positive control: non-elliptic solutions exist (ANRSY, Theorem 1.2); see also mode "flot5" with k = 5,10,15,20.
#   mode "flotsym" : t_delta = lambda h for K = -K, k = 4,6,8,10.
# The size of the vector of the coefficients with k >= 3 is prescribed (random in [0.01,0.06], times 1/2 for "flot"), so the disc is excluded.
# A residual 0 is then a non-elliptic solution of the (discretized) problem.
# Usage: python3 search_solutions.py mode seed starts
import sys, numpy as np
from scipy.optimize import least_squares
mode=sys.argv[1]; seed=int(sys.argv[2]); starts=int(sys.argv[3]); rng=np.random.default_rng(seed)
N=120; ph=np.arange(N)*2*np.pi/N; E=np.c_[np.cos(ph),np.sin(ph)]; Ep=np.c_[-np.sin(ph),np.cos(ph)]
ks={'buoy':[1,3,4,5,6,7],'flot':[1,3,4,5,6,7],'flotsym':[4,6,8,10],'flot5':[5,10,15,20]}[mode]
Drange={'buoy':(0.2,0.8),'flot':(0.38,0.43),'flotsym':(0.1,0.45),'flot5':(0.38,0.43)}[mode]
C=np.array([np.cos(k*ph) for k in ks]); S=np.array([np.sin(k*ph) for k in ks]); kk=np.array(ks)[:,None]; m=len(ks)
def geom(z):
    a,b=z[:m,None],z[m:2*m,None]
    h=1+(a*C+b*S).sum(0); hp=(kk*(-a*S+b*C)).sum(0); R=1+((1-kk**2)*(a*C+b*S)).sum(0)
    return h,h[:,None]*E+hp[:,None]*Ep,R
def caps(X,D):
    W=E@X.T; V=Ep@X.T; dw0=np.roll(W,-1,1)-W; dv=np.roll(V,-1,1)-V; dws=np.where(dw0==0,1,dw0)
    A=0.5*np.sum(X[:,0]*np.roll(X[:,1],-1)-np.roll(X[:,0],-1)*X[:,1])
    lo=W.min(1); hi=W.max(1)
    def am(t):   # Green's formula in the coordinates (w-t, v) for the cap {w > t}: area, moment of w-t, length of the chord
        p=W-t[:,None]; q=p+dw0; up=(p<0)&(q>=0); dn=(p>=0)&(q<0); full=(p>=0)&(q>=0)
        s=-p/dws; s0=np.where(up,s,0.0); s1=np.where(dn,s,np.where(up|full,1.0,0.0)); L=np.where(up|dn|full,s1-s0,0.0)
        P=p+s0*dw0; Q=p+s1*dw0; f=dv*L
        area=(f*(P+Q)/2).sum(1); mom=(f*(P*P+P*Q+Q*Q)/6).sum(1)
        ln=(np.where(dn,V+s*dv,0)-np.where(up,V+s*dv,0)).sum(1); return area,mom,ln
    t=(lo+hi)/2
    for it in range(40):
        ar,mo,ln=am(t); big=ar>D*A; lo=np.where(big,t,lo); hi=np.where(big,hi,t)
        if np.abs(ar-D*A).max()<1e-14: break
        tn=t+(ar-D*A)/np.maximum(ln,1e-9); t=np.where((tn>lo)&(tn<hi),tn,(lo+hi)/2)
    ar,mo,ln=am(t); return t,mo/ar+t
sel=np.r_[np.array(ks),np.array(ks)]>=3
def res(z,amp):
    D=z[-1]; h,X,R=geom(z); pen=5*np.minimum(R-0.02,0); penD=20*max(0,Drange[0]-D,D-Drange[1]); D=min(max(D,Drange[0]),Drange[1])
    t,g=caps(X,D); f=g if mode=='buoy' else t
    lam=(f@h)/(h@h); return np.r_[(f-lam*h)*np.sqrt(2/N)*4,pen,penD,10*(np.linalg.norm(z[:-1][sel])-amp)]
if __name__=='__main__':
    best=1e9; nsol=0
    for s in range(starts):
        amp=rng.uniform(0.01,0.06)*(0.5 if mode in ('flot','flot5') else 1)
        while True:
            z0=np.r_[rng.normal(size=2*m)/np.r_[np.array(ks),np.array(ks)]**rng.uniform(0,2),rng.uniform(*Drange)]
            z0[:-1]*=amp/np.linalg.norm(z0[:-1][sel])
            if geom(z0)[2].min()>0.03 and geom(z0)[0].min()>0.1: break
        r=least_squares(res,z0,args=(amp,),xtol=1e-13,ftol=1e-13,gtol=1e-14,max_nfev=80)
        c=r.x[:-1]; R=geom(r.x)[2].min(); val=np.sqrt((r.fun**2).sum()); w=np.hypot(c[:m],c[m:])
        best=min(best,val/amp); nsol+=val<1e-9
        print('%-7s size %.3f, D: %.3f -> %.4f, residual %.1e, |coef| for k=%s: %s, min R %.2f %s'%(mode,amp,z0[-1],r.x[-1],val,ks,np.array2string(w,precision=3,suppress_small=True),R,'NON-ELLIPTIC SOLUTION' if val<1e-9 else ''),flush=True)
    print(mode,'starts',starts,' non-elliptic solutions',nsol,' smallest residual/size %.2e'%best)
