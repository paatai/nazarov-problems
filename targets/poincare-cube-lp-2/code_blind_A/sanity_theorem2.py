# Floating-point sanity checks (evidence only): the identity as written in the report, evaluated pointwise for random h on {-1,1}^n, n <= 7, and Theorem 2 itself.
import numpy as np, itertools, re
src=open('verify_theorem2.py').read(); ns={}; exec(src.split("def pivots")[0],ns); A,B,C,E,D,O=[np.array([[float(x) for x in r] for r in ns[k]]) for k in "ABCEDO"]
rng=np.random.default_rng(1)
def test(n):
    N=2**n; X=np.array(list(itertools.product([1,-1],repeat=n)),float); sh=(2,)*n
    h=rng.standard_normal(N)*rng.choice([1,.1,3],N); h-=h.mean(); c=rng.standard_normal(); Dm=lambda f,i: ((f.reshape(sh)-np.flip(f.reshape(sh),i))/2).reshape(-1)
    def parts(h):
        v=np.stack([Dm(h,i) for i in range(n)]); return c+v.sum(0),v
    F=lambda h: (lambda u,v:(u**4).mean()-c**4-((v**2).sum(0)**2).mean())(*parts(h))
    u,v=parts(h); Lap=lambda f: sum(Dm(f,i) for i in range(n)); p2=(v**2).sum(0); G=4*((u**3*Lap(u)).mean()-(p2*sum(v[i]*Dm(u,i) for i in range(n))).mean())
    H={(i,j):Dm(v[i],j) for i in range(n) for j in range(n) if i!=j}; Q=lambda M,w: (np.einsum('ax,ab,bx->x',np.stack(w),M,np.stack(w))).mean(); z=0*u; R=range(n)
    r=Q(A,[c*v.sum(0),v.sum(0)**2-p2])
    for i in R:
        J=[a for a in R if a!=i]; Hi=sum(H[i,a] for a in J); vi=sum((v[a] for a in J),z); t=sum(v[a]*H[i,a] for a in J); rho=sum(H[i,a]**2 for a in J)
        r+=Q(B,[c*v[i],v[i]*vi,v[i]*Hi,t,rho,c*Hi+vi*Hi-t,Hi**2-rho])
        for j in J:
            K=[a for a in R if a not in (i,j)]; h2=H[i,j]; vs=sum((v[a] for a in K),z); hi=sum((H[i,a] for a in K),z); hj=sum((H[j,a] for a in K),z)
            r+=Q(C,[c*h2,v[i]*v[j],h2*(v[i]+v[j]),h2**2,h2*vs,h2*(hi+hj)])+Q(E,[h2*(v[i]-v[j]),h2*(hi-hj)])
            for k in K:
                T=Dm(h2,k); w=[[v[i]*H[j,k],v[i]*T,H[i,j]*H[i,k]],[v[j]*H[i,k],v[j]*T,H[i,j]*H[j,k]],[v[k]*H[i,j],v[k]*T,H[i,k]*H[j,k]]]
                r+=sum(Q(D,w[l]) for l in range(3))+sum((np.einsum('ax,ab,bx->x',np.stack(w[l]),O,np.stack(w[m]))).mean() for l in range(3) for m in range(3) if l!=m)
    return 12*F(h)+G,r,F(h)
for n in (2,3,4,5,6,7):
    a,b,f=test(n); print('n',n,' 12F+G = %.6f   sum of squares = %.6f   relative difference %.1e   F = %.4f'%(a,b,abs(a-b)/abs(a),f))
