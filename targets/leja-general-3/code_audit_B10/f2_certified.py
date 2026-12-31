# Curated by Paata Ivanisvili
# Own certification of (F2) of constructor_B10 for 2 <= s <= 60, 0 <= x <= 1/2:  r_s''(x) e^{s x}/s^2 >= 0.3.   Ball arithmetic (arb), adaptive boxes.
# R from its power series 2 sum zeta(2k+1) x^{2k} (tail bounded), Q_s from the exponential series (tail bounded); monotone enclosures at corners.
import sys, time
from flint import arb, fmpq, ctx
ctx.prec=80
KZ=70; Z=[arb(2*k+1).zeta() for k in range(1,KZ+1)]                       # zeta(3), zeta(5), ...
def Rs(x):                                                                # upper/lower safe balls for R, R', R'' at a point 0<=x<=1/2
    X=arb(x); X2=X*X; r=arb(0);r1=arb(0);r2=arb(0); p=arb(1)               # p=x^{2k-2}
    for k in range(1,KZ+1): t=2*Z[k-1]*p; r2+=t*(2*k*(2*k-1)); r1+=t*X*(2*k); r+=t*X2; p=p*X2
    tail=arb(0,1)*(8*KZ*KZ*arb(4)**(-KZ+2)); return r+tail,r1+tail,r2+tail # tail of all three series <= sum_{k>K} 2*1.21*4k^2*4^{-(k-1)}
def Qs(s,x):
    S=arb(s);X=arb(x);q=[arb(0)]*3; I=int(60/float(s))+3
    for i in range(1,I+1):
        for sg in (1,-1): b=i+sg*X; e=(-S*b).exp()/b; q[0]+=e; q[1]+=-sg*(S+1/b)*e; q[2]+=(S*S+2*S/b+2/(b*b))*e
    T=2*(-S*(arb(I)+arb(1)/2)).exp()/(arb(I)+arb(1)/2)/(1-(-S).exp()); T=T*(S*S+4*S+8); return [v+arb(0,1)*T for v in q]
def cc(s): return -(1-(-arb(s)).exp()).log()
lo=lambda v: v.lower(); hi=lambda v: v.upper(); cacheR={}
def Rc(x):
    if x not in cacheR: cacheR[x]=Rs(x)
    return cacheR[x]
def bound(s0,s1,x0,x1):
    S0,S1,X0,X1=map(arb,(s0,s1,x0,x1)); q1h=Qs(s0,x1); q0l=Qs(s1,x0); r0,r1=Rc(x0),Rc(x1); ch,cl=hi(cc(s0)),lo(cc(s1))
    Eh=hi((-S0*X0).exp()); El=lo((-S1*X1).exp()); nh=hi(Eh+X1*hi(q1h[0])); nl=lo(El+X0*max(lo(q0l[0]),arb(0)))
    a=lo(S0*(-S0*X1).exp()); b=lo(S1*(-S1*X1).exp()); m1=lo((a if a<b else b)-hi(q1h[0])-X1*hi(q1h[1]))              # lower bound of -n'
    a=lo(S0*S0*(-S0*X1).exp()); b=lo(S1*S1*(-S1*X1).exp()); n2=lo((a if a<b else b)+2*max(lo(q0l[1]),arb(0))+X0*max(lo(q0l[2]),arb(0)))
    dl=lo(1+2*cl*X0+X0*lo(r0[0])); dh=hi(1+2*ch*X1+X1*hi(r1[0])); d1l=lo(2*cl+lo(r0[0])+X0*lo(r0[1])); d1h=hi(2*ch+hi(r1[0])+X1*hi(r1[1])); d2h=hi(2*hi(r1[1])+X1*hi(r1[2]))
    mid=2*m1*(d1l*dl if m1>0 else d1h*dh); N=lo(n2*dl*dl+mid-nh*d2h*dh+2*nl*d1l*d1l)
    if not N>0: return None
    return lo(N/dh**3*(S0*X0).exp()/(S1*S1))
def run(sa,sb):
    t=time.time(); st=[]; s=fmpq(sa)
    while s<sb: s1=min(s*fmpq(102,100),fmpq(sb)); st+=[(s,s1,fmpq(i,40),fmpq(i+1,40)) for i in range(20)]; s=s1
    n=0; worst=None; deep=0
    while st:
        s0,s1,x0,x1=st.pop(); v=bound(s0,s1,x0,x1); n+=1
        if v is not None and v>arb(3)/10:
            if worst is None or v<worst[0]: worst=(v,float(s0),float(x0))
            continue
        ds=float(s1/s0-1)*2.0; dx=float((x1-x0)*s0)
        if ds<1e-7 or float(x1-x0)<1e-9: print("FAILED at",float(s0),float(x0)); return False
        if dx>ds: xm=(x0+x1)/2; st+=[(s0,s1,x0,xm),(s0,s1,xm,x1)]
        else: sm=(s0+s1)/2; st+=[(s0,sm,x0,x1),(sm,s1,x0,x1)]
    print("s in [%g,%g]: CERTIFIED r'' e^{sx}/s^2 > 0.3; boxes evaluated %d, smallest accepted bound %s near (s,x)=(%.3f,%.4f), %.0f s"%(sa,sb,n,worst[0].str(6,radius=False),worst[1],worst[2],time.time()-t),flush=True); return True
if __name__=="__main__":
    a,b=int(sys.argv[1]),int(sys.argv[2]); run(a,b)
