# Curated by Paata Ivanisvili
"""N034 paper audit 1: own rigorous check of (C2) (Propositions 4.1, 4.2): sign conditions for the map z -> z' on the product of boxes Z_j, enclosures of c, T_j, Lambda_j, G_j.
Functions from their definitions with 2000 bits (python-flint); for j>=26 (T<1e-16) the polynomials (4.2) with a remainder radius 1e-12.
Balls for T and z are treated by the mean value theorem: value at the midpoints, radius 8 rad(T)+3 rad(z) for R^, P^, g^, psi^ (z: 10 if j=0) and 8 rad(T)+1.1 rad(z) for y^.
The z-derivatives are 2 R_b/T^3, 2 P_b/T^3, 2 g_b/T^3 (at j=1: -2.05, -0.84, -1.21, for large j: -1.28, -0.77, -0.51), |(1-e^R) phi(b)/(phi(sqrt3) T^4)|<1, 2 M_b<=1;
the T-derivatives are below 1 in absolute value on the chain (R^ changes by 0.22 between T=0 and T=T_1)."""
import flint
from flint import arb
flint.ctx.prec=2000; S3=arb(3).sqrt(); U=lambda a,b: arb(a).union(arb(b)); N=26
def Phi(x): return (arb.pi()/2).sqrt()*(x/arb(2).sqrt()).erfc()
def RP(T,z):
    a=S3-T; b=a+2*T*z; h=T*z; d=1+h*h; m=(a+b)/2/d.sqrt(); L=d.log()*3/2; return ((1-a*h).log()-L+(b*b-m*m)/2)/T**4,((1+b*h).log()-L+(a*a-m*m)/2)/T**4,(S3-m)/T
def psi(T,z): a=S3-T; b=a+2*T*z; h=T*z; m=(a+b)/2/(1+h*h).sqrt(); return ((Phi(a)+Phi(b))/2-Phi(m))/((-arb(3)/2).exp()*T**5)
def Rb(T,z):
    """R_b/T^3 (sign only needed)"""
    a=S3-T; h=T*z; return z*z*(a*(S3+a)-5*(a*a-1)*z-4*a*T*z*z-(2*a*a-4)*T*T*z**3-4*a*T**3*z**4)/(2*(1+h*h)**2*(1-a*h))
RP0,psi0=RP,psi; er=lambda T,z,k=3.: arb(0,8*float(T.rad())+(10. if T>.5 and k>2 else k)*float(z.rad())+1e-300)
def RP(T,z): v=RP0(T.mid(),z.mid()); return v[0]+er(T,z),v[1]+er(T,z),v[2]+er(T,z,1.1)
def psi(T,z): return psi0(T.mid(),z.mid())+er(T,z)
g=lambda T,z: (lambda v: v[0]-v[1])(RP(T,z)); mid=lambda x: x.mid()
z=[arb(s) for s in ("1.1","0.9","0.83","0.806","0.801")]+[arb("0.7995")]*(N-4)            # start; Newton steps from the right to the left
for sweep in range(80):
    T=[mid(S3-1)]; ch=0.
    for j in range(N): T.append(mid(T[j]*RP(T[j],z[j])[2]))
    for j in range(N-1,-1,-1):
        c=mid(g(T[j+1],z[j+1])*(T[j+1]/T[j])**4); y=z[j]
        for _ in range(9): y=mid(y-(RP(T[j],y)[0]-c)/(2*Rb(T[j],y)))
        ch=max(ch,abs(float(y-z[j]))); z[j]=y
    if ch<1e-60: break
r=[arb("2e-5")*arb(30)**(-(N-1-j)) for j in range(N)]; r[2]=r[3]/3; r[1]=r[2]/6; r[0]=r[1]/12; ZT=U("0.799","0.8001"); Z=[U(z[j]-r[j],z[j]+r[j]) for j in range(N)]+[ZT]; T=[S3-1]
for j in range(N): T.append(T[j]*RP(T[j],Z[j])[2])
E=arb(0,"1e-12"); R0=lambda x: x**3*(4-5*x)/2+E; g0=lambda x: 4*(1-x)*x**3+E
for j in range(N):
    assert ZT.contains(Z[j]) or j<5; gn=(g(T[j+1],Z[j+1]) if j+1<N else g0(ZT))*(T[j+1]/T[j])**4; assert RP(T[j],z[j]-r[j])[0]-gn>0 and RP(T[j],z[j]+r[j])[0]-gn<0 and Rb(T[j],Z[j])<0
assert T[N]<arb("1e-16"); lo,hi=arb("0.799"),arb("0.8001"); gm=max((g0(U(lo+(hi-lo)*k/20,lo+(hi-lo)*(k+1)/20)).upper() for k in range(20)),key=float)*(1-lo+E)**4
assert R0(lo)-gm>0 and R0(hi)<0 and ZT**2*(6-10*ZT)+E<0                                                                                  # all j>=26
GT=U("0.0815","0.0825")
for k in range(60): x=U(lo+(hi-lo)*k/60,lo+(hi-lo)*(k+1)/60); v=(1-x)*x**4+E+2*GT*(1-x+E)**5; assert v>arb("0.0815") and v<arb("0.0825")   # bounded solution of G_j=2 psi_j+2 rho^5 G_{j+1}
G=[None]*N+[GT]
for j in range(N-1,-1,-1): G[j]=2*psi(T[j],Z[j])+2*G[j+1]*(T[j+1]/T[j])**5
c=1/(2*(Phi(arb(1))-G[0]*(-arb(3)/2).exp()*T[0]**5)); s=lambda x,n: x.str(n,radius=False)
for j in range(12): print("%2d %s %s %s %s %s"%(j,s(T[j],18),s(Z[j],18),s(g(T[j],Z[j]),12),s(G[j],12),s(T[j+1]/T[j],12)))
for j in range(10,N): assert U("0.79948","0.7996").contains(Z[j]) and U("0.200517","0.200520").contains(T[j+1]/T[j]) and U("0.08197","0.081975").contains(G[j]) or j>=23
print("c = "+c.str(45)); C=arb("3.223805900304169219804067605349188657847282217"); print("[Er26]: N 10^-45 / sqrt(2 pi) = "+(C.union(C+arb(10)**-45)/(2*arb.pi()).sqrt()).str(45)); print("overlap:",bool(c.overlaps(C.union(C+arb(10)**-45)/(2*arb.pi()).sqrt())),"  (C2) holds")
