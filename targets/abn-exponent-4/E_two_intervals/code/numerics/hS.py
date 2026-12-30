# Curated by Paata Ivanisvili
# accurate heights of u_S for S a union of M intervals: |u_S'| = |Q|/sqrt|prod (x-l_i)(x-r_i)|, Q monic of degree M, int over each component = 0; graded nodes near both ends of each component
import numpy as np
GX,GW=np.polynomial.legendre.leggauss(12)
def half(a,g,npan):
    """nodes y in (0,a), weights for dy/sqrt(y(y+g)) : y=g sinh^2 v, dy/sqrt(y(y+g))=2dv"""
    V=np.arcsinh(np.sqrt(a/g)); e=np.linspace(0,V,npan+1); H=e[1]-e[0]; v=(e[:-1,None]+H*(GX+1)/2); return g*np.sinh(v)**2, 2*np.broadcast_to(GW*H/2,v.shape), v
def heights(S,npan=None,full=False):
    M=len(S); hull=S[-1][1]-S[0][0]; X=[];W=[];comp=[]
    for i,(l,r) in enumerate(S):
        gL=(l-S[i-1][1]) if i>0 else 10*hull; gR=(S[i+1][0]-r) if i<M-1 else 10*hull; a=(r-l)/2
        for side in (0,1):
            g=gL if side==0 else gR; n=npan or int(6+2*np.arcsinh(np.sqrt(a/g))); y,w,_=half(a,g,n); y=y.ravel(); w=w.ravel()
            d=y if side==0 else (r-l)-y            # distance from l
            # weight has dy/sqrt(y(y+g)); true factor 1/sqrt(prod); multiply by sqrt(y+g)/sqrt(rest)
            x=l+d; f=np.ones_like(y)*np.sqrt(y+g)
            f/=np.sqrt((r-l)-y)                    # distance to the other end
            for j,(lj,rj) in enumerate(S):
                if j==i: continue
                if j==i-1: d1=(d+(l-lj)); d2=d+(l-rj)
                elif j<i: d1=d+(l-lj); d2=d+(l-rj)
                else: d1=(r-l)-d+(lj-r); d2=(r-l)-d+(rj-r)
                f/=np.sqrt(np.abs(d1)*np.abs(d2))
            X.append(x); W.append(w*f); comp+=[i]*len(x)
    X=np.concatenate(X); W=np.concatenate(W); comp=np.array(comp)
    # Q(x)=prod(x-t_i), t_i in comp i: fixed point
    t=np.array([(l+r)/2 for l,r in S])
    for it in range(500):
        t0=t.copy()
        for i in range(M):
            m=comp==i; p=W[m].copy()
            for j in range(M):
                if j!=i: p=p*(X[m]-t[j])
            t[i]=(p*X[m]).sum()/p.sum()
        if np.abs(t-t0).max()<1e-14*hull: break
    out=[]
    for i,(l,r) in enumerate(S):
        # height: integral of |Q|/sqrt from l to t_i ; redo graded quadrature on (l,t_i) with singularity only at l
        def part(d0,g,left):
            n=npan or int(8+2*np.arcsinh(np.sqrt(d0/g))); y,w,_=half(d0,g,n); y=y.ravel(); w=w.ravel(); x=l+y if left else r-y; f=np.sqrt(y+g)/np.sqrt((r-l)-y)
            for j,(lj,rj) in enumerate(S):
                if j==i: continue
                if left: d1=np.abs(y+(l-lj)); d2=np.abs(y+(l-rj))
                else: d1=np.abs(y+(lj-r)); d2=np.abs(y+(rj-r))
                f=f/np.sqrt(d1*d2)
            Q=np.ones_like(x)
            for j in range(M): Q=Q*(x-t[j])
            return abs((w*f*Q).sum())
        gL=(l-S[i-1][1]) if i>0 else 10*hull; gR=(S[i+1][0]-r) if i<M-1 else 10*hull
        dl=t[i]-l; dr=r-t[i]; out.append(part(dl,gL,True) if dl<=dr else part(dr,gR,False))
    return (np.array(out),t) if full else np.array(out)
if __name__=='__main__':
    from one import one
    for b,h in ((.0026,.242),(.3,.1),(.5,1e-3),(.01,1e-4)):
        S=[(0,1-b),(1-b+h,1+h)]; print(b,h,heights(S),one(1-b,b,h)[:2])
    print(heights([(0,.3),(.35,.6),(.9,1.35)]))
