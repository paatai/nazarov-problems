# Curated by Paata Ivanisvili
# check of Theorem 11 on true extremal functions: S = q intervals, Sigma = union of intervals: ghost length vs b|Sigma|/h, exponent vs pi b(1+b'/h)|Sigma|
import mpmath as mp, numpy as np, sys, time
from chk10 import gl
mp.mp.dps=50
def run(S,Sg):
    S=[(mp.mpf(a),mp.mpf(b)) for a,b in S];Sg=[(mp.mpf(a),mp.mpf(b)) for a,b in Sg]; W=sum(b-a for a,b in Sg); R=float(max(abs(Sg[0][0]),abs(Sg[-1][1])))
    x=[];w=[];own=[]
    for i,(a,b) in enumerate(S):
        n=int(12+3.4*float(b-a)*2*R); X,WW=gl(n); x+=[a+(b-a)*(t+1)/2 for t in X]; w+=[(b-a)*t/2 for t in WW]; own+=[i]*n
    n=len(x); s=[mp.sqrt(t) for t in w]; A=mp.matrix(n,n)
    def k(d): return mp.mpc(W) if d==0 else sum((mp.expjpi(2*b*d)-mp.expjpi(2*a*d))/(2j*mp.pi*d) for a,b in Sg)
    for i in range(n):
        for j in range(i+1): v=k(x[i]-x[j])*s[i]*s[j]; A[i,j]=v; A[j,i]=mp.conj(v)
    Mi=mp.inverse(mp.eye(n)-A); v=mp.matrix([mp.mpc(1+.1*i) for i in range(n)])
    for _ in range(14): v=Mi*v; nn=mp.sqrt(sum(abs(t)**2 for t in v)); v=v/nn
    dl=1/nn; E=float(-mp.log(dl)); f=[v[i]/s[i]/mp.sqrt(dl) for i in range(n)]
    L=float(sum(b-a for a,b in S)); W=float(W); l=sorted([float(b-a) for a,b in S]); h=min(float(S[i+1][0]-S[i][1]) for i in range(len(S)-1)); b1,b2=l[-1],l[-2]
    xs=np.arange(-3*R-2,3*R+2,.1); F=np.zeros((len(S),len(xs)))
    for it,t in enumerate(xs):
        c=[mp.mpc(0)]*len(S)
        for i in range(n): c[own[i]]+=w[i]*f[i]*mp.expjpi(-2*x[i]*mp.mpf(float(t)))
        F[:,it]=[float(mp.log(abs(z)+mp.mpf(10)**-30)) for z in c]
    ins=np.array([any(float(a)<=t<=float(b) for a,b in Sg) for t in xs]); G=F.max(0)
    print('T=%.2f E=%.3f E/(pi|S||Sigma|)=%.3f  E/(pi b(1+b2/h)W)=%.3f | ghost length (level e^1, e^2): %.1f %.1f  bound bW/h=%.1f'%(L*W,E,E/np.pi/L/W,E/(np.pi*b1*(1+b2/h)*W),.1*((~ins)&(G>1)).sum(),.1*((~ins)&(G>2)).sum(),b1*W/h),flush=True)
if __name__=="__main__":
    run([(0,.5),(.8,1.4),(1.7,2.2)],[(-4,4)])
    run([(0,.5),(.6,1.1),(1.2,1.7)],[(-4,4)])
    run([(0,.5),(.6,1.1),(1.2,1.7)],[(-4.5,-1),(1,4.5)])
    run([(0,.4),(.45,.9),(.95,1.4)],[(-5,-2.2),(-1.8,1.8),(2.2,5)])
