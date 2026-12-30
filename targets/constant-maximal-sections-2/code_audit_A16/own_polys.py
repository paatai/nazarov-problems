# Curated by Paata Ivanisvili
# Hostile audit of constructor_A16.md, Lemma 61: OWN derivation of the polynomials Y, T from the definition of I_tau (exact, python-flint fmpq_mpoly),
# and OWN check of the certificate file su4_global_cert.json of the constructor.  No line of the constructor's programs is used.
import flint, json, sys
from fractions import Fraction as Fr
from flint import fmpq_mpoly_ctx, fmpz_mpoly_ctx, Ordering, fmpq
def ctx(names): return fmpq_mpoly_ctx.get(names, Ordering.lex)
C=ctx(("a","b","c","al","be","ga")); a,b,c,al,be,ga=C.gens(); g=(a,b,c); N=(al,be,ga)
D=(a+b)*(b+c)*(a+b+c); P=(15*a**2+25*a*b+20*a*c+20*b**2+25*b*c+15*c**2)*(a+b)*(b+c)-2*b**4
sub=lambda Q: Q.compose(al,be,ga,al,be,ga,ctx=C)
DNN,PNN=sub(D),sub(P)                          # D(N), P(N)
dN=lambda Q: sum((Q.derivative(i)*N[i] for i in range(3)), C.constant(0))
class Rat:                                      # rational function num/den, no simplification except explicit
    def __init__(s,n,d): s.n,s.d=n,d
    def red(s):
        q=s.n.gcd(s.d); return Rat(s.n//q,s.d//q)
    def __add__(s,o): return Rat(s.n*o.d+o.n*s.d,s.d*o.d).red()
    def __sub__(s,o): return Rat(s.n*o.d-o.n*s.d,s.d*o.d).red()
    def __mul__(s,o): return Rat(s.n*o.n,s.d*o.d).red()
    def inv(s): return Rat(s.d,s.n)
    def dN(s): return Rat(dN(s.n)*s.d-s.n*dN(s.d),s.d*s.d).red()
    def sc(s,k): return Rat(s.n*k,s.d)
one=C.constant(1); pol=lambda Q: Rat(Q,one)
F_N=Rat(PNN,DNN); F_x=Rat(P,D)
Psi1=(Rat(a,a+b)-Rat(c,b+c)+Rat(a-c,a+b+c)).sc(24); Phi2=Rat(10*a**2+10*c**2-36*a*c+24*b**2,D); Psi3=Rat(12*(a-c),D); Psi4=Rat(3*one,D)
H=(pol(44*one)+Rat(a+c,b)+Rat(a**3+c**3,3*a*b*c))*Rat(one,D)
ip=(3*a*al+4*b*be+3*c*ga+2*(a*be+b*al)+(a*ga+c*al)+2*(b*ga+c*be))*fmpq(1,4)
c0=(F_N-F_x.dN()).sc(fmpq(95,16)); c1=Psi1.dN().sc(-1); c2=H*pol(ip)-Phi2.dN()-Rat(ip,D); c3=Psi3.dN().sc(-1); c4=Psi4.dN().sc(-1)
S=c2-(c3*c3*c4.inv()).sc(fmpq(1,4)); DN=dN(D); abc=a*b*c
def aspoly(Rt):
    Q=Rt.red(); assert Q.d.is_constant(), "not a polynomial"; return Q.n*(1/Q.d.leading_coefficient())
Y=aspoly(S*pol(96*abc*DN*D*D))
disc=(c0*S).sc(4)-c1*c1
T=aspoly(disc*pol(384*abc*DNN*DN*D**4))
deg=lambda Q,idx: {sum(m[i] for i in idx) for m in Q.monoms()}
if __name__=="__main__":
    # c4>0: 3 D_N/D^2 ; D_N has positive coefficients
    assert aspoly(c4*pol(D*D))==3*DN and all(v>0 for v in DN.coeffs())
    print("c4 = 3 D_N/D^2, D_N positive coefficients: ok")
    print("terms of Y, T in (a,b,c,al,be,ga):",len(Y.coeffs()),len(T.coeffs()),"; degrees of Y in x, N:",deg(Y,(0,1,2)),deg(Y,(3,4,5)),"; of T:",deg(T,(0,1,2)),deg(T,(3,4,5)))
    print("integer coefficients:",all(v.denominator==1 for v in Y.coeffs()),all(v.denominator==1 for v in T.coeffs()))
    sw=lambda Q: Q.compose(c,b,a,ga,be,al,ctx=C)
    print("invariant under a<->c, al<->ga:",sw(Y)==Y,sw(T)==T)
    # order of vanishing for N parallel to x: T(x, x+eps v)=O(eps^2)
    C2=ctx(("a","b","c","u","v","w","e")); A2=C2.gens(); e=A2[6]
    Tx=T.compose(A2[0],A2[1],A2[2],A2[0]+e*A2[3],A2[1]+e*A2[4],A2[2]+e*A2[5],ctx=C2)
    print("lowest power of eps in T(x,x+eps v):",min(m[6] for m in Tx.monoms()))
    # ---- the constructor's certificate, read with an own checker -----------------------------------------------------------------
    fn=sys.argv[1]; cert=json.load(open(fn)); LAM=[Fr(1,16),Fr(1,4),Fr(1),Fr(4),Fr(16)]      # code of lambda in the file (see su4_global_cert.py)
    K=ctx(("a","b","c","l","m","n")); a_,b_,c_,l,m,n=K.gens()
    orders={"alpha/a<=beta/b<=gamma/c":(a_*l,b_*(l+m),c_*(l+m+n)),"beta/b<=alpha/a<=gamma/c":(a_*(l+m),b_*l,c_*(l+m+n)),"alpha/a<=gamma/c<=beta/b":(a_*l,b_*(l+m+n),c_*(l+m))}
    assert set(orders)==set(cert)
    allok=True
    for nm,(x1,x2,x3) in orders.items():
        for q,Q in (("T",T),("Y4",Y)):
            QQ=Q.compose(a_,b_,c_,x1,x2,x3,ctx=K); co={tuple(int(i) for i in mo):Fr(int(v.numerator),int(v.denominator)) for mo,v in zip(QQ.monoms(),QQ.coeffs())}
            need={k:-v for k,v in co.items() if v<0}; got={k:Fr(0) for k in need}; used={}
            for mu,m1,m2,lam,w in cert[nm][q]:
                mu,m1,m2=tuple(mu),tuple(m1),tuple(m2); ok=(mu in need) and co.get(m1,0)>0 and co.get(m2,0)>0 and all(2*mu[i]==m1[i]+m2[i] for i in range(6)) and w>=0
                allok&=ok
                kap=Fr(w,10**6)*need[mu]; got[mu]+=kap; L=LAM[lam]
                used[m1]=used.get(m1,Fr(0))+kap*L/2; used[m2]=used.get(m2,Fr(0))+kap/(2*L)
            ok1=all(got[k]>=need[k] for k in need); ok2=all(used[k]<=co[k] for k in used); allok&=ok1 and ok2
            print(nm,q,"terms",len(co),"negative",len(need),"used pairs",len(cert[nm][q]),"negative covered:",ok1,"positive not exceeded:",ok2,"max share %.4f"%max([float(used[k]/co[k]) for k in used],default=0.0),"lambdas",sorted({str(LAM[z[3]]) for z in cert[nm][q]}))
    print("CERTIFICATE VALID" if allok else "CERTIFICATE FAILED")
