# Curated by Paata Ivanisvili
# Exact test of Lemma 1 of n028_A6 (identity (2.2) with the cubic form (2.1)): random polynomial U(x,t), n = 2, 3, and random polynomial
# functions Phi, Psi, h, h_2, a, b, g of P and |V|^2 (homogeneity plays no role in the identity).  Rational arithmetic, evaluated at random points.
import sympy as sp, random, itertools
random.seed(11)
def run(n):
    X=sp.symbols('x1:%d'%(n+1)); t=sp.symbols('t'); e=sp.Rational(1,7); s=t-e; r=range(n)
    U=0
    for ex in itertools.product(range(5),repeat=n+1):
        if 0<sum(ex)<=4 and random.random()<(0.5 if n==2 else 0.25):
            mon=1
            for v,k in zip(list(X)+[t],ex): mon*=v**k
            U+=sp.Rational(random.randint(-5,5),random.randint(1,3))*mon
    P=-sp.diff(U,t); V=[-sp.diff(U,x) for x in X]; Q=sp.diff(U,t,2)+sum(sp.diff(U,x,2) for x in X); S=-sp.diff(Q,t)
    r2=sum(v**2 for v in V); rn=lambda: sp.Rational(random.randint(-4,4),random.randint(1,3))
    def fun():
        a=[rn() for _ in range(5)]; pp,q=sp.symbols('pp q'); return a[0]+a[1]*pp+a[2]*q+a[3]*pp*q+a[4]*pp**2
    pp,q=sp.symbols('pp q'); vv=sp.symbols('v1:%d'%(n+1)); q2=sum(v**2 for v in vv)
    F={k:fun().subs(q,q2) for k in ('Phi','Psi','h','h2','a','b','g')}
    sub={pp:P,**dict(zip(vv,V))}; g=lambda f:f.subs(sub,simultaneous=True)
    A={k:g(f) for k,f in F.items()}
    pi=[sp.diff(P,x) for x in X]; D=[[sp.diff(V[i],X[j]) for j in r] for i in r]; dV=sum(D[i][i] for i in r); Pt=sp.diff(P,t)
    N=[[dV*D[i][j]-sum(D[i][k]*D[k][j] for k in r) for j in r] for i in r]; L=[sum(D[i][k]*pi[k] for k in r)-dV*pi[i] for i in r]
    al=[[(A['a'] if i==j else 0)+A['b']*V[i]*V[j] for j in r] for i in r]; be=[A['g']*V[i] for i in r]
    NN=sum(al[i][j]*N[i][j] for i in r for j in r)+sum(be[i]*L[i] for i in r); pipi=sum(a*a for a in pi)
    dk=lambda f,k:sp.diff(f,X[k])
    TT=sum(sp.diff(al[i][j],t)*N[i][j] for i in r for j in r)-sum(dk(al[i][j],k)*(pi[k]*D[i][j]-D[i][k]*pi[j]) for i in r for j in r for k in r) \
      -sum(dk(al[i][j],i)*(dV*pi[j]-sum(pi[k]*D[k][j] for k in r)) for i in r for j in r)+sum(sp.diff(be[i],t)*L[i] for i in r) \
      -sum(dk(be[i],k)*(-pi[k]*pi[i]+D[i][k]*Pt) for i in r for k in r)-sum(dk(be[i],i)*(pipi-dV*Pt) for i in r)
    Y3=[sum(al[i][j]*(pi[k]*D[i][j]-D[i][k]*pi[j]) for i in r for j in r)+sum(al[k][j]*(dV*pi[j]-sum(pi[l]*D[l][j] for l in r)) for j in r)
        +sum(be[i]*(-pi[k]*pi[i]+D[i][k]*Pt) for i in r)+be[k]*(pipi-dV*Pt) for k in r]
    PhP=g(sp.diff(F['Phi'],pp)); PhV=[g(sp.diff(F['Phi'],v)) for v in vv]; DVv=[sum(D[i][j]*V[j] for j in r) for i in r]
    X0=sum(PhV[i]*pi[i] for i in r)-PhP*dV; Xv=[Pt*PhV[i]-PhP*pi[i] for i in r]; Y=[-A['Psi']*(V[i]*dV-DVv[i]) for i in r]
    br=g(sp.diff(F['Phi'],pp,2))*(pipi-Pt*dV)+sum(g(sp.diff(F['Phi'],vv[i],vv[j]))*(pi[i]*pi[j]-Pt*D[i][j]) for i in r for j in r) \
      +sum(g(sp.diff(F['Phi'],pp,vv[i]))*(sum(D[i][j]*pi[j] for j in r)-dV*pi[i]) for i in r)-A['Psi']*(dV**2-sum(D[i][j]**2 for i in r for j in r)) \
      -sum(dk(A['Psi'],i)*(V[i]*dV-DVv[i]) for i in r)
    dt=lambda k: g(sp.diff(F[k],pp))*Pt+sum(g(sp.diff(F[k],vv[i]))*pi[i] for i in r)
    I=PhP*Q+s*br-A['h']*(Q-s*S)-s*Q*dt('h')+2*s*Q**2*A['h2']-2*s**2*Q*S*A['h2']+s**2*Q**2*dt('h2')+2*s*NN+s**2*TT
    rhs=-sp.diff(A['Phi'],t)+sp.diff(s*(X0-Q*A['h'])+s**2*Q**2*A['h2']+s**2*NN,t)+sum(dk(s*(Y[i]-Xv[i])-s**2*Y3[i],i) for i in r)
    ok=True
    for _ in range(3):
        pt={v:sp.Rational(random.randint(-9,9),7) for v in list(X)+[t]}
        ok&=sp.nsimplify((I-rhs).subs(pt))==0
    return ok
print('Lemma 1 of A6, exact: n=2',[run(2) for _ in range(3)],' n=3',[run(3) for _ in range(2)])
