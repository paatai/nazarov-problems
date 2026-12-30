# Curated by Paata Ivanisvili
# N054, audit of Theorem A (text 5A), Sections 3 and 4: lines of polynomials p_n with RANDOM zeros (independent samples of nu, moved off the
# support by about 1/n). Solution: two intervals [-2,-1/2], [1,2], F = (z-l)/sqrt((z+2)(z+1/2)(z-1)(z-2)), l = 0.1; m = 1, two different levels.
# Exact lines (0 < v < pi): nu([e(v),oo)) = v/pi, e(-v) = e(v), tau(v) = -v. Compared: e_n with e, and the merging levels J_n with J.
import numpy as np, sys
A=[-2.0,-0.5,1.0,2.0]; l=0.1
def dens(x): return abs(x-l)/np.pi/np.sqrt(abs((x-A[0])*(x-A[1])*(x-A[2])*(x-A[3])))
def quad(a,b,n=4000):                                      # nodes and weights with the substitution x = mid - half cos t (end point roots)
    t=(np.arange(n)+.5)*np.pi/n; h=(b-a)/2; return (a+b)/2-h*np.cos(t), h*np.sin(t)*np.pi/n
X1,W1=quad(A[0],A[1]); X2,W2=quad(A[2],A[3]); D1=dens(X1)*W1; D2=dens(X2)*W2
XX=np.concatenate([X1,X2]); DD=np.concatenate([D1,D2]); CUM=np.cumsum(DD); tot=CUM[-1]
def U(z): return np.sum(DD*np.log(abs(z-XX)))/tot
def quantile(s): return np.interp(s*tot,CUM-DD/2,XX)       # nu((-oo,x]) = s
def lines(x,v,u0=2.5):
    """follow (1/n) log p_n(Z) = u+iv downwards from u0; steps |dZ| <= 0.15 dist(Z, zeros); Newton correction"""
    n=len(x); Z=np.exp(u0+1j*v)+x.mean(); u=np.full(len(v),u0); L=lambda Z: np.log(1-x[None,:]/Z[:,None]).sum(1)/n+np.log(Z)
    phi=lambda Z: (1/(Z[:,None]-x[None,:])).mean(1); end=np.full(len(v),np.nan+0j); act=np.ones(len(v),bool)
    for k in range(50): Z=Z-(((L(Z)-(u+1j*v))+1j*np.pi)%(2j*np.pi)-1j*np.pi if False else (np.real(L(Z)-(u+1j*v))+1j*((np.imag(L(Z)-(u+1j*v))+np.pi)%(2*np.pi)-np.pi)))/phi(Z)
    for it in range(60000):
        i=np.where(act)[0]
        if len(i)==0: break
        z=Z[i]; d=abs(z[:,None]-x[None,:]); j=d.argmin(1); dm=d.min(1); f=phi(z); stop=dm<2e-3/n
        end[i[stop]]=x[j[stop]]; act[i[stop]]=False; i=i[~stop]; z=z[~stop]; f=f[~stop]; dm=dm[~stop]
        du=np.minimum(.02,.15*dm*abs(f)); z1=z-du/f; f1=phi(z1); z2=z-du*(1/f+1/f1)/2; Z[i]=z2; u[i]-=du
    return end
if __name__=="__main__":
    rng=np.random.default_rng(5); print("total mass of the density %.6f"%tot); saddle=U(l+0j); print("levels: left %.4f right %.4f, saddle %.4f"%(U(-1.2+0j),U(1.5+0j),saddle))
    v=(np.arange(300)+.37)*2*np.pi/300-np.pi; ex=quantile(1-abs(v)/np.pi)
    for n in (50,200,800):
        s=rng.uniform(size=n); x=quantile(s)+(rng.normal(size=n)+1j*rng.normal(size=n))*0.5/n
        e=lines(x,v); err=abs(e-ex); right=(e.real>l); exr=ex>l
        print("n = %4d: mean |e_n - e| = %.4f, median %.4f; lines ending at the wrong interval: %.3f of S"%(n,np.nanmean(err),np.nanmedian(err),np.mean(right!=exr)))
