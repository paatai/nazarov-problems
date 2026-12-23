# Curated by Paata Ivanisvili
# Verification of the polynomial inequality (4.2) of IDEA_mean_width.md:  P(tau,y) = c0 + E_rho[F_p(p+rho(y-p))] - <y,v> >= 0
# for all unit vectors p (tau=<p,v>) and |y|<=1 ;  F_p(x) = <p,x>H1(x) + <p,v>H2(x),  H1 = e0+e1 b+e2 b^2+e3 n,
# H2 = f0+f1 b+f2 b^2+f3 b^3+f4 n+f5 b n,  b=<x,v>, n=|x|^2,  E rho^k = d/(d+k).
# P is affine in |y|^2, so |y|^2=1 (case A) and |y|^2=R^2 (case B, y in the plane of p and v) suffice; p=(cos c,sin c), y'=R(cos w,sin w).
# Method: Taylor bound of order two on cells, global bounds of the second derivatives by Fourier coefficients (double precision, safety 1e-9).
import numpy as np, sys
def mul(p,q):
    r=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): r[i+j]=r[i+j]+x*y
    return r
def P(d,co,ch,om,R,case):
    c0,e0,e1,e2,e3,f0,f1,f2,f3,f4,f5=co; E=[d/(d+k) for k in range(6)]
    tau=np.cos(ch); yb=R*np.cos(om); h=R*np.cos(om-ch); ny=1.0 if case=='A' else R*R
    a=[1.0,-(1-h)]; b=[tau,yb-tau]; n=[1.0,-2*(1-h),ny+1-2*h]
    ep=lambda c:sum(x*E[k] for k,x in enumerate(c))
    bb=mul(b,b)
    H1=e0*ep(a)+e1*ep(mul(a,b))+e2*ep(mul(a,bb))+e3*ep(mul(a,n))
    H2=f0+f1*ep(b)+f2*ep(bb)+f3*ep(mul(bb,b))+f4*ep(n)+f5*ep(mul(b,n))
    return c0+H1+tau*H2-yb
def fourier(d,co,case,N=16,deg=6):
    g=2*np.pi*np.arange(N)/N; ch,om=np.meshgrid(g,g,indexing='ij'); Rs=np.cos(np.pi*(2*np.arange(deg+1)+1)/(2*deg+2))
    V=np.vander(Rs,deg+1,increasing=True); S=np.stack([P(d,co,ch,om,r,case) for r in Rs]).reshape(deg+1,-1); C=np.linalg.solve(V,S).reshape(deg+1,N,N)
    F=np.fft.fft2(C,axes=(1,2))/N**2; k=np.fft.fftfreq(N,1/N)
    return F,k
def bounds(F,k):
    A=np.abs(F); m=np.arange(F.shape[0])[:,None,None]; p=np.abs(k)[None,:,None]; q=np.abs(k)[None,None,:]
    s=lambda w:float((A*w).sum())
    return np.array([[s(p*p),s(p*q),s(p*m)],[s(p*q),s(q*q),s(q*m)],[s(p*m),s(q*m),s(m*np.maximum(m-1,0))]])
def evalgrad(F,k,X):
    idx=np.argwhere(np.abs(F)>1e-13); val=np.zeros(len(X)); G=np.zeros((len(X),3)); ch,om,R=X.T
    for m,i,j in idx:
        c=F[m,i,j]; p,q=k[i],k[j]; e=np.exp(1j*(p*ch+q*om)); rm=R**m; t=c*e
        val+=(t*rm).real; G[:,0]+=(1j*p*t*rm).real; G[:,1]+=(1j*q*t*rm).real
        if m>0: G[:,2]+=(m*t*R**(m-1)).real
    return val,G
def verify(d,co,case,maxlev=14,verbose=True):
    F,k=fourier(d,co,case); H=bounds(F,k)
    # consistency test of the Fourier form
    rng=np.random.default_rng(1); X=np.stack([rng.uniform(0,np.pi,2000),rng.uniform(0,2*np.pi,2000),rng.uniform(0,1,2000)],1)
    err=np.abs(evalgrad(F,k,X)[0]-P(d,co,X[:,0],X[:,1],X[:,2],case)).max()
    n=(16,32,6); h=np.array([np.pi/n[0]/2,2*np.pi/n[1]/2,1/n[2]/2])
    g=[(2*np.arange(n[0])+1)*h[0],(2*np.arange(n[1])+1)*h[1],(2*np.arange(n[2])+1)*h[2]]
    C=np.stack(np.meshgrid(*g,indexing='ij'),-1).reshape(-1,3); tot=0; mn=9
    for lev in range(maxlev):
        nxt=[]
        for s in range(0,len(C),200000):
            X=C[s:s+200000]; v,G=evalgrad(F,k,X); mn=min(mn,v.min()); lb=v-(np.abs(G)*h).sum(1)-.5*float(h@H@h)-1e-9
            nxt.append(X[lb<=0])
        tot+=len(C); B=np.concatenate(nxt)
        if len(B)==0: return True,tot,mn,err,H
        if mn<0 or len(B)>4000000: return False,tot,mn,err,H
        h=h/2; C=np.concatenate([B+h*np.array(s) for s in np.ndindex(2,2,2) for s in [2*np.array(s)-1]])
    return False,tot,mn,err,H
if __name__=='__main__':
    # d : (r_c, coefficients e0..e3,f0..f5)
    DATA={2:(1.298,(3.763,-2.758,1.8,-3.08,-.981,-2.214,-.238,.409,2.869,1.415)),
          3:(1.205,(3.109,-1.875,1.185,-2.755,-.964,-1.874,-.869,.946,2.576,1.136)),
          4:(1.159,(2.782,-1.222,.824,-2.728,-.869,-1.835,-1.488,1.215,2.369,1.42)),
          5:(1.131,(2.61,-.849,.63,-2.725,-.674,-1.974,-1.826,1.453,2.022,1.726)),
          6:(1.113,(2.552,-.699,.619,-2.79,-.496,-2.167,-1.872,1.353,1.671,2.165))}
    ok=True
    for d,(rc,co) in DATA.items():
        c0=(d-1)*rc/d
        for case in 'AB':
            r,tot,mn,err,H=verify(d,(c0,)+co,case); ok&=r
            print('d=%d r_c=%.4f (|g-o| <= %.5f R), case %s: %s, %d cells, smallest value at a cell centre %.5f, Fourier error %.1e, second derivative bounds up to %.1f'%(d,rc,rc*(d-1)/(d+1),case,'OK' if r else 'FAILED',tot,mn,err,H.max()),flush=True)
    print('ALL OK' if ok else 'NOT ALL OK')
