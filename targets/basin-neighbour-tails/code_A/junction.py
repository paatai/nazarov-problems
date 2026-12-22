# Curated by Paata Ivanisvili
# Evidence only: the junction function G = C + P - B on its axis, and the ascending strip (Section 3 of constructor_A.md).
import numpy as np
def make(beta,X=6.,mu=.01):
    v1=4*np.sqrt(1+beta); s=np.linspace(0,14,28001); ds=s[1]-s[0]; w=np.ones_like(s); w[0]=w[-1]=.5; w*=ds
    base=np.exp(-v1*s-17/32*s*s)*w; A=np.sqrt(2*np.pi*(1+beta))
    def G(z):
        z=np.asarray(z,complex); P=np.array([np.sum(base*np.exp(q*s)) for q in z.ravel()]).reshape(z.shape)
        dP=np.array([np.sum(base*s*np.exp(q*s)) for q in z.ravel()]).reshape(z.shape); C=A*np.exp(-(1+beta)*z*z/2); B=mu*np.exp(-X*z-X*X/2)
        return C+P-B, -(1+beta)*z*C+dP+X*B
    return G,v1
for beta in (4,8,16,40):
    G,v1=make(beta); x=np.linspace(-6,6,4801); g,dg=G(x); g=g.real; dg=dg.real; Ux=dg/g-x
    i0=np.where((g[:-1]<0)&(g[1:]>=0))[0]; xb=x[i0[0]]; m=x>xb+2e-3; sg=np.sign(Ux[m]); ch=np.where(sg[:-1]!=sg[1:])[0]; xs=x[m][ch]
    xs0=xs[0]; h=1e-4; U=lambda z:np.log(abs(G(np.array([z]))[0][0]))-abs(z)**2/2; Uxx=(U(xs0+h)-2*U(xs0)+U(xs0-h))/h**2
    xst=1/np.sqrt(1+beta); y=np.linspace(0,3,301); zz=np.concatenate([xst+1j*y,-xst+1j*y]); gg,dd=G(zz); gr=np.conj(dd/gg)-zz; ok=np.all(gr[:301].real<0) and np.all(gr[301:].real>0)
    print('beta=%2d zeros of G on [-6,6]: %d at %.3f; critical points right of it: %d at %.4f (1/sqrt(1+beta)=%.3f); U_xx=%.2f; ascending strip invariant: %s; max U_x on [0.5,6]: %.2f'%(beta,len(i0),xb,len(xs),xs0,xst,Uxx,ok,Ux[x>=.5].max()))
