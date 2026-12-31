# Curated by Paata Ivanisvili
# Own rigorous check of (6.4)=(four) with H'=underline H itself, by natural interval extension (balls that contain the box),
# no corner evaluation and no monotonicity except for x -> sqrt(x)/atan(sqrt x), which is increasing.
import sys,time
from flint import arb,ctx
ctx.prec=64
PI=arb.pi()
def iv(a,b): a,b=arb(a),arb(b); return (a+b)/2+((b-a)/2)*arb(0,1)
def lo(x): return x.lower() if hasattr(x,'lower') else x.mid()-x.rad()
def hi(x): return x.upper() if hasattr(x,'upper') else x.mid()+x.rad()
def Apt(x): return arb(1) if x<=0 else x.sqrt()/x.sqrt().atan()          # x=rho^2
def A(x0,x1): return Apt(x0).union(Apt(x1)) if hasattr(arb,'union') else None
def nn(x):                                                               # x>=0 known: cut the negative part
    l=lo(x); return x if l>=0 else iv(0,hi(x))
def SQ(x):                                                               # square root of a ball that is known to be >=0
    h_=hi(x).sqrt(); l=lo(x)
    return iv(0,hi(h_)) if not l>0 else l.sqrt().union(h_)
def aa(D): D=arb(D); return 2*(D*(1+D)).sqrt()/(1+2*D)
def beta(q0,q1):
    lo_=arb(1)-arb(q1) if q1<=.1 else (arb(1)-arb(q1)/2 if q0>.1 else min_(arb(9)/10,arb(1)-arb(q1)/2))
    up_=arb(1)-arb(q0) if q1<.1 else arb(1)-arb(q0)/2
    return lo_.union(up_)
def min_(a,b): return a.min(b)
def max_(a,b): return a.max(b)
SCALE=arb(1)      # control: n' is multiplied by SCALE
def boxA(k0,k1,t0,t1,D):
    k,t=iv(k0,k1),iv(t0,t1); q=k*t; a=aa(D); l=1+2*arb(D)
    x=nn(k*(1+t)/(1+k)); x0=max(lo(x),arb(0)) if lo(x)>0 else arb(0); rho=SQ(x)
    h=PI/4*beta(k0*t0*(1-1e-12),k1*t1*(1+1e-12))*A(x0,hi(x)); N=SCALE*(1+2*k)*(1+t).sqrt()/(4*(1+k))
    g=h-l*N
    if not lo(g)>0: return False
    m=(1+k)*max_(h-rho,arb(0))/(1-q)
    if t0>0: m=min_(m,rho/t)
    if not (lo(2*a*h-m)>=0 and lo(4*a*g-m)>=0): return False
    # second and third inequality divided by k: Z2/k=max(H'/k,(1+t)/(1+k)), rho/q*k=rho/t
    z=(1+t)/(1+k)
    if not lo(2*a*z-1)>=0: return False
    if lo(4*a*z*g/h-1)>=0: return True            # Z2-ln' >= Z2(1-ln'/H')
    if k0<=0: return False
    tr=t/rho                                      # = (1/k)*(q/rho)
    return lo(4*a*max_(z-l*N*tr,tr*g)-1)>=0
S=[0.]+[1000.**(-1.+j/170.)*.4 for j in range(171)]+[.4+.6*j/90 for j in range(1,91)]
def nhat(q,t,k,t1):
    n1=(1+2*k)*t.sqrt()/(4*(1+k).sqrt()); Lam=2*(2*t+1).sqrt().asinh(); Us=(1-q+k).sqrt(); best=arb(0); s_min=lo(1/(2*t+1))
    for s0,s1 in zip(S[:-1],S[1:]):
        if arb(s1)<s_min: continue
        s=iv(s0,s1); u=SQ((1-q*(1-s)+k/2*(1+s))*(1+1/(2*t))*(1-s))
        ac=(1/arb(s1)).acosh() if s1<1 else arb(0)
        best=max_(best,hi(u-Us*ac/Lam))
    return SCALE*min_(hi(n1),best)
def boxB(q0,q1,t0,t1,D):
    q,t=iv(q0,q1),iv(t0,t1); q=nn(q); k=nn(q/t); a=aa(D); l=1+2*arb(D)
    x=nn((q+k)/(1+k)); x0=lo(x) if lo(x)>0 else arb(0)
    h=PI/4*beta(q0,q1)*((t+q)/(t+1)).sqrt()*A(x0,hi(x)); n=nhat(q,t,k,t1); g=h-l*n
    if not lo(g)>=0: return False
    sq=SQ(q); m1=sq/t                          # k/sqrt q
    if lo(2*a*h-m1)>=0 and lo(4*a*g-m1)>=0: return True
    if q0<=0: return False
    H=h*sq; m=min_(k,(1+k)*max_(H-q,arb(0))/(1-q)); Z2=max_(H,x)
    return lo(2*a*Z2-k)>=0 and lo(4*a*(Z2-l*n*sq)-k)>=0 and lo(2*a*H-m)>=0 and lo(4*a*(H-l*n*sq)-m)>=0
def rec(box,x0,x1,t0,t1,D,cnt,d=0,geo=False):
    cnt[0]+=1
    if box(x0,x1,t0,t1,D): return True
    if d>30 or cnt[0]>400000: print('fail',box.__name__,x0,x1,t0,t1,D,cnt[0]); return False
    rt=(t1-t0)/t1 if geo else (t1-t0)
    if x1-x0>=.5*rt: m=(x0+x1)/2; return rec(box,x0,m,t0,t1,D,cnt,d+1,geo) and rec(box,m,x1,t0,t1,D,cnt,d+1,geo)
    m=(t0+t1)/2; return rec(box,x0,x1,t0,m,D,cnt,d+1,geo) and rec(box,x0,x1,m,t1,D,cnt,d+1,geo)
def allof():
    ok=True
    for box,t0,t1,D in ((boxA,0.,.5,'0.36'),(boxA,.5,1.,'0.2'),(boxB,1.,3.,'0.12'),(boxB,3.,30.,'0.1'),(boxB,30.,1000.,'0.03')):
        c=[0]; t=time.time(); r=rec(box,0.,.5,t0,t1,D,c,0,box is boxB); ok=ok and r
        print(box.__name__,(t0,t1),D,r,'boxes',c[0],'sec',round(time.time()-t,1),flush=True)
    return ok
if __name__=="__main__":
    sys.setrecursionlimit(10000)
    print('n\' as in the paper:',allof())
    for sc in sys.argv[1:]:
        SCALE=arb(sc); print('control, n\' times',sc,':',allof())
