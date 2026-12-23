# Independent rigorous check (ball arithmetic, library Arb) of the three elementary facts used in Lemma 3.1 and (1.4) of constructor_A2.md.
# Differences to the constructor's script: closed form of Phi instead of quadrature, monotonicity in the parameters, convexity of the left side of (3.2),
# mean value form in both variables for (3.3), other library.
from flint import arb, ctx, fmpq
import sys
ctx.prec=100
Q=lambda a,b=1: arb(fmpq(a,b))
def box(a,b):                                       # ball that contains [a,b], a,b exact rationals (fmpq)
    a,b=fmpq(a),fmpq(b); return arb(fmpq(a+b,2) if False else (a+b)/2, (b-a)/2+fmpq(1,2**90))
PI=arb.pi(); M0=(PI**2/4-1).sqrt(); MU=Q(56,100); S2=arb(2).sqrt()
asin=lambda x: (x/(1-x*x).sqrt()).atan()
# ---------------------------------------------------------------- (V1)
ell=(M0**2-MU**2).sqrt(); cs=(ell-1)/MU
assert 2+2*MU*(1+cs**2).sqrt()<PI
def half(c):
    s1=(-c+(c*c+(1+c*c)*(M0**2-1)).sqrt())/(1+c*c)
    return (1+c*c).sqrt()*(s1+MU)+M0*(asin(MU/M0)-asin(s1/M0))+ell+1-MU*c
n=0; st=[(fmpq(13,100),fmpq(3))]; assert Q(13,100)<cs; top=None
while st:
    a,b=st.pop(); v=half(box(a,b)); n+=1
    if v<PI: top=v if top is None or float(v.upper())>float(top.upper()) else top; continue
    assert b-a>fmpq(1,10**7); m=(a+b)/2; st+=[(a,m),(m,b)]
w=1/arb(10).sqrt(); strip=2*(M0**2-w*w).sqrt()+2*M0*asin(w/M0); assert strip<PI
print("(V1) own: half perimeter < pi for 0.13<=c<=3 (%d intervals, largest upper bound %s), c<=c_s: %s, c>=3: %s, pi = %s"%(n,top.upper().str(8),(2+2*MU*(1+cs**2).sqrt()).str(8),strip.str(8),PI.str(8)))
# the vertex (1-0.56c,-0.56) and the lower intersection point of the line a-cs=1 with the circle, for c<=3
for i in range(287):
    c=box(fmpq(13+i,100),fmpq(14+i,100)); s2=(-c-(c*c+(1+c*c)*(M0**2-1)).sqrt())/(1+c*c); assert s2<-MU and 1-MU*c>-ell and -1+MU*c<ell
# ---------------------------------------------------------------- Phi in closed form
def Psi(t): return 2*t-S2*((S2+t)/(S2-t)).log()
def Phi(z,tau): return (Psi((2-tau*z.exp()).sqrt())-Psi((2-tau).sqrt()))/2       # 1/2 int_0^z sqrt(2-tau e^s) ds
# ---------------------------------------------------------------- (V2): s rho^2 + 1/(s rho) - 2 < l (phi_k(log rho)-phi_k(-0.4))
import numpy as np
E4=Q(-4,10).exp()
def fl(k0,k1):                                      # floating point choice of s,l (verified below)
    M=float(M0); r=np.linspace(.56,M,4001); th=np.log(r)+.4; P_=lambda t:2*t-2**.5*np.log((2**.5+t)/(2**.5-t))
    ph=lambda k:.5*(P_(np.sqrt(2-k*r))-P_(np.sqrt(2-k*np.exp(-.4)))); d=np.where(th>0,ph(k1),ph(k0)); best=(-9,)
    for s in np.arange(1.2,1.9,.01):
        f=s*r**2+1/(s*r)-2; L=(f[th>1e-9]/d[th>1e-9]).max(); H=(f[th<-1e-9]/d[th<-1e-9]).min()
        if H-L>best[0]: best=(H-L,s,(H+L)/2,L,H)
    return best
Ks=[fmpq(100+2*i,100) for i in range(31)]+[fmpq(1612,1000)]; tot=0; marg=None; table=[]
for k0,k1 in zip(Ks[:-1],Ks[1:]):
    b=fl(float(arb(k0)),float(arb(k1))); s=fmpq(int(round(b[1]*100)),100); l=fmpq(int(round(b[2]*1000)),1000); table.append("%.2f/%.3f"%(b[1],b[2]))
    g=lambda r:s*r*r+1/(arb(s)*r)-2
    st=[(fmpq(56,100),fmpq(12114,10000))]           # 1.2114 > M0
    while st:
        ra,rb=st.pop(); tot+=1; ga,gb=g(arb(ra)),g(arb(rb))          # convex in rho: maximum at an end point
        za=(arb(ra)/E4).log(); k=k1 if za>0 else k0                  # phi_k(y)-phi_k(-0.4) increases in y; decreases in k for y>-0.4, increases in k for y<-0.4
        if not (za>0 or za<0): k=None
        if k is not None:
            low=l*Phi(za,arb(k)*E4)
            if ga<low and gb<low:
                m_=min(float((low-ga).lower()),float((low-gb).lower())); marg=m_ if marg is None else min(marg,m_); continue
        assert rb-ra>fmpq(1,10**7),("V2 fails",k0,k1,ra,rb); m=(ra+rb)/2; st+=[(ra,m),(m,rb)]
