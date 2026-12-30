# Curated by Paata Ivanisvili
# same check, integration in (u_1..u_{m-1},Om) with Gauss-Legendre on Om<0 and Om>0 separately
import numpy as np
rho=1/2.002
xg,wg=np.polynomial.legendre.leggauss(160)
def test(m,sigma,b,t,L,ls):
    out=0
    for l in ls:
        rhs=0
        for sg in (-1,1):
            O=sg*(xg+1)/2*2*L; wO=wg/2*2*L
            g=xg*L; w=wg*L
            if m==2:
                u1,Om=np.meshgrid(g,O,indexing='ij'); W=np.outer(w,wO); u=[u1]
            else:
                u1,u2,Om=np.meshgrid(g,g,O,indexing='ij'); W=np.einsum('i,j,k->ijk',w,w,wO); u=[u1,u2]
            um=Om-sum(u)-sum(t)
            v=[b+1j*x for x in u]+[-m*b-rho*abs(Om)+1j*um]
            dens=(sigma/np.sqrt(2*np.pi))**m*np.exp(sigma**2/2*sum(x*x for x in v))*(1+1j*rho*sg)*W
            val=np.exp((-(b+rho*abs(Om))+1j*Om)*l[-1]); c=0
            for r in range(m-1):
                c=c+v[r]+1j*t[r]; val=val*np.exp(-c*(l[r+1]-l[r]))
            rhs+=np.sum(val*dens)
        lhs=np.prod([np.exp(-x*x/(2*sigma**2)+1j*tt*x) for x,tt in zip(l,t)])
        out=max(out,abs(lhs-rhs))
    return out
print('m=2',test(2,1.5,0.1,(0.3,-0.25),8.0,[(0,0),(0,2),(1,3),(2,2),(-1,2)]))
print('m=3',test(3,1.5,0.1,(0.3,-0.45,0.1),7.0,[(0,0,0),(0,1,2),(1,1,3),(0,2,2)]))
