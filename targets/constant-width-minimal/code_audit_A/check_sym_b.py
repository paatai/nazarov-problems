# Audit of Lemma 7 and of the rate of M_n (constructor_A_symmetric.md).  Evidence only.
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.linalg import solveh_banded
from scipy.special import gammaln, logsumexp
lk=lambda n:n/2*np.log(np.pi)-gammaln(n/2+1)
# (1) r_0
f=lambda b:-(.5*((4-(b+2**.5)**2)**(1/3)+b**(2/3))**1.5)
r=minimize_scalar(f,bounds=(1e-6,2-2**.5-1e-9),method='bounded',options={'xatol':1e-13}); b0=r.x; r0=-r.fun; a0=(4-(b0+2**.5)**2)**.5
print('(1) r_0 = %.10f at (a,b)=(%.5f,%.5f), lambda=%.4f; root of 8x^6-76x^4+54x^2+1: %.10f'%(r0,a0,b0,a0**(2/3)/(a0**(2/3)+b0**(2/3)),min(np.sqrt(t.real) for t in np.roots([8,-76,54,1]) if t.real>0)))
def beta(al):            # least beta with T_{al,beta} containing A: al(beta+sqrt2) >= 2 hypot(al,beta)
    h=lambda be:al*(be+2**.5)-2*np.hypot(al,be); bm=al*al/np.sqrt(4-al*al) if al<2 else 50.; return brentq(h,0,bm) if h(bm)>0 else 50.
s=minimize_scalar(lambda al:np.hypot(al,beta(al)),bounds=(1.42,1.99),method='bounded',options={'xatol':1e-13}).fun; print('    half of the least hypotenuse s/2 = %.10f'%(s/2))
# (2) maximal product of gaps: maximize sum log gaps - (p|x_+|^2+q|x_-|^2)/2 by Newton (concave), then match the constraint
def solve(n,p,q,x=None):
    if x is None: x=np.linspace(-1.5,1.5,n)*np.sqrt(3./max(p,q)*1.) 
    for it in range(400):
        w=np.where(x>0,p,q); g=np.diff(x); u=1/g; gr=-w*x; gr[1:]+=u; gr[:-1]-=u
        d=w.copy(); d[1:]+=u*u; d[:-1]+=u*u; ab=np.zeros((2,n)); ab[1]=d; ab[0,1:]=-u*u
        st=solveh_banded(ab,gr); t=1.; dec=gr@st
        E=lambda y:np.log(np.diff(y)).sum()-.5*(np.where(y>0,p,q)*y*y).sum() if (np.diff(y)>0).all() else -np.inf
        E0=E(x)
        while E(x+t*st)<E0+.25*t*dec and t>1e-14: t/=2
        x=x+t*st
        if dec<1e-20*n: break
    return x
def maxgap(n,kind):
    if kind=='ball': x=solve(n,1.,1.); x=x/np.linalg.norm(x); return np.log(np.diff(x)).sum(),x
    def rat(k):
        x=solve(n,1.,k); A=np.linalg.norm(x[x>0]); B=np.linalg.norm(x[x<0])        # scale c with (cA)^2+(cB+sqrt2)^2=4
        c=(-2*2**.5*B+np.sqrt(8*B*B+8*(A*A+B*B)))/(2*(A*A+B*B)); return x*c,1+2**.5/(c*B)
    k=brentq(lambda lk_:np.log(rat(np.exp(lk_))[1])-lk_,np.log(1.5),np.log(80.),xtol=1e-11); x=rat(np.exp(k))[0]; return np.log(np.diff(x)).sum(),x
def volM(n):             # exact volume by one-dimensional integrals: vol = 2^{-n} sum_k C(n,k) Om_k Om_{n-k} iint_A k(n-k)a^{k-1}b^{n-k-1}
    t=(np.arange(40000)+.5)/40000*(2-2**.5); h=t[1]-t[0]; la=.5*np.log(4-(t+2**.5)**2); lt=np.log(t); T=[n/2*np.log(2)+lk(n)]
    for k in range(0,n):  # int_0^{2-sqrt2} (n-k) b^{n-k-1} a(b)^k db
        T.append(gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)+lk(k)+lk(n-k)+np.log(n-k)+np.log(h)+logsumexp((n-k-1)*lt+k*la))
    return logsumexp(T)-n*np.log(2)
print('(2) n, [e^n n! Phi / kappa_n]^(1/n) for the ball and for M_n, exact (Vol M_n/kappa_n)^(1/n)')
for n in (3,10,30,100,300,1000,3000):
    eb,_=maxgap(n,'ball'); em,x=maxgap(n,'M'); c=n+gammaln(n+1)-lk(n)
    print('   %5d  %.5f  %.5f  %s'%(n,np.exp((c+eb)/n),np.exp((c+em)/n),'%.5f'%np.exp((volM(n)-lk(n))/n) if n<=1000 else ''),' |x_+|=%.4f |x_-|=%.4f share of positive %.4f'%(np.linalg.norm(x[x>0]),np.linalg.norm(x[x<0]),(x>0).mean()),flush=True)
# (3) Phi(U_n)=Phi(M_{n+1}); upper bound of Lemma 7 for K'=U_n+[-1,1]e: the volume radius of U_n from it
for n in (100,1000):
    em,_=maxgap(n+1,'M'); up=np.log(2*2**.5*1.25)+(n)+em+gammaln(n+2)-np.log(2); print('(3) n=%d: upper bound of Lemma 7 for the radius of U_n: %.5f'%(n,np.exp((up-lk(n))/n)))
