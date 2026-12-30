# Curated by Paata Ivanisvili
# (1) Lemma 3 of constructor_A4.md: exact test with random polynomial U and random polynomial Phi, Psi, h depending on P and |V|^2, n=2,3.
# (2) Lemma 2: test with Gaussian mixtures f, n=2,3, m=2,3 (heat formula, quadrature in s).
import sympy as sp, random, itertools, numpy as np
random.seed(5)
def test_identity(n):
    X=sp.symbols('x1:%d'%(n+1)); t,e=sp.symbols('t e')
    allv=list(X)+[t]
    U=0
    for ex in itertools.product(range(5),repeat=n+1):
        if 0<sum(ex)<=4 and random.random()<0.6:
            mon=1
            for v,k in zip(allv,ex): mon*=v**k
            U+=sp.Rational(random.randint(-5,5),random.randint(1,3))*mon
    P=-sp.diff(U,t); V=[-sp.diff(U,x) for x in X]
    Q=sp.diff(U,t,2)+sum(sp.diff(U,x,2) for x in X); S=-sp.diff(Q,t)
    pp=sp.symbols('pp'); vv=sp.symbols('v1:%d'%(n+1))
    r2=sum(v**2 for v in vv)
    rnd=lambda: sp.Rational(random.randint(-4,4),random.randint(1,3))
    Phi=rnd()*pp**2+rnd()*r2+rnd()*pp*r2+rnd()*pp**3+rnd()*r2**2
    Psi=rnd()+rnd()*pp+rnd()*r2+rnd()*pp**2
    h=rnd()+rnd()*pp+rnd()*r2+rnd()*pp*r2
    sub={pp:P,**dict(zip(vv,V))}
    g=lambda f:f.subs(sub)
    gP=[sp.diff(P,x) for x in X]; D=[[sp.diff(V[i],X[j]) for j in range(n)] for i in range(n)]
    dV=sum(D[i][i] for i in range(n)); s=t-e; Pt=sp.diff(P,t)
    PhP=sp.diff(Phi,pp); PhV=[sp.diff(Phi,v) for v in vv]
    X0=sum(g(PhV[i])*gP[i] for i in range(n))-g(PhP)*dV
    Xv=[Pt*g(PhV[i])-g(PhP)*gP[i] for i in range(n)]
    DVv=[sum(D[i][j]*V[j] for j in range(n)) for i in range(n)]
    Y=[-g(Psi)*(V[i]*dV-DVv[i]) for i in range(n)]
    lhs_b=g(sp.diff(Phi,pp,2))*(sum(a*a for a in gP)-Pt*dV)
    lhs_b+=sum(g(sp.diff(Phi,vv[i],vv[j]))*(gP[i]*gP[j]-Pt*D[i][j]) for i in range(n) for j in range(n))
    lhs_b+=sum(g(sp.diff(PhP,vv[i]))*(sum(D[i][j]*gP[j] for j in range(n))-dV*gP[i]) for i in range(n))
    lhs_b-=g(Psi)*(dV**2-sum(D[i][j]**2 for i in range(n) for j in range(n)))
    gPs=[sp.diff(g(Psi),x) for x in X]
    lhs_b-=sum(gPs[i]*(V[i]*dV-DVv[i]) for i in range(n))
    I=g(PhP)*Q-g(h)*(Q-s*S)-s*Q*(g(sp.diff(h,pp))*Pt+sum(g(sp.diff(h,vv[i]))*gP[i] for i in range(n)))+s*lhs_b
    rhs=-sp.diff(g(Phi),t)+sp.diff(s*(X0-Q*g(h)),t)+sum(sp.diff(s*(Y[i]-Xv[i]),X[i]) for i in range(n))
    ok=True
    for _ in range(4):
        pt={v:sp.Rational(random.randint(-9,9),7) for v in list(allv)+[e]}
        ok&=sp.simplify((I-rhs).subs(pt))==0
    return ok
print("Lemma 3 exact, n=2:",[test_identity(2) for _ in range(3)]," n=3:",[test_identity(3) for _ in range(2)])
def lemma2(n,m,trials):
    rng=np.random.default_rng(3); worst=np.full(4,np.inf)
    ls=np.linspace(-14,16,6001); s=np.exp(ls); w=s*(ls[1]-ls[0])
    for _ in range(trials):
        k=rng.integers(1,5); c=rng.normal(size=(k,n))*rng.choice([.3,1,4]); a=np.exp(rng.normal(size=k)*2); v=np.exp(rng.normal(size=k)*1.5)
        x=rng.normal(size=n)*rng.choice([.3,1,4]); t=np.exp(rng.normal()*1.2)
        # u = sum a_j (4 pi (s+v_j))^{-n/2} exp(-|x-c_j|^2/(4(s+v_j)))
        sv=s[None,:]+v[:,None]; d=x[None,:]-c
        lg=np.log(a)[:,None]-n/2*np.log(4*np.pi*sv)-(d**2).sum(1)[:,None]/(4*sv)
        e=np.exp(lg-lg.max(0)); u=e.sum(0); lu=np.log(u)+lg.max(0)
        gu=-(e[:,None,:]*d[:,:,None]/(2*sv[:,None,:])).sum(0)/u          # grad u/u  (n,S)
        H=(e[:,None,None,:]*(d[:,:,None,None]*d[:,None,:,None]/(4*sv[:,None,None,:]**2))).sum(0)/u-np.eye(n)[:,:,None]*(e/(2*sv)).sum(0)/u
        kk=.5*t*s**-1.5*np.exp(-t*t/(4*s)); gg=s**-.5*np.exp(-t*t/(4*s)); dk=kk*(1/t-t/(2*s))
        um=np.exp(m*lu-(m*lu).max())
        I=lambda f:(f*w).sum(-1)
        P=I(kk*um); Pt=I(dk*um); gP=I(kk*um*m*gu)
        D2=m*H+m*(m-1)*gu[:,None,:]*gu[None,:,:]
        D=-I(gg*um*D2); Q=I(gg*um*m*(m-1)*(gu**2).sum(0)); S=I(kk*um*m*(m-1)*(gu**2).sum(0))
        TT=t*Pt/P; p=t*gP/P; DD=t*D/P; ka=t*Q/P; SS=t*t*S/P; qq=1/m
        assert abs(ka+TT+np.trace(DD))<1e-6*(1+abs(ka)+abs(TT)), (ka,TT,np.trace(DD))
        worst=np.minimum(worst,[1-TT, m-np.linalg.eigvalsh(DD)[-1], m*n+TT-qq*ka/(1-qq), SS-(1-qq)*(p @ p)])
    return worst
for n,m in ((2,2),(3,2),(2,3),(1,2)): print("Lemma 2 minima (1-T, m-maxeig D, mn+T-q kappa/(1-q), S-(1-q)|p|^2), n,m=",n,m,np.round(lemma2(n,m,1500),5))
