# Curated by Paata Ivanisvili
# Hostile audit 2 of N027 (b): Lemma 5 of constructor_A.md. J(s)>=0 for the values A(d) used in my test, and random tests of (8.5) itself.
import numpy as np
rng=np.random.default_rng(3)
def phi(x,A): return x*np.log(x)-x+1+A*(x-1-np.log(x))
def dphi(x,A): return np.log(x)+A*(1-1/x)
def ps(w,A): return w-1-np.log(w)+A*(np.log(w)-1+1/w)
for d,A in ((1,0.),(2,0.),(3,0.5),(3,0.)):
    N=2**d; Kd=(N-1)/np.log(N); s=1+np.exp(np.linspace(-9,12,400001)); x=s*s
    J=phi(x,A)/N-phi(1+(x-1)/N,A)-np.log(N)/N*(s-1)**2; rel=(J/((s-1)**2)).min()
    x=1+np.exp(rng.uniform(-6,25,2000000)); w=1+np.exp(rng.uniform(-6,25,2000000)); ok=Kd*ps(w,A)<=(np.sqrt(x)-1)**2; x,w=x[ok],w[ok]; xi=1+(w-1)*rng.uniform(0,1,x.size)**rng.choice([1,8,40],x.size)
    L=phi(x,A)/N+(1-1/N)*phi(xi,A)-phi(x/N+(1-1/N)*xi,A); R=(1-1/N)*(phi(xi,A)-phi(w,A)-dphi(w,A)*(xi-w)); print("d",d,"A",A,"min J(s)/(s-1)^2 = %.3e"%rel,"tests",x.size,"min (LHS-RHS)/(1+x) = %.3e"%((L-R)/(1+x)).min())
    for f in (0.9,):
        ok=f*Kd*ps(w,A)<=(np.sqrt(x)-1)**2; w2=w.copy()
        # with a smaller constant 0.9 K_d the admissible range of w is larger: look for a violation
        xx=np.exp(np.linspace(2,40,2000)); lo=np.ones_like(xx); hi=xx*3
        for _ in range(100):
            md=(lo+hi)/2; t=f*Kd*ps(md,A)<=(np.sqrt(xx)-1)**2; lo=np.where(t,md,lo); hi=np.where(t,hi,md)
        D=phi(xx,A)/N-(1-1/N)*ps(lo,A)-phi(1+(xx-1)/N,A); print("     with 0.9*K_d instead of K_d: min of the difference at xi=1, relative: %.3e (negative = (8.5) fails)"%(D/xx).min())
