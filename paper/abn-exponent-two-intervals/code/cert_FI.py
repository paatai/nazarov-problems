# Curated by Paata Ivanisvili
# Ball-arithmetic certificate for the inequality (FI), 0<k<=1/2, 0<q<=1/2, q<=1000k.   tau=q/k
import sys,time
from flint import arb,ctx
ctx.prec=80
pi=arb.pi(); Q=lambda x:arb(x)
def pos(x): return bool(x>0)          # True only if certainly >0
def mx(a,b): return a.max(b)
def mn(a,b): return a.min(b)
def aa(D): D=arb(D); return 2*(D*(1+D)).sqrt()/(1+2*D)
def A(r):                              # r/arctan r, increasing, A(0)=1
    return arb(1) if r==0 else r/r.atan()
def beta_lo(q0,q1):                    # lower bound of beta on [q0,q1]; beta=1-q (q<=1/10), 1-q/2 (q>=1/10)
    if q1<=0.1: return 1-Q(q1)
    if q0>=0.1: return 1-Q(q1)/2
    return mn(arb(9)/10,1-Q(q1)/2)
cnt=dict(P0=0,A=0,B=0)
# --- part 0: (1-q/2) atan(sqrt(q) y) <= atan(sqrt q)(1+(1-q)/q * 2s^2/(1+s^2)), y=(1+s)/(1-s), 3/32<=q<=1/2, 0<=s<1
def p0(q0,q1,s0,s1,d=0):
    cnt['P0']+=1
    y=(1+Q(s1))/(1-Q(s1)) if s1<1 else None
    # atan(sqrt q y)/atan(sqrt q) is decreasing in q for y>=1: use q0 for the quotient
    at=(Q(q0).sqrt()*y).atan() if y is not None else pi/2
    quo=at/Q(q0).sqrt().atan(); rhs=1+(1-Q(q1))/Q(q1)*2*Q(s0)**2/(1+Q(s0)**2)
    if pos(rhs-(1-Q(q0)/2)*quo): return True
    if d>40: print('P0 fail',q0,q1,s0,s1); return False
    if (q1-q0)>(s1-s0): m=(q0+q1)/2; return p0(q0,m,s0,s1,d+1) and p0(m,q1,s0,s1,d+1)
    m=(s0+s1)/2; return p0(q0,q1,s0,m,d+1) and p0(q0,q1,m,s1,d+1)
# --- part A: (k,tau) in [0,1/2]x[0,1], q=k tau, n<=q/(2a(k))
def boxA(k0,k1,t0,t1,D):
    aD=aa(D); l=1+2*arb(D); K0,K1,T0,T1=map(Q,(k0,k1,t0,t1)); q0=k0*t0; q1=k1*t1; Q1=K1*T1
    if q1>=1: return False
    r0=(K0*(1+T0)/(1+K0)).sqrt() if k0>0 else arb(0); r1=(K1*(1+T1)/(1+K1)).sqrt()
    h=pi/4*A(r0)*beta_lo(q0*(1-1e-12),q1*(1+1e-12)); N=(1+2*K1)*(1+T1).sqrt()/(4*(1+K1)); g=h-l*N
    if not pos(g): return False
    m=(1+K1)*mx(h-r0,arb(0))/(1-Q1)
    if t0>0: m=mn(m,r1/T0)
    if not (pos(4*aD*g-m) and pos(2*aD*h-m)): return False               # (b1),(b2)
    if not pos(2*aD*(1+T0)-(1+K1)): return False                          # (a1)
    if pos(4*aD*(1+T0)*g/h-(1+K1)): return True                           # (a2), form for small k
    if k0<=0: return False
    th1=T1*((1+K0)/(K0*(1+T1))).sqrt(); th0=T0*((1+K1)/(K1*(1+T0))).sqrt()
    return pos(4*aD*mx((1+T0)/(1+K1)-l*th1*N,th0*g)-1)
def recA(k0,k1,t0,t1,D,d=0):
    cnt['A']+=1
    if boxA(k0,k1,t0,t1,D): return True
    if d>34: print('A fail',k0,k1,t0,t1); return False
    if (k1-k0)>=(t1-t0)/2: m=(k0+k1)/2; return recA(k0,m,t0,t1,D,d+1) and recA(m,k1,t0,t1,D,d+1)
    m=(t0+t1)/2; return recA(k0,k1,t0,m,D,d+1) and recA(k0,k1,m,t1,D,d+1)
