# Curated by Paata Ivanisvili
# n017 B3: parameters (1.3) and the exponents in 7.4, for n=1..12, 1<=mu<=N0; C9 = 2*C_01 is taken as 2(n+1)*n (any number is allowed, gamma is chosen after it).
from fractions import Fraction as Q
worst={}
for n in range(1,13):
    N=n+1; N0=N+2; eps=Q(1,100); e0=Q(1,2); vt=Q(1,16*(N0+1)); th=2*vt; B=n+8*N+8*N0+16; C9=2*(n+1)*n
    e1=Q(1,1000); gp=e1/8/(N+N0+2); g=min(e0*gp/(8*N0+8), e1/8*eps/(B+4*N+4*N0+C9))
    N1=N0+1-gp*(N+N0+3)
    ok=[N1>=N+2, 2*N1-1>=2*N+1, e0*gp/(2*g)>=4*N0+4>=2*N1-0, 2*gp*(N+N0+1)<=1, 2*gp*(N+N0)<=Q(1,2), 2*gp*N0<=e1/4, 2*C9*g<=e1, 2*g*N<=e1/2, 2*g*N+2*N*g/eps<=e1/2, B*g/eps<=e1/2, 2*N0*2*g/eps<=e1/4, e1<=eps/2, g<gp<1, g<=eps, e1<=e0/2]
    assert all(ok),(n,ok)
    for mu in range(1,N0+1):
        om=2*mu-2*e1
        # I' <= C + (g/eps) d(J,R) => 2^{2 mu I'} <= C 2^{2 mu * 2 g/eps *(j+d1+I+D)}
        x=2*mu*2*g/eps + (e1/2)*(1+2*g/eps)
        i_=dict(D=-2*(1-4*eps)+2*mu+x, I=2*N+2*mu+x, d=-om+2*mu+x, j=e1+x)
        ii=dict(D=Q(0), I=-(B-n), d=-om+2*g*N, j=-e0/2+2*g*N)
        iii=dict(D=-2*(1-4*eps)+2*g*N, I=2*g*N, d=-om+2*g*N, j=-e0/2+2*g*N)
        for k,b in (('D',-Q(1,2)),('I',-Q(1,2)),('d',-Q(1,2)),('j',-e0/8)):
            v=vt*i_[k]+(1-vt)/2*(ii[k]+iii[k]); assert v<=b,(n,mu,k,float(v))
            worst[k]=max(worst.get(k,-99),float(v))
        # second term of 6.4: min(2^{-e0 j}, 2^{2 mu d1} eta^2)
        assert -(2*mu-e1)+2*g*N+2*mu*vt<0 and -e0*(1-vt)+2*g*N<0
        # peaks
        assert 2-2*eps-om<=-eps
print('all conditions satisfied for n=1..12; largest exponents (must be <= -1/2, -1/2, -1/2, -1/16):',worst)
