# Curated by Paata Ivanisvili
"""Program B (the lowest chord is a diameter).  Variables tau in [0,pi/2], delta in [0,pi/2-tau], k; tau1=tau-delta, tau2=tau+delta, s_i=sin tau_i, C=0.0838715.
A maximiser with tau>0 satisfies all of
 (c1) k >= 2C(1+cos tau+sin tau)   (c2) 3k <= 2-s_2
 (c3) Xi = sum a_i(2-s_i-3k) - |T'|(2k+2 sin tau cos delta) >= 0,  a_i=(pi/2+tau_i-k cos tau_i)/2, |T'|=cos tau(k cos delta+sin tau)
 (c4) Theta(mu) = cos^2 tau (2k+s_1+s_2) - (3/8) sum (k+s_i)_+ (1+k s_i) + mu[sum k cos tau_i/sqrt(1+2k s_i+k^2) - 2 sin tau] <= 0
      for some mu in [0,k^2/(4 pi C)]     (affine in mu, so it suffices to look at the two ends).
Branch and prune in ball arithmetic: every box violates one of (c1)-(c4)."""
import sys,time
from flint import arb,ctx
ctx.prec=64
C=arb("0.0838715"); PI=arb.pi()
def ball(a,b): a,b=arb(a),arb(b); return arb((a+b)/2,(b-a)/2)
def pos(x): return x.max(arb(0))
def excluded(t,d,k):
    if bool(t+d>PI/2): return "out"
    st,ct=t.sin(),t.cos()
    if bool(k<2*C*(1+ct+st)): return "c1"
    t1,t2=t-d,t+d; s=(t1.sin(),t2.sin()); c=(t1.cos(),t2.cos())
    if bool(3*k>2-s[1]): return "c2"
    a=[(PI/2+x-k*y)/2 for x,y in ((t1,c[0]),(t2,c[1]))]
    Xi=sum((a[i]*(2-s[i]-3*k) for i in (0,1)),arb(0))-ct*(k*d.cos()+st)*(2*k+2*st*d.cos())
    if bool(Xi<0): return "c3"
    T0=ct*ct*(2*k+2*st*d.cos())-sum((pos(k+x)*(1+k*x) for x in s),arb(0))*3/8
    if not bool(T0>0): return None
    br=sum((k*c[i]/(1+2*k*s[i]+k*k).sqrt() for i in (0,1)),arb(0))-2*st
    if bool(T0+k*k/(4*PI*C)*br>0): return "c4"
    return None
if __name__=="__main__":
    t0=time.time(); st=[((0.0,1.5708),(0.0,1.5708),(0.0,0.6667))]; n=0; cnt={}
    while st:
        b=st.pop(); n+=1; r=excluded(*[ball(*x) for x in b])
        if r: cnt[r]=cnt.get(r,0)+1; continue
        w=[x[1]-x[0] for x in b]; j=w.index(max(w))
        if w[j]<1e-4: print("FAILED at",b); break
        lo,hi=b[j]; m=(lo+hi)/2; st+=[b[:j]+((lo,m),)+b[j+1:],b[:j]+((m,hi),)+b[j+1:]]
    else: print("no box satisfies (c1)-(c4): PROVED")
    print("boxes",n,cnt,"time %.1f s"%(time.time()-t0))
