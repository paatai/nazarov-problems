# Independent numerical check of Theorems 1-4, 6(a) and Lemma 2.1 for bodies of revolution (floating point; no proof depends on it).
# f = rho_K^(n-k) as a function of t = cos(angle with the axis); operators act by their multipliers on Gegenbauer polynomials.
import numpy as np
from scipy.special import roots_gegenbauer, gammaln
rng=np.random.default_rng(4)
def setup(n,L=160,Q=700):
    a=(n-2)/2; t,w=roots_gegenbauer(Q,a); w=w/w.sum()
    P=np.zeros((2*L+1,Q)); P[0]=1; P[1]=2*a*t                       # Gegenbauer recurrence, then normalisation in L^2(sigma)
    for l in range(2,2*L+1): P[l]=(2*t*(l+a-1)*P[l-1]-(l+2*a-2)*P[l-2])/l
    P=P[::2]; P=P/np.sqrt((P**2*w).sum(1))[:,None]; return t,w,P
def mult(n,k,L):
    m=np.ones(L+1)
    for j in range(1,L+1): m[j]=-m[j-1]*(2*(j-1)+k)/(2*(j-1)+n-k)
    return m
def ap(P,w,m,f): return P.T@(m*(P@(w*f)))
bad=0; ext={}
for n,k in ((5,2),(7,3),(8,3),(7,2),(3,1),(4,.7)):
    L=160; t,w,P=setup(n,L); mk=mult(n,k,L); p,q=n/(n-k),n/k; N=lambda f,r:(w*np.abs(f)**r).sum()**(1/r)
    # Lemma 2.1: m_j^2 < gamma_{2j}
    s=k/n; g=1.0; ok=True
    for l in range(1,2*L+1):
        g*=(l-1+k-s)/(l-1+n-k-1+s)
        if l%2==0: ok&=mk[l//2]**2<g
    r=[-9]*6
    for it in range(1500):
        h=1+rng.random()*3*np.exp(-(np.abs(t)-rng.random())**2/(2*rng.uniform(.06,.6)**2))
        if rng.random()<.5: h=h*(1+rng.uniform(-.7,3)*t**2)
        f=(h/((w*h**(n/(n-k))).sum()**((n-k)/n)))                    # ||f||_p=1
        rho=f**(1/(n-k)); lf=ap(P,w,mk,f); R=N(lf,q)
        r[4]=max(r[4],R-1)
        be=n-2*k
        if 0<be<2:
            G=ap(P,w,mult(n,-be,L),f*f); r[0]=max(r[0],2*n*np.log(R)+be*np.log((w*G**(-n/be)).sum()))
        # Theorem 2: minimum over diagonal A=diag(a^(n-1),1/a,...) in SL(n)
        best=9e9
        for la in np.linspace(-.25,.25,201):
            A2=np.exp(2*la*(n-1))*t**2+np.exp(-2*la)*(1-t**2); best=min(best,(w*rho**(2*n-2*k)*A2**((n-2*k)/2)).sum())
        r[1]=max(r[1],2*np.log(R)-np.log(best))
        m=n-2*k; fm=ap(P,w,mult(n,m,L),lf**2); r[2]=max(r[2],np.log((w*np.abs(fm)**(n/m)).sum()))
        # Theorem 4(b), d(K) bounded from above by one candidate (the ellipsoid of the isotropic position)
        a1=(w*rho**(n+2)*t**2).sum()*n; a2=(w*rho**(n+2)*(1-t**2)).sum()*n/(n-1); LL=(a1*a2**(n-1))**(1/n)
        c1,c2=(a1/LL),(a2/LL); E=(t**2/c1+(1-t**2)/c2)**(-n/2); d=(w*np.abs(rho**n-E)).sum(); r[3]=max(r[3],d*d-4*n*n/(n+2)*(LL-1))
        # Theorem 6(a)
        T=np.sign(lf)*np.abs(lf)**(q-1); R2=N(ap(P,w,mk,T),q)/N(T,p); r[5]=max(r[5],np.log(R/R2))
    print('(n,k)=(%g,%g): m_j^2<gamma: %s; maxima (all should be <=0): Thm1 %.2e, Thm2 %.2e, Thm3 %.2e, Thm4(b) %.2e, R-1 (conjecture) %.2e, Thm6(a) %.2e'%(n,k,ok,*r),flush=True)
