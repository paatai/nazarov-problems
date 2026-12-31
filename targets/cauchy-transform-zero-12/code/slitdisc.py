# Curated by Paata Ivanisvili
# Disc of the second coefficients c of univalent f on D = sphere minus discs, f(w)=w+c w^2+.., f(oo)=oo.
# P = w^(-1/2) H(w), H(0)=1, H holomorphic on D: odd slit map on the double cover branched at 0, oo.
import numpy as np
def slit(centres, radii, vertical=False, N=40, M=400):
    """returns p = H'(0) for the horizontal (Im P const) or vertical (Re P const) slit map, and the residual"""
    K=len(centres); rows=[]; rhs=[]
    # unknowns: complex a_{k,n}, n=1..N; H(w) = 1 + sum a_{k,n} [ (r/(w-z))^n - (r/(-z))^n ]  (H(0)=1, bounded at oo)
    nun=2*K*N+K
    for k,(z,r) in enumerate(zip(centres,radii)):
        th=2*np.pi*(np.arange(M)+.5)/M; w=z+r*np.exp(1j*th)
        s=np.sqrt(z+0j)*np.sqrt(w/z)      # a branch of w^(1/2) on this circle
        A=np.zeros((M,nun)); pr=(np.real if vertical else np.imag)
        for j,(zz,rr) in enumerate(zip(centres,radii)):
            for n in range(1,N+1):
                b=((rr/(w-zz))**n-(rr/(-zz))**n)/s
                A[:,2*(j*N+n-1)]=pr(b); A[:,2*(j*N+n-1)+1]=pr(1j*b)
        A[:,2*K*N+k]=-1
        rows.append(A); rhs.append(-pr(1/s))
    A=np.vstack(rows); y=np.concatenate(rhs)
    x,res,rk,sv=np.linalg.lstsq(A,y,rcond=1e-13)
    err=np.abs(A @ x-y).max(); p=0
    for j,(zz,rr) in enumerate(zip(centres,radii)):
        for n in range(1,N+1):
            a=x[2*(j*N+n-1)]+1j*x[2*(j*N+n-1)+1]
            p+=a*(-n)*rr**n*(0-zz)**(-n-1)     # derivative of (r/(w-z))^n at 0
    return p,err
def disc(centres,radii,**kw):
    p0,e0=slit(centres,radii,False,**kw); p1,e1=slit(centres,radii,True,**kw)
    return -(p0+p1), p0-p1, max(e0,e1)      # centre of the c-disc, "radius" (must be real >= 0), residual
if __name__=="__main__":
    for C,R in [([1.0],[.5]),([1+.5j],[.7]),([1.0,-1.5+1j],[.5,.8]),([2.0,-1.0],[1.5,.6]),([1.0,1j,-2.0],[.4,.3,1.2])]:
        c,rad,e=disc(C,R,N=30); print(C,R,'centre',np.round(c,8),'radius',np.round(rad,8),'residual %.1e'%e)
