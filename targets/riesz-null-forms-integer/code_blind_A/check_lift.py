# Curated by Paata Ivanisvili
# numerical check of Proposition 6.2: B' = B_* for s', lifted with 0<j<1 (m=2); cyclic sum should be 4 pi kap_j h_j(1)^2 p_{s'-j}
import numpy as np, sys
from scipy.special import gamma
def Bstar(P,Q,R,s):
    a=(s+1)/2; sy=lambda al,be,ga: .5*(P**al*Q**be+P**be*Q**al)*R**ga
    return .5*(sy(1-a,0,-a)+sy(-a,0,1-a)-sy(1,-a,-a))+(sy(-a,0,1-a)-sy(-a,1-a,0))/(2*(a-1))
def p_s(P,Q,R,s):
    a=(s+1)/2; return .5*((P+Q-R)*(P*Q)**-a+(P+R-Q)*(P*R)**-a+(Q+R-P)*(Q*R)**-a)
gx,gw=np.polynomial.legendre.leggauss(6)
def panels(e): a,b=e[:-1,None],e[1:,None]; return ((b-a)/2*gx+(a+b)/2).ravel(),((b-a)/2*gw).ravel()
def lifted(P,Q,R,s1,j,nr=34):
    kap=-np.sqrt(np.pi)*gamma((j-1)/2)/gamma(j/2)
    xi,wx=panels(np.linspace(-26/j*0.5,9,nr)); r=np.exp(xi); wr=wx*r**j
    v,wv=panels(np.concatenate([[0],np.geomspace(1e-3,np.pi/2,10)])); sv=np.sin(v)**(j-2)*wv*2
    tot=0.0
    for r1,w1 in zip(r,wr):
        A=P+r1*r1; Bq=Q+r*r; 
        f=lambda c: Bstar(A,Bq[:,None],R+r1*r1+(r*r)[:,None]-2*r1*r[:,None]*c,s1)
        g0=(f(np.array([1.0]))+f(np.array([-1.0])))[:,0]
        gv=f(np.cos(v)[None,:])+f(-np.cos(v)[None,:])
        J=((g0[:,None]-gv)*sv).sum(axis=1)+kap*g0
        tot+=w1*(wr*J).sum()
    return 2*np.pi*tot
if __name__=="__main__":
    rng=np.random.default_rng(1)
    for s1,j in ((3.0,0.5),(4.0,0.7),(3.5,0.25)):
        kap=-np.sqrt(np.pi)*gamma((j-1)/2)/gamma(j/2); h1=.5*gamma(j/2)*gamma((s1+1-j)/2)/gamma((s1+1)/2); c=4*np.pi*kap*h1**2
        for _ in range(2):
            y,z=rng.normal(size=2),rng.normal(size=2); P,Q,R=y@y,z@z,(y-z)@(y-z)
            L=[lifted(P,Q,R,s1,j),lifted(P,R,Q,s1,j),lifted(Q,R,P,s1,j)]
            print(f"s'={s1} j={j}: cyclic sum {sum(L):.6f}  predicted {c*p_s(P,Q,R,s1-j):.6f}   terms {[round(x,4) for x in L]}")
