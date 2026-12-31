# Curated by Paata Ivanisvili
# birth-death chain with constant drift, reflecting ends (exact eigenvectors), variables x_j = pi_j^{1/p} f_j; T_d = orthogonal complement of the low modes, orthonormalised with 200 digits.
# min of I_p(f)/d and of the energy (U) with C = 2(p-1)(p-2)/p^2: [E f_p N f + C E|f|^{p/2}N|f|^{p/2}]/(d E|f|^p)
import numpy as np, mpmath as mp, sys
from scipy.optimize import minimize
def lowQ(M,kq,p,K,dig):
    mp.mp.dps=dig;kq=mp.mpf(kq);b=1/mp.sqrt(kq);n=M+1;e=(mp.mpf(1)/2-mp.mpf(1)/p);cols=[]
    # rows: F_low(j)/w_j, w_j = pi_j^{1/p-1/2}, i.e. F*pi^{e}, pi_j = kq^(j-M)
    wt=[kq**((j-M)*e) for j in range(n)];cols.append([kq**(mp.mpf(j-M)/2)*wt[j] for j in range(n)])     # constant function: F = sqrt(pi)
    for k in range(1,K+1):
        th=mp.pi*k/(M+1);cols.append([(mp.sin(th*(j+1))-b*mp.sin(th*j))*wt[j] for j in range(n)])
    Q=[]
    for c in cols:
        v=c[:]
        for rep in range(2):
            for q in Q:
                s=mp.fsum(v[j]*q[j] for j in range(n));v=[v[j]-s*q[j] for j in range(n)]
        nr=mp.sqrt(mp.fsum(x*x for x in v));Q.append([x/nr for x in v])
    return np.array([[float(x) for x in q] for q in Q])
def run(M,kq,p,K,tr=5,seed=0,dig=None,C=0.):
    Q=lowQ(M,kq,p,K,dig or int(60+M*abs(.5-1/p)*np.log10(kq)*2+K*np.log10(M+1)*2));n=M+1;a=np.sqrt(kq);b=1/a;th=np.pi*(K+1)/(M+1);d=a+b-2*np.cos(th);Pj=lambda v:v-Q.T @ (Q @ v)
    r1=kq**(-1/p);r2=kq**(-(p-1)/p);h=kq**-.5;phi=lambda x:abs(x)**(p-2)*x
    def E(x):
        X=abs(x)**p;m=X.sum();u,v=x[:-1],x[1:];fu,fv=phi(u),phi(v);D=(a*X[:-1]+b*X[1:]-a*(r2*u*fv+r1*v*fu)).sum();g=np.zeros(n)
        g[:-1]+=a*p*phi(u)-a*(r2*fv+r1*v*(p-1)*abs(u)**(p-2));g[1:]+=b*p*phi(v)-a*(r2*u*(p-1)*abs(v)**(p-2)+r1*fu)
        if C:
            hu,hv=abs(u)**(p/2),abs(v)**(p/2);D+=C*(a*X[:-1]+b*X[1:]-2*a*h*hu*hv).sum();g[:-1]+=C*(a*p*phi(u)-2*a*h*hv*p/2*abs(u)**(p/2-2)*u if p>=4 else a*p*phi(u)-2*a*h*hv*p/2*np.sign(u)*abs(u)**(p/2-1));g[1:]+=C*(b*p*phi(v)-2*a*h*hu*p/2*np.sign(v)*abs(v)**(p/2-1))
        return D/m/d,(g-D/m*p*phi(x))/m/d
    def F(y):
        x=Pj(y);v,g=E(x);return v,Pj(g)
    rng=np.random.default_rng(seed);best=(9e9,None)
    for t in range(tr):
        j0=rng.uniform(0,.3*M);wd=rng.uniform(.05,.5)*M+1;y=np.exp(-((np.arange(n)-j0)/wd)**2);y=Pj(y);y/=np.abs(y).max();o=minimize(F,y,jac=True,method='L-BFGS-B',options=dict(maxiter=4000,maxfun=6000,ftol=1e-15,gtol=1e-11))
        if o.fun<best[0]:best=(o.fun,Pj(o.x))
    return best,d,M-K
if __name__=="__main__":
    p=float(sys.argv[1]);kq=float(sys.argv[2]);fr=float(sys.argv[3]);C=2*(p-1)*(p-2)/p**2 if len(sys.argv)>5 else 0.
    a=np.sqrt(kq)+1/np.sqrt(kq);lam_p=a-(kq**(.5-1/p)+kq**(1/p-.5))
    for M in [int(x) for x in sys.argv[4].split(',')]:
        K=max(int(round(fr*(M+1)))-1,0);(v,x),d,L=run(M,kq,p,K,C=C);print(f"p={p} kq={kq} M={M} low modes {K+1} d={d:.4f} levels {L}: min {'(U)' if C else 'I_p'}/d = {v:.4f}  (limit {lam_p/d:.4f})  |f| max at j={int(np.argmax(abs(x)))}",flush=True)
