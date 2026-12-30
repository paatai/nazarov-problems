# Curated by Paata Ivanisvili
# Audit check 5: attempts to refute the lower bound in Theorem 1.5(a): minimise H_W/(2^-m||(S^N-1)^m al||^2+||al||_{2m+2}^{2m+2}/(m+1)) over
# finitely supported complex al with sup norm <= delta (exact gradient by reverse mode through the transfer matrices).
import numpy as np, sys
from math import comb
from scipy.optimize import minimize
def setup(N,m,K,delta,npts):
    th=2*np.pi*(np.arange(npts)+0.5)/npts; z=np.exp(1j*th); W=(1-np.cos(N*th))**m/npts
    co=np.array([(-1)**(m-i)*comb(m,i) for i in range(m+1)],float)
    def fun(y):
        c=y[:K]+1j*y[K:]; ab=np.sqrt(1+abs(c)**2); al=delta*c/ab            # |al|<delta
        # forward from the right: (b,a)=prod M_n (0,1)
        B=[np.zeros(npts,complex)]; A=[np.ones(npts,complex)]; r=1/np.sqrt(1-abs(al)**2)
        for n in range(K-1,-1,-1):
            b,a=B[-1],A[-1]; B.append(r[n]*(z*b+al[n]*a)); A.append(r[n]*(np.conj(al[n])*z*b+a))
        a=A[-1]; H=np.sum(W*np.log(abs(a)**2))
        # reverse: dH = 2 Re sum W conj(1/ conj a)... use adjoint row vector (lb,la) with dH=2Re sum(lb dB+la dA)
        la=W/a; lb=np.zeros(npts,complex); g=np.zeros(K,complex)            # g = dH/d(conj al)-type gradient: dH=2Re(conj(g) d al)
        for i,n in enumerate(range(0,K)):
            b,aa=B[K-1-n],A[K-1-n]
            # new_b=r(z b+al a), new_a=r(conj(al) z b + a), r depends on |al|^2: dr=r^3 Re(conj(al) d al)
            nb,na=B[K-n],A[K-n]
            s=np.sum(lb*nb+la*na)*r[n]**2; g1=np.sum(lb*r[n]*aa); g2=np.sum(la*r[n]*z*b)
            g[n]=np.conj(g1)+g2+al[n]*np.real(s)
            lb,la=r[n]*(lb*z+la*np.conj(al[n])*z),r[n]*(lb*al[n]+la)
        ext=np.concatenate([np.zeros(N*m),al,np.zeros(N*m)]); d=sum(co[i]*ext[N*i:len(ext)-N*m+N*i] for i in range(m+1))
        Q=np.sum(abs(d)**2); L=np.sum(abs(al)**(2*m+2))
        gd=np.zeros(len(ext),complex)
        for i in range(m+1): gd[N*i:len(ext)-N*m+N*i]+=co[i]*d
        gN=2.0**-m*gd[N*m:N*m+K]+abs(al)**(2*m)*al
        Q*=2.0**-m; L/=(m+1); R=H/(Q+L); G=(g-R*gN)/(Q+L)                                            # dR=2Re(conj(G) d al)
        # chain rule al=delta c/sqrt(1+|c|^2)
        dc=delta*(G/ab-c*np.real(np.conj(c)*G)/ab**3)
        return R,np.concatenate([2*np.real(dc),2*np.imag(dc)]),H,Q,L
    return fun
rng=np.random.default_rng(5)
if len(sys.argv)>1:                                                           # gradient test
    f=setup(2,2,12,.4,256); y=rng.normal(size=24); R,G,*_=f(y); e=1e-6
    print("gradient test",max(abs((f(y+e*v)[0]-f(y-e*v)[0])/(2*e)-G@v) for v in np.eye(24)))
for N,m,K,delta in [(1,2,60,.3),(1,3,60,.3),(1,4,60,.4),(2,2,60,.3),(2,3,60,.3),(3,3,66,.4)]:
    f=setup(N,m,K,delta,4*K*2); best=9
    for trial in range(5):
        n=np.arange(K); y=np.zeros(2*K)
        c=sum(np.exp(-2j*np.pi*k/N*n)*(rng.normal()+1j*rng.normal())*np.exp(-((n-K*rng.uniform(.3,.7))/(K*rng.uniform(.08,.3)))**2+1j*rng.normal()*0.15*n) for k in range(N))
        y[:K],y[K:]=c.real,c.imag
        res=minimize(lambda y:f(y)[:2],y,jac=True,method='L-BFGS-B',options=dict(maxiter=250,maxfun=300))
        R,_,H,Q,L=f(res.x)
        if R<best: best=R; info=(H,Q,L)
    print(f" N={N} m={m} K={K} delta={delta}: smallest ratio found {best:.5f}  (H={info[0]:.3e}, quadratic {info[1]:.3e}, l^(2m+2) {info[2]:.3e}); denominator has the weights 2^-m and 1/(m+1)")
