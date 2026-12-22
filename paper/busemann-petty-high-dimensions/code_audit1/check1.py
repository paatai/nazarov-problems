# Curated by Paata Ivanisvili
"""Independent checks for audit 1 (evidence, no proof). No code of the paper's folder is used.
(1) mu_k = p_k(0), (2.2), (2.3), the kernel identity (4.3) by quadrature for the function J, positivity and size of b_j
(2) (4.5) and the derivative bounds of Lemma 4.2 (largest quotient, for a range of n: it must stay bounded)
(3) Lemma 5.1 on random polytopes and smooth bodies in R^3, R^5 (gradients by the explicit vertex / facet)
(4) (7.4) for random pairs: X in general position, X' near X or far from X
(5) Lemma 4.4: the algebraic identities for the forms N, V, q-hat and (4.7) with a random traceless symmetric tensor
(6) Lemma 7.1, scalar inequalities; second-order quotient of Remark 7.3(c) from the exact second variations"""
import numpy as np, itertools
from math import lgamma, exp
from scipy.integrate import quad
from scipy.special import eval_gegenbauer as geg
from scipy.spatial import ConvexHull
rng=np.random.default_rng(11)
def p(k,n,t): return geg(k,(n-2)/2,t)/geg(k,(n-2)/2,1.)
def mu(k,n):
    v=1.
    for i in range(k//2): v*=-(2*i+1)/(n-1+2*i)
    return v
nu=lambda k,n:k*(k+n-2)
print('Curated by Paata Ivanisvili')
e=0; e3=0
for n in (8,15,40):
    w=lambda t:(1-t*t)**((n-3)/2); Z=quad(w,-1,1)[0]; cn=1/(quad(lambda t:w(t)/np.sqrt(1-t*t),-1,1)[0]/Z)
    J=lambda t:cn*(1-t*t)**-1.5*((n-3)*t*t-1)
    for k in (2,4,6,8,10):
        e=max(e,abs(p(k,n,0.)/mu(k,n)-1)); v=quad(lambda t:J(t)*p(k,n,t)*w(t),-1,1,epsabs=1e-15,limit=400)[0]/Z; e3=max(e3,abs(v/(nu(k,n)*mu(k,n)**2)-1))
print('(1) max rel. error: mu_k %.1e, nu_k mu_k^2 = int J p_k dpi %.1e'%(e,e3))
def bj(n,Jm):
    a=np.cumprod(np.r_[1,1+1/(2*np.arange(1,Jm+1))]); cn=exp(lgamma(n/2)+lgamma((n-2)/2)-2*lgamma((n-1)/2)); cn=1/(exp(lgamma(n/2)+lgamma((n-2)/2)-2*lgamma((n-1)/2))); return cn*((n-3)*a[:-1]-a[1:]),cn       # c_n = Gamma((n-1)/2)^2/(Gamma(n/2)Gamma((n-2)/2))
for n in (8,40): b,cn=bj(n,4000); j=np.arange(1,4001); t=.6; print('    n=%d: b_j>0 %s, max b_j/(n sqrt j) %.3f, series-J at t=.6: %.1e'%(n,(b>0).all(),(b/(n*np.sqrt(j))).max(),(-cn+(b*t**(2*j)).sum())-cn*(1-t*t)**-1.5*((n-3)*t*t-1)))
q=[]
for n in (20,200,2000):
    b,_=bj(n,60000); j=np.arange(1,60001.)
    for m in (1,3,4):
        for l in (1,2):
            c=b*(4*j*j*n)**(l-1); c[:m-1]=0
            for i in (0,1,2):
                f=np.ones_like(j)
                for s in range(i): f*=2*j-s
                for t in (.05,.3,.7,.9,.97): q.append(((c*f*t**(2*j-i))[m-1:].sum()/(n**l*t**(2*m-i)*(1-t*t)**-6),n,m,l,i,t))
print('(2) largest quotient in Lemma 4.2 for n=20,200,2000:',[round(max(x[0] for x in q if x[1]==n),1) for n in (20,200,2000)],'(bounded, for m<=4)')
worst=9.
for n in (3,5):
    for rep in range(120):
        P=rng.normal(size=(rng.integers(n+1,4*n),n))*np.exp(rng.normal(size=n)); P=np.r_[P,-P]; H=ConvexHull(P); F=H.equations[:,:-1]/(-H.equations[:,-1:])
        U=rng.normal(size=(400,n)); U/=np.linalg.norm(U,axis=1)[:,None]; x=P[(P@U.T).argmax(0)]; y=F[(F@U.T).argmax(0)]; h=(x*U).sum(1); g=(y*U).sum(1); gpsi=x/h[:,None]-U; gphi=-(y/g[:,None]-U); worst=min(worst,((gpsi*gphi).sum(1)-(1-1/(h*g))).min())     # e^{-(psi-phi)} = rho/h = 1/(g h)
print('(3) min of <grad psi,grad phi>-(1-e^{-(psi-phi)}): %.1e (>= 0)'%worst)
def Pser(m,n,l,N=3000): b,_=bj(n,N); j=np.arange(1,N+1.); c=b*(4*j*j*n)**(l-1); c[:m-1]=0; return c,j
mx=0
for n in (10,40,150):
    for m,l in ((3,1),(4,2)):
        c,j=Pser(m,n,l)
        def ev(t,i):
            t=np.abs(t); f=np.ones_like(j)
            for s in range(i): f=f*(2*j-s)
            return (c*f*np.exp((2*j-i)*np.log(np.maximum(t,1e-300)))).sum()
        for rep in range(400):
            def pair(): X=rng.normal(size=n)*rng.choice([1,.3]); s=rng.choice([.01,.3,1.,3.,20.]); return X,X+s*rng.normal(size=n)/np.sqrt(n)
            X,X1=pair(); Y,Y1=pair() if rng.random()<.7 else (X+.5*rng.normal(size=n),X1+.5*rng.normal(size=n)); N=np.linalg.norm; T=lambda a,b_:a@b_/N(a)/N(b_); g=lambda a,b_: ev(T(a,b_),0)/N(a)/N(b_); D=g(X,Y)-g(X1,Y)-g(X,Y1)+g(X1,Y1); ts=max(abs(T(a,b_)) for a in (X,X1) for b_ in (Y,Y1)); z,z1=min(1,N(X-X1)),min(1,N(Y-Y1)); al,be=1/N(X)+1/N(X1),1/N(Y)+1/N(Y1); p0,p1,p2=ev(ts,0),ev(ts,1),ev(ts,2); W=al*be*(p0+(al+be)*(p0+p1)+al*be*(p0+p1+p2)); mx=max(mx,abs(D)/(z*z1*W))
print('(4) largest |D|/(zeta zeta\' W) in (7.4): %.3f'%mx)
n=5; q=rng.normal(size=(n,)*4); q=sum(np.transpose(q,s) for s in itertools.permutations(range(4)))/24
I=np.eye(n)
def sym(A): return sum(np.transpose(A,s) for s in itertools.permutations(range(4)))/24
def trfree(q):     # subtract sym(I x B)+c sym(I x I) so that all traces vanish (least squares over symmetric B)
    basis=[]
    for i in range(n):
        for k in range(i,n): B=np.zeros((n,n)); B[i,k]=B[k,i]=1; basis.append(sym(np.einsum('ij,kl->ijkl',I,B)))
    M=np.array([np.einsum('iikl->kl',b).ravel() for b in basis]).T; c=np.linalg.lstsq(M,np.einsum('iikl->kl',q).ravel(),rcond=None)[0]; return q-sum(a*b for a,b in zip(c,basis))
q=trfree(q); G=rng.normal(size=(400000,n)); Q=np.einsum('ijkl,ai,aj,ak,al->a',q,G[:100000],G[:100000],G[:100000],G[:100000],optimize=True)
x=rng.normal(size=n); Nf=lambda x:np.sqrt((np.einsum('ijkl,i,j->kl',q,x,x)**2).sum()); Vf=lambda x:np.sqrt((np.einsum('ijkl,i,j,k->l',q,x,x,x)**2).sum()); qh=lambda x:(np.einsum('ijkl,i->jkl',q,x)**2).sum()
def grad(f,x,h=1e-5): return np.array([(f(x+h*u)-f(x-h*u))/(2*h) for u in I])
s1=sum((grad(lambda y,k=k,l=l:np.einsum('ij,i,j',q[:,:,k,l],y,y),x)**2).sum() for k in range(n) for l in range(n))/(4*qh(x)); s2=sum((grad(lambda y,i=i:np.einsum('jkl,j,k,l',q[i],y,y,y),x)**2).sum() for i in range(n))/(9*Nf(x)**2)
f=lambda y:np.einsum('ijkl,i,j,k,l',q,y,y,y,y); R=np.linalg.norm(x); lhs=(grad(lambda y:f(y)*np.linalg.norm(y)**-3,x)**2).sum(); rhs=R**-6*(grad(f,x)**2).sum()-(24-9)*R**-8*f(x)**2
print('(5) traces %.1e; E Q(g)^2/(24|q|^2) = %.3f (Monte Carlo); sum|grad P_kl|^2/(4 qhat) = %.6f; sum|grad V_i|^2/(9N^2) = %.6f; (4.7) quotient %.6f'%(abs(np.einsum('iikl->kl',q)).max(),(Q**2).mean()/(24*(q**2).sum()),s1,s2,lhs/rhs))
la=np.r_[np.exp(np.linspace(-12,6,20001))]; r=(la-1-np.log(la))/np.maximum(np.minimum((la-1)**2,abs(la-1)),1e-300); print('(6) min of (l-1-log l)/min((l-1)^2,|l-1|) on (e^-12,e^6): %.3f'%r[abs(la-1)>1e-3].min(),'; n(e^{2/n}-1)<=4 for n=3: %s'%(3*(np.exp(2/3)-1)<=4))
for n in (3,7,50):
    c=(n-1)*mu(4,n); d1=n/2*(nu(4,n)-2*n)*c*c; d2=n/2*(nu(4,n)-(n-1))*(1+c)**2; print('    n=%d: quotient of second variations %.8f, 6/((n+3)(n+4)) = %.8f'%(n,d1/d2,6/((n+3)*(n+4))))