print("(V2) own: ok for 31 intervals of k, %d boxes; (s/l) = %s"%(tot,' '.join(table)))
# ---------------------------------------------------------------- (V3)
A=Q(93,100); LM=M0.log(); Lm=MU.log()
def data(m,flat):                                   # tau, tau_m on one side of the kink m=-0.16
    return (Q(108,100),arb(0)) if flat else (1-m/2,Q(-1,2))
def Pval(m,z,flat):
    tau,_=data(m,flat); q=(-m).exp(); f=Phi(z,tau); return 6*f*f+A*m*f-(q*(-z).exp()+tau*z.exp()-tau*q-1)
def hullz(z): return z.union(arb(0))
def PhiB(z,tau): return z*(2-tau*hullz(z).exp()).sqrt()/2           # enclosure on boxes: mean value of the integrand
def Phi_tauB(z,tau): e=hullz(z).exp(); return -z*e/(2-tau*e).sqrt()/4
def grad(m,z,flat):
    tau,tm=data(m,flat); q=(-m).exp(); f=PhiB(z,tau); fz=(2-tau*z.exp()).sqrt()/2; fm=tm*Phi_tauB(z,tau); ez=z.exp()
    Pz=12*f*fz+A*m*fz+q/ez-tau*ez
    Pm=12*f*fm+A*f+A*m*fm+q/ez-tm*ez+tm*q-tau*q     # d/dm of -(q/ez+tau ez-tau q-1), q_m=-q
    return Pm,Pz
def run(ma,mb,flat):
    cnt=0; worst=None; st=[(ma,mb,fmpq(-58,100),fmpq(60,100))]; low=None
    zmin=lambda b: Lm-arb(b); zmax=lambda a: LM-arb(a)
    while st:
        a,b,c,d=st.pop()
        if arb(d)<zmin(b) or arb(c)>zmax(a): continue                            # outside of the region log mu0 <= m+z <= log M0
        if not flat and a>=fmpq(-3,100) and c>=fmpq(-6,100) and d<=fmpq(6,100): continue   # treated below
        m=box(a,b); z=box(c,d); mc=arb((a+b)/2); zc=arb((c+d)/2); cnt+=1; ok=False
        if 2-(Q(108,100) if flat else 1-m/2)*hullz(z).exp()>0:
            try:
                gm,gz=grad(m,z,flat); v=Pval(mc,zc,flat)+gm*(m-mc)+gz*(z-zc); ok=v>0
            except Exception: ok=False
        if ok: worst=float(v.lower()) if worst is None else min(worst,float(v.lower())); continue
        assert max(b-a,d-c)>fmpq(1,10**6),("V3 fails",a,b,c,d,flat)
        if b-a>d-c: e=(a+b)/2; st+=[(a,e,c,d),(e,b,c,d)]
        else: e=(c+d)/2; st+=[(a,b,c,e),(a,b,e,d)]
    return cnt,worst
print("(V3) own, m in [-0.4,-0.16]:",run(fmpq(-4,10),fmpq(-16,100),True)); print("(V3) own, m in [-0.16,0] outside the small box:",run(fmpq(-16,100),fmpq(0),False))
def hess(m,z):                                      # tau=1-m/2 ; all derivatives as integrals bounded by their mean values
    tau=1-m/2; q=(-m).exp(); ez=z.exp(); h=hullz(z).exp(); r=(2-tau*h).sqrt()
    f=z*r/2; fz=(2-tau*ez).sqrt()/2; fzz=-tau*ez/(8*fz); ft=-z*h/(4*r); ftt=-z*h*h/(8*r**3); fzt=-ez/(8*fz); fm=-ft/2; fmm=ftt/4; fzm=-fzt/2
    Pzz=12*fz**2+(12*f+A*m)*fzz-q/ez-tau*ez
    Pzm=12*fm*fz+(12*f+A*m)*fzm+A*fz-q/ez+ez/2
    Pmm=12*fm**2+(12*f+A*m)*fmm+2*A*fm-q/ez+(tau+1)*q      # d/dm of (q/ez + ez/2 - q/2 - tau q) = -q/ez + q/2 + q/2 + tau q
    return Pzz,Pzm,Pmm
cn=0; mn=None
for i in range(3):
    for j in range(12):
        Pzz,Pzm,Pmm=hess(box(fmpq(-3+i,100),fmpq(-2+i,100)),box(fmpq(-6+j,100),fmpq(-5+j,100))); det=Pzz*Pmm-Pzm**2; cn+=1
        assert Pzz>0 and Pmm>0 and det>0; mn=float(det.lower()) if mn is None else min(mn,float(det.lower()))
print("(V3) own: Hessian positive definite on [-0.03,0]x[-0.06,0.06] (%d boxes, det >= %.3f); gradient at (0,0): %s"%(cn,mn,[x.str(5) for x in (lambda m,z:(A*Phi(z,arb(1))+1-Q(-1,2)+Q(-1,2)-1, Q(0)+1-1))(arb(0),arb(0))]))
assert Q(108,100)*Q(4,10).exp()<Q(1612,1000) and Q(1612,1000)*M0<2
print("max T(m)e^{-m} = %s < 1.612, 1.612 M0 = %s < 2"%((Q(108,100)*Q(4,10).exp()).str(8),(Q(1612,1000)*M0).str(8)))
