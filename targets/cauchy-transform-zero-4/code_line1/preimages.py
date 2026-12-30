# Curated by Paata Ivanisvili
# N054, Line 1: Theorem 2(e): dim V(E) for preimages of intervals under polynomials, from the matrix M(E) of Theorem 2(b).
import numpy as np
def roots_path(p,ts):                      # continuous branches of p(z)=t along t in ts
    q=len(p)-1; R=np.zeros((len(ts),q),complex); prev=None
    for i,t in enumerate(ts):
        c=np.array(p,complex); c[-1]-=t; r=np.roots(c)
        if prev is not None:
            o=[]; rr=list(r)
            for a in prev:
                k=int(np.argmin([abs(a-b) for b in rr])); o.append(rr.pop(k))
            r=np.array(o)
        R[i]=r; prev=r
    return R
def dimV(p,ints,n=4000):
    arcs=[]
    for a,b in ints:
        s=(np.arange(n+1))/n; t=(a+b)/2-(b-a)/2*np.cos(np.pi*s)
        R=roots_path(p,t); arcs+= [R[:,k] for k in range(R.shape[1])]
    ends=[(A[0],A[-1]) for A in arcs]; N=len(arcs)
    def root(z,j):                          # product over arcs of sqrt((z-a)(z-b)), cut along the arc itself
        v=np.ones(len(z),complex)
        for i,(a,b) in enumerate(ends):
            if i!=j:
                # branch off arc i: (z-a)*exp(.5*log((z-b)/(z-a))) continued along z; cut deformed to the arc by a winding count
                w=(z-b)/(z-a); A=arcs[i]
                # log((z-b)/(z-a)) = int over arc of dw/(w-z)
                mid=(A[1:]+A[:-1])/2; d=np.diff(A)
                L=np.array([np.sum(np.log((A[1:]-x)/(A[:-1]-x))) for x in z])
                v*=(z-a)*np.exp(.5*L)
            else:
                a,b=ends[j]; f=np.sqrt((z-a)*(z-b)+0j)
                for m in range(1,len(f)):
                    if abs(f[m]-f[m-1])>abs(f[m]+f[m-1]): f[m:]=-f[m:]
                v*=f
        return v
    M=np.zeros((2*N,2*N))
    for j,A in enumerate(arcs):
        sel=slice(0,None,8); z=((A[1:]+A[:-1])/2)[sel]; dz=np.diff(A)[sel]; ds=abs(dz)
        r=root(z,j); h=1j/np.pi*(dz/ds)/r
        ph=np.array([(h*z**k).imag for k in range(N)]+[(h*z**k).real for k in range(N)])
        M+=(ph*(abs(r)*ds)) @ ph.T
    d=np.diag(M); d=np.tile(d[:N]+d[N:],2); D=1/np.sqrt(d); ev=np.linalg.eigvalsh(D[:,None]*M*D[None,:])
    return N,ev
for name,p,ints in (("z^2-i, two intervals",[1,0,-1j],[(-1,-.2),(.3,1)]),("z^2-i, one interval",[1,0,-1j],[(-1,1)]),
                    ("z^3+(1+i)z, two intervals",[1,0,1+1j,0],[(-1.2,-.3),(.2,.9)])):
    N,ev=dimV(p,ints); print(name,": arcs",N,", smallest eigenvalues",["%.1e"%e for e in ev[:5]],", kernel dimension",int(np.sum(ev<1e-6)))
