"""Rigorous numerical facts for NOTE_B_general.md, Proposition 1. Interval arithmetic with integers (class I and the elementary functions of ../code_blind_A2/rigorous.py); no floating point in a decision.
Notation: v real, s=-v for v<0; c(v)=1+0.9s-1.2s^2 (v<0), c=1 (v>=0); G=(c+1/c)/2;
 h(v)=0.6125+0.0131s-1.2158s^2+2.4193s^3-3.4762s^4 (v<0), h(v)=0.6163+0.4023v-0.3007v^2+0.1371v^3 (v>=0); H(v)=int_0^v h.
(C1a) c>=1 (only c>0 is used), h>0 and h(v)^2 <= 0.88-e^{-v}/(2c(v)) on [-0.5622,0] and [0,0.4516].
(C1b) F(v)=16X-Y^2>0 for v!=0 in [-0.5622,0.4516], X=4H^2-(e^v-1)-e^{-v}G+1, Y=8H-5.5(e^v-1).
(C2) lambda(p)/p^2 <= 0.0356 for 0<p<=2.36, lambda(p)=(1/pi) int_0^{2pi} sqrt(1+p^2 cos^2 b)db-1-sqrt(1+p^2) (crude; the true supremum is about 0.0313).
(C3) sqrt(R^2-r^2)+r*arcsin(r/R)>pi/2 for r=0.577, R=1.46; (1.46/0.577)^2-1<2.36^2; 2*1.46*0.0356<0.12."""
src=open('../code_blind_A2/rigorous.py').read(); exec(src[src.index('from fractions'):src.index('PI=16')])
q=lambda *a:[Q(x) for x in a]
hn=q('0.6125','0.0131','-1.2158','2.4193','-3.4762'); hp=q('0.6163','0.4023','-0.3007','0.1371'); cn=q('1','0.9','-1.2'); a_=Q('-5.5')
def pol(k,x):                                   # interval Horner
    r=I.q(0)
    for t in reversed(k): r=r*x+t
    return r
der=lambda k:[t*(i+1) for i,t in enumerate(k[1:])]; prim=lambda k:[Q(0)]+[t/(i+1) for i,t in enumerate(k)]
def data(neg,p,r):                              # argument s in [p,r] (neg) or v in [p,r]; returns intervals of H,h,h' and e^v,e^-v, G,G',G'' as functions of v
    x=I.q(p,r)
    if neg:
        H=-pol(prim(hn),x); h=pol(hn,x); h1=-pol(der(hn),x); E=expi(-r,-p); D=expi(p,r); c0=pol(cn,x); c1=-pol(der(cn),x); c2=pol(der(der(cn)),x); ci=c0.inv()
        G=(c0+ci)*Q(1,2); G1=(c1-c1*ci*ci)*Q(1,2); G2=(c2-c2*ci*ci+2*c1*c1*ci*ci*ci)*Q(1,2)
    else:
        H=pol(prim(hp),x); h=pol(hp,x); h1=pol(der(hp),x); E=expi(p,r); D=expi(-r,-p); c0=ci=G=I.q(1); G1=G2=I.q(0)
    return H,h,h1,E,D,c0,ci,G,G1,G2
def F(neg,p,r):
    H,h,h1,E,D,c0,ci,G,G1,G2=data(neg,p,r); return 16*(4*H.sq()-(E-1)-D*G+1)-(8*H+(E-1)*a_).sq()
def dF(neg,p,r):
    H,h,h1,E,D,c0,ci,G,G1,G2=data(neg,p,r); return 16*(8*H*h-E-D*(G1-G))-2*(8*H+(E-1)*a_)*(8*h+E*a_)
def ddF(neg,p,r):
    H,h,h1,E,D,c0,ci,G,G1,G2=data(neg,p,r); Y=8*H+(E-1)*a_; Y1=8*h+E*a_; return 16*(8*(h*h+H*h1)-E-D*(G-2*G1+G2))-2*Y1.sq()-2*Y*(8*h1+E*a_)
def scan(neg,end,n):
    ok=True
    for j in range(n):
        p,r=end*j/n,end*(j+1)/n; H,h,h1,E,D,c0,ci,*_=data(neg,p,r); ok&=(Q('0.88')-D*ci*Q(1,2)-h.sq()).lo>0 and h.lo>0 and c0.lo>=S-(1<<40)
    return ok
print("(C1a) v<0:",scan(True,Q('0.5622'),6000)," v>=0:",scan(False,Q('0.4516'),6000))
def pos(neg,start,end,n):
    m=None
    for j in range(n):
        p,r=start+(end-start)*j/n,start+(end-start)*(j+1)/n; mid=(p+r)/2; w=(r-p)/2; f=F(neg,mid,mid)+dF(neg,p,r)*I.q(-w,w); lo=Q(f.lo,S)
        if lo<=0: return False,(float(p),float(lo))
        t=lo/(r*r); m=t if m is None else min(m,t)
    return True,round(float(m),4)
def near0(neg,end,n): return min(Q(ddF(neg,end*j/n,end*(j+1)/n).lo,S) for j in range(n))
print("(C1b) F''>0 for 0<=|v|<=0.05 (F(0)=F'(0)=0): lower bounds",round(float(near0(True,Q(1,20),50)),3),round(float(near0(False,Q(1,20),50)),3),"; F>0 on [-0.5622,-0.05] and [0.05,0.4516], lower bounds of F/v^2:",pos(True,Q(1,20),Q('0.5622'),2500),pos(False,Q(1,20),Q('0.4516'),2500))
PIH=(16*arctan_inv(5)-4*arctan_inv(239))*Q(1,2)
def cosi(x):
    if x<=1: return trig(x)[1]
    y=PIH-I.q(x); return I(trig(max(Q(y.lo,S),Q(0)))[0].lo,trig(Q(y.hi,S))[0].hi)
M=64; cs=[]
for j in range(M+1):
    th=PIH*Q(j,M); cs.append(I(0 if j==M else cosi(Q(th.hi,S)).lo,cosi(Q(th.lo,S)).hi))
def mean_upper(p):                              # trapezoidal sum for (2/pi) int_0^{pi/2} sqrt(1+p^2cos^2), rounded up
    t=I.q(0)
    for j in range(M): t=t+isqrt_i(1+cs[j].sq()*(p*p))+isqrt_i(1+cs[j+1].sq()*(p*p))
    return t*Q(1,2*M)
worst=Q(0)
for i in range(31,237):                         # p<=0.3: lambda<=p^4/32<=0.0029p^2
    p0,p1=Q(i-1,100),Q(i,100); err=(Q(158,100)/M)**2/12*(p1*p1+p1**4/4)      # |d^2/db^2 sqrt(1+p^2cos^2)|<=p^2+p^4/4
    worst=max(worst,(2*(Q(mean_upper(p1).hi,S)+err)-1-Q(isqrt_i(c(1+p0*p0)).lo,S))/(p0*p0))
print("(C2) upper bound of lambda/p^2 on [0.3,2.36]:",float(worst),"<0.0356:",worst<Q('0.0356'))
r,R,y=Q('0.577'),Q('1.46'),Q('0.4062'); print("(C3) sin(0.4062)<=r/R:",trig(y)[0].hi<=I.q(r/R).lo,"; sqrt(R^2-r^2)+0.4062r>pi/2:",isqrt_i(I.q(R*R-r*r)).lo+I.q(r*y).lo>PIH.hi,"; slope:",(R/r)**2-1<Q('2.36')**2,"; 2*1.46*0.0356 =",float(2*R*Q('0.0356')),"<0.12:",2*R*Q('0.0356')<Q('0.12'))
