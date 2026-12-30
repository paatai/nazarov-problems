# Curated by Paata Ivanisvili
# Theorem 1.7 (J = 2; rho is fixed first, then lambda << rho^2): the construction of the proof carried out numerically, and an independent check of the resulting measure.
import numpy as np
z=np.array([0.0,1.0+0.3j]); m=np.array([1.0,2.0]); om=np.exp(2j*np.pi/3); J=2
def run(rho,lam,Mc,N=4000):
    p=np.array([z[j]+rho*om**q for j in range(J) for q in range(3)])
    h=lambda x,skip=-1: np.prod([(1-lam**2/(x-pk)**2)**-0.5 for i,pk in enumerate(p) if i!=skip],axis=0)      # rho_0/rho_lambda (off the cuts)
    s=np.concatenate([p,z])
    def F(x,c): return h(x)*sum(cb/(x-sb) for cb,sb in zip(c,s))
    cz=m/np.array([h(zj) for zj in z])
    th=2*np.pi*(np.arange(256)+.5)/256; circ=2.5*lam*np.exp(1j*th)
    A=np.array([[np.mean(h(p[k]+circ)/(p[k]+circ-sb)*circ) for sb in s] for k in range(6)])               # a = A c
    def coef(a): return np.concatenate([np.linalg.solve(A[:,:6],a-A[:,6:] @ cz),cz])
    dh=np.array([(h(zj+1e-5)-h(zj-1e-5))/2e-5 for zj in z])
    def e(a):
        c=coef(a); return np.array([dh[j]*c[6+j]+h(z[j])*sum(c[b]/(z[j]-s[b]) for b in range(8) if b!=6+j) for j in range(J)])
    a=rho*Mc*np.ones(6)
    for _ in range(30):
        r=e(a); r=np.concatenate([r.real,r.imag]); D=np.array([(e(a+1e-7*v)-e(a-1e-7*v))/2e-7 for v in np.eye(6)]).T; D=np.concatenate([D.real,D.imag])
        a=a-np.linalg.lstsq(D,r,rcond=None)[0]
    c=coef(a)
    pts,wts=[],[]
    for k in range(6):                                              # arcs gamma_k: I(w) = s in (0,pi)
        def G(w):
            u=lam*np.cos(w); x=p[k]+u; reg=sum(cb/(x-sb) for b,(cb,sb) in enumerate(zip(c,s)) if b!=k)
            return h(x,k)*(c[k]+u*reg)                              # F = G_k ((z-p_k)^2-lam^2)^{-1/2}
        gl,gw=np.polynomial.legendre.leggauss(24)
        I=lambda w: np.array([np.sum(gw*G(wi*(gl+1)/2))*wi/2 for wi in np.atleast_1d(w)])/a[k]
        ss=np.pi*(np.arange(N)+.5)/N; w=ss.astype(complex)
        for _ in range(12): w=w-(I(w)-ss)*a[k]/np.array([G(wi) for wi in w])
        assert abs(I(np.array([np.pi+0j]))[0]-np.pi)<1e-6
        pts.append(p[k]+lam*np.cos(w)); wts.append(np.full(N,a[k]/N))
    P=np.concatenate(pts); W=np.concatenate(wts)
    at=[m[1-j]/(z[j]-z[1-j])+np.sum(W/(z[j]-P)) for j in range(J)]
    on=[]                                                           # principal value: midpoint rule with the second-order term of the own cell
    for i in np.concatenate([np.arange(k*N+N//7,(k+1)*N,N//5) for k in range(6)]):
        d=P[i]-P; d[i]=1; q=W/d; d1=(P[i+1]-P[i-1])/2; d2=P[i+1]-2*P[i]+P[i-1]; q[i]=W[i]*d2/(2*d1**2); on.append(np.sum(m/(P[i]-z))+q.sum())
    print('rho=%g lambda=%g: a_k ='%(rho,lam),np.round(a,5),' sum %.4f'%a.sum()); print('   field at the atoms',np.abs(at),'  max |field| on the arcs %.1e (typical size of the parts %.1e)'%(max(abs(np.array(on))),np.max(W)*N/lam), ' max |Im w| on the arcs %.2f'%max(abs(((pt-p[k])/lam).imag).max() for k,pt in enumerate(pts)))
run(0.05,2e-4,3.0); run(0.02,3e-5,3.0)
