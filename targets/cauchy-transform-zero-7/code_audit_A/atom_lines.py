# Curated by Paata Ivanisvili
# N054, audit of Theorem A' (text 7A2), Section 4: lines of finite sums nu_n = (atom with its full mass) + (random samples of nu_c, moved by about 0.3/n).
# Test 1 (Remark 4): F = z^{-1} ((z^2-a^2)/(z^2-b^2))^{1/2}, a = 1, b = 2: atom 0 of mass a/b = 1/2; A = {| |v|-pi/2| < pi a/(2b)}, tau(v) = -v.
# Test 2 (not balanced): F = z^{-1} ((z-a1)(z-a2)/((z-b1)(z-b2)))^{1/2}, a1 = -1, b1 = -2, a2 = 1.5, b2 = 2: C(nu) = 0 on the segments, not at 0.
import numpy as np
def setup(a1,b1,a2,b2,N=4000):
    s=np.sqrt(a1*a2/(b1*b2)); t=(np.arange(N)+.5)*np.pi/N                # atom: residue of F at 0
    X=[];D=[]
    for (p,q) in ((b1,a1),(a2,b2)):
        x=(p+q)/2-(q-p)/2*np.cos(t); w=(q-p)/2*np.sin(t)*np.pi/N
        d=np.sqrt(abs((x-a1)*(x-a2)/((x-b1)*(x-b2))))/abs(x)/np.pi; X.append(x); D.append(d*w)
    return s,X,D
def lines(x,q,v,u0=3.0):
    Z=np.exp(u0+1j*v)+(q*x).sum(); u=np.full(len(v),u0); end=np.full(len(v),np.nan+0j); act=np.ones(len(v),bool)
    phi=lambda Z: (q/(Z[:,None]-x[None,:])).sum(1); L=lambda Z: np.log(Z)+(q*np.log(1-x[None,:]/Z[:,None])).sum(1)
    for k in range(40):
        r=L(Z)-(u+1j*v); r=r.real+1j*((r.imag+np.pi)%(2*np.pi)-np.pi); Z=Z-r/phi(Z)
    n=len(x)
    for it in range(80000):
        i=np.where(act)[0]
        if len(i)==0: break
        z=Z[i]; d=abs(z[:,None]-x[None,:]); j=d.argmin(1); dm=d.min(1); f=phi(z); st=dm<2e-3/n
        end[i[st]]=x[j[st]]; act[i[st]]=False; i=i[~st]; z=z[~st]; f=f[~st]; dm=dm[~st]
        du=np.minimum(.02,.15*dm*abs(f)); z1=z-du/f; Z[i]=z-du*(1/f+1/phi(z1))/2; u[i]-=du
    return end
if __name__=="__main__":
    rng=np.random.default_rng(11)
    for name,par in (("test 1 (balanced)",(-1.,-2.,1.,2.)),("test 2 (not balanced)",(-1.,-2.,1.5,2.))):
        s,X,D=setup(*par); mL,mR=D[0].sum(),D[1].sum(); XX=np.concatenate(X); DD=np.concatenate(D); cum=np.cumsum(DD)
        pv=(DD/(0-XX)).sum()                                                # C(nu)(0)
        print("%s: atom %.4f, left %.4f, right %.4f, total %.6f, C(nu)(0) = %.5f"%(name,s,mL,mR,s+mL+mR,pv))
        v=(np.arange(360)+.37)*2*np.pi/360-np.pi; p=1-abs(v)/np.pi         # nu((-oo,e(v)]) = p for the upper and the lower line
        ex=np.where(p<mL,np.interp(p-0*p,cum-DD/2,XX),np.where(p<mL+s,0.0,np.interp(p-s,cum-DD/2,XX)))
        inA=(p>=mL)&(p<mL+s)
        for n in (60,240,960):
            r=rng.uniform(size=n)*(mL+mR); x=np.interp(r,cum-DD/2,XX)+(rng.normal(size=n)+1j*rng.normal(size=n))*.3/n
            x=np.concatenate([[0],x]); q=np.concatenate([[s],np.full(n,(1-s)/n)]); e=lines(x,q,v); at=abs(e)<1e-9
            print("  n = %3d: lines at the atom %.4f of S (exact %.4f), A_n differs from A on %.4f of S, mean |e_n-e| = %.4f"%(n,at.mean(),s,(at!=inA).mean(),np.nanmean(abs(e-ex))))
