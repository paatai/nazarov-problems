# Curated by Paata Ivanisvili
# numerical test of Lemma 1 (identity between (2.2) and the divergence form), 100 digits, random polynomial U(x,t), n=3,
# with the functions of the table and with random functions of the same form.
from mpmath import mp, mpf, sqrt
import random, itertools
from poly import TABQ
mp.dps=100; H=mpf(10)**(-22); random.seed(3); n=3; q=mpf(1)/2; eps=mpf('0.3')
U={e:mpf(random.randint(-9,9))/7 for e in itertools.product(range(5),repeat=4) if sum(e)<=4}
def dif(p,i): return {tuple(a-(k==i) for k,a in enumerate(e)):c*e[i] for e,c in p.items() if e[i]>0}
def ev(p,x): return sum((c*x[0]**e[0]*x[1]**e[1]*x[2]**e[2]*x[3]**e[3] for e,c in p.items()),mpf(0))
neg=lambda p:{e:-c for e,c in p.items()}
add=lambda *ps:{e:sum(p.get(e,mpf(0)) for p in ps) for e in set().union(*ps)}
Pp=neg(dif(U,3)); Vp=[neg(dif(U,i)) for i in range(n)]; pip=[dif(Pp,i) for i in range(n)]; Dp=[[dif(Vp[i],j) for j in range(n)] for i in range(n)]; Ptp=dif(Pp,3)
Qp=add(neg(Ptp),*[neg(Dp[i][i]) for i in range(n)]); Sp=neg(dif(Qp,3)); R=range(n)
def run(tab,h_has_factor=True):
    def fun(co,d): 
        co=[mpf(c.numerator)/c.denominator for c in co]
        def f(F):
            r=sqrt(sum(a*a for a in F)); c=F[0]/r; return r**d*sum(a*c**k for k,a in enumerate(co))
        return f
    from fractions import Fraction as Fr
    Phi=fun(tab['phi'],q); Psi=fun(tab['psi'],q-2); h=fun([Fr(0)]+tab['eta1'],q-1); h2=fun(tab['eta2'],q-2); a=fun(tab['a'],q-2); b=fun(tab['b'],q-4); g=fun(tab['g'],q-3)
    def d1(f,F,i): A=list(F);B=list(F);A[i]+=H;B[i]-=H; return (f(A)-f(B))/(2*H)
    def d2(f,F,i,j):
        r=mpf(0)
        for x,y in ((1,1),(1,-1),(-1,1),(-1,-1)):
            A=list(F);A[i]+=x*H;A[j]+=y*H; r+=x*y*f(A)
        return r/(4*H*H)
    def data(x):
        P=ev(Pp,x);V=[ev(p,x) for p in Vp];pi=[ev(p,x) for p in pip];D=[[ev(Dp[i][j],x) for j in R] for i in R];Pt=ev(Ptp,x); return P,V,pi,D,Pt,ev(Qp,x),ev(Sp,x)
    al=lambda F:[[ (a(F) if i==j else 0)+b(F)*F[1+i]*F[1+j] for j in R] for i in R]; be=lambda F:[g(F)*F[1+i] for i in R]
    def fields(x):
        P,V,pi,D,Pt,Q,S=data(x);F=[P]+V;dv=sum(D[i][i] for i in R);s=x[3]-eps
        FP=d1(Phi,F,0);FV=[d1(Phi,F,1+i) for i in R];Dpi=[sum(D[i][j]*pi[j] for j in R) for i in R];D2=[[sum(D[i][k]*D[k][j] for k in R) for j in R] for i in R]
        X0=sum(FV[i]*pi[i] for i in R)-FP*dv; X=[Pt*FV[i]-FP*pi[i] for i in R]; Y=[-Psi(F)*(V[i]*dv-sum(D[i][j]*V[j] for j in R)) for i in R]
        A=al(F);Be=be(F);N=sum(A[i][j]*(dv*D[i][j]-D2[i][j]) for i in R for j in R)+sum(Be[i]*(Dpi[i]-dv*pi[i]) for i in R)
        Y3=[sum(A[i][j]*(pi[k]*D[i][j]-D[i][k]*pi[j]) for i in R for j in R)+sum(A[k][j]*(dv*pi[j]-Dpi[j]) for j in R)+sum(Be[i]*(-pi[k]*pi[i]+D[i][k]*Pt) for i in R)+Be[k]*(sum(p*p for p in pi)-dv*Pt) for k in R]
        return Phi(F), s*(X0-Q*h(F))+s*s*Q*Q*h2(F)+s*s*N, [s*(Y[k]-X[k])-s*s*Y3[k] for k in R]
    x=[mpf(random.randint(-9,9))/13 for _ in R]+[mpf('0.9')]
    def dd(i,comp):
        A=list(x);B=list(x);A[i]+=H;B[i]-=H;f,g_=fields(A),fields(B); return [(f[0]-g_[0])/(2*H),(f[1]-g_[1])/(2*H)]+[(f[2][k]-g_[2][k])/(2*H) for k in R]
    rt=dd(3,0); rhs=-rt[0]+rt[1]+sum(dd(k,0)[2+k] for k in R)
    P,V,pi,D,Pt,Q,S=data(x);F=[P]+V;dv=sum(D[i][i] for i in R);s=x[3]-eps;Dpi=[sum(D[i][j]*pi[j] for j in R) for i in R];D2=[[sum(D[i][k]*D[k][j] for k in R) for j in R] for i in R]
    pp=sum(p*p for p in pi);nD=sum(D2[i][i] for i in R)
    dt=lambda f:d1(f,F,0)*Pt+sum(d1(f,F,1+i)*pi[i] for i in R); dk=lambda f,k:d1(f,F,0)*pi[k]+sum(d1(f,F,1+i)*D[i][k] for i in R)
    I=d1(Phi,F,0)*Q+s*(d2(Phi,F,0,0)*(pp-Pt*dv)+sum(d2(Phi,F,1+i,1+j)*(pi[i]*pi[j]-Pt*D[i][j]) for i in R for j in R)+sum(d2(Phi,F,0,1+i)*(Dpi[i]-dv*pi[i]) for i in R)-Psi(F)*(dv**2-nD)-sum(dk(Psi,k)*(V[k]*dv-sum(D[k][j]*V[j] for j in R)) for k in R))
    I+=-h(F)*(Q-s*S)-s*Q*dt(h)+2*s*Q*Q*h2(F)-2*s*s*Q*S*h2(F)+s*s*Q*Q*dt(h2)
    N=[[dv*D[i][j]-D2[i][j] for j in R] for i in R];L=[Dpi[i]-dv*pi[i] for i in R];A=al(F);Be=be(F)
    I+=2*s*(sum(A[i][j]*N[i][j] for i in R for j in R)+sum(Be[i]*L[i] for i in R)); T3=mpf(0)
    for i in R:
        bi=lambda G,i=i:be(G)[i]; T3+=dt(bi)*L[i]-dk(bi,i)*(pp-dv*Pt)
        for k in R: T3-=dk(bi,k)*(-pi[k]*pi[i]+D[i][k]*Pt)
        for j in R:
            aij=lambda G,i=i,j=j:al(G)[i][j]; T3+=dt(aij)*N[i][j]-dk(aij,i)*(dv*pi[j]-Dpi[j])
            for k in R: T3-=dk(aij,k)*(pi[k]*D[i][j]-D[i][k]*pi[j])
    I+=s*s*T3
    print('I_s = %s  difference to the divergence form %s'%(mp.nstr(I,15),mp.nstr(I-rhs,3)))
    return P,V,pi,D,Pt,Q,S,s,I
if __name__=='__main__':
    from fractions import Fraction as Fr
    run(TABQ)
    run({k:[Fr(random.randint(-50,50),10) for _ in range(5)] for k in TABQ}); run({k:[Fr(random.randint(-50,50),10) for _ in range(5)] for k in TABQ})