# --- part B: q in [0,1/2], tau in [1,1000], k=q/tau<=1/2, n<=min(q/(2a(k)),nlog)
TS=[0.0]+[2.0**(-j/6.) for j in range(80,0,-1)]+[1.0]
TS=sorted(set(TS+[0.9+0.01*j for j in range(1,10)]+[0.6+0.02*j for j in range(15)]))
def nhat(q0,q1,t0,t1):
    T0,T1=Q(t0),Q(t1); k1=Q(q1)/T0; k0=Q(q0)/T1
    n1=(1+2*k1)*T1.sqrt()/(4*(1+k1).sqrt()); Lam=2*((2*T1+1).sqrt()).asinh(); km=1/(2*T1+1); best=None
    for s0,s1 in zip(TS[:-1],TS[1:]):
        if Q(s1)<km: continue
        S0,S1=Q(s0),Q(s1)
        u=((1-Q(q0)*(1-S1)+k1/2*(1+S1))*(1+1/(2*T0))*(1-S0)).sqrt(); v=u-(1-Q(q1)+k0).sqrt()*((1/S1).acosh() if s1<1 else arb(0))/Lam
        best=v if best is None else mx(best,v)
    return mn(n1,best)
def boxB(q0,q1,t0,t1,D):
    aD=aa(D); l=1+2*arb(D); Q0,Q1,T0,T1=map(Q,(q0,q1,t0,t1))
    r0=(Q0*(1+T1)/(T1+Q0)).sqrt() if q0>0 else arb(0); n=nhat(q0,q1,t0,t1)
    h=pi/4*beta_lo(q0,q1)*((T0+Q0)/(1+T0)).sqrt()*A(r0); g=h-l*n
    if not pos(g): return False
    m=Q1.sqrt()/T0
    if pos(4*aD*g-m) and pos(2*aD*h-m): return True                       # all conditions with m=k, Z>=H
    if q0<=0.01: return False
    k0=Q0/T1; k1=Q1/T0; H=h*Q0.sqrt(); nn=n*Q1.sqrt(); G=H-l*nn; Z2=mx(H,(Q0+k0)/(1+k0))   # rho^2 increasing in q and k
    if not pos(G): return False
    mb=mn(k1,(1+k1)*mx(H-Q0,arb(0))/(1-Q1))
    return pos(2*aD*Z2-k1) and pos(4*aD*(Z2-l*nn)-k1) and pos(2*aD*H-mb) and pos(4*aD*G-mb)
def recB(q0,q1,t0,t1,D,d=0):
    if q0/t1>0.5: return True            # outside k<=1/2
    cnt['B']+=1
    if boxB(q0,q1,t0,t1,D): return True
    if d>30: print('B fail',q0,q1,t0,t1); return False
    if (q1-q0)>=(t1-t0)/t1*0.5: m=(q0+q1)/2; return recB(q0,m,t0,t1,D,d+1) and recB(m,q1,t0,t1,D,d+1)
    m=(t0+t1)/2; return recB(q0,q1,t0,m,D,d+1) and recB(q0,q1,m,t1,D,d+1)
if __name__=="__main__":
    t=time.time()
    r=p0(0.09375,0.5,0.0,1.0); print('part 0:',r,cnt['P0'],round(time.time()-t,1),flush=True)
    r1=recA(0.0,0.5,0.0,0.5,'0.36'); r2=recA(0.0,0.5,0.5,1.0,'0.2'); print('part A:',r1,r2,cnt['A'],round(time.time()-t,1),flush=True)
    ok=True
    for t0,t1,D in ((1.,3.,'0.12'),(3.,30.,'0.1'),(30.,1000.,'0.03')):
        z=recB(0.0,0.5,t0,t1,D); ok=ok and z; print('part B tau in',(t0,t1),'D=',D,z,cnt['B'],round(time.time()-t,1),flush=True)
    print('CERTIFIED' if (r and r1 and r2 and ok) else 'NOT CERTIFIED')
