# Curated by Paata Ivanisvili
# Sanity check (evidence only), n = 1, m = 2, p = 2, exponents (2, infinity).
# Kernels: K1 = (x-y)/((x-y)^2+(x-z)^2)^{3/2}, K2 = (x-z)/(...)^{3/2}.
# Weight: w = |x|^(-1+eps) (and its dual). Linear Hilbert-type operator K2(.,1) against sup over bounded v.
# We compute || T(.,v) ||_{L^2(w)} for v = 1, for random signs on the sets G_R (left neighbours) and compare with [w] ~ 1/eps.
import numpy as np
rng=np.random.default_rng(0)
def grid(J,per):
    e=[0.0]
    x=[]; h=[]
    for j in range(J,-1,-1):
        a=2.0**(-j-1); b=2.0**(-j)
        ed=np.linspace(a,b,per+1); x+=list((ed[1:]+ed[:-1])/2); h+=list(np.diff(ed))
    x=np.array(x); h=np.array(h)
    return np.concatenate([-x[::-1],x]), np.concatenate([h[::-1],h])
def opnorm(eps,J=60,per=4):
    J=min(J,int(6/eps)); x,h=grid(J,per); n=len(x)
    z,hz=x,h
    X=x[:,None]
    D=(X-x[None,:])
    out={}
    for name,w in (('w',np.abs(x)**(-1+eps)),('dual',np.abs(x)**(1-eps))):
        def norm(v,which):
            A=np.zeros((n,n))
            for k in range(n):
                d1=x-x[k]                          # x-y, y = x_k
                r=(d1[:,None]**2+(X-z[None,:])**2)
                num=d1[:,None] if which==1 else (X-z[None,:])
                with np.errstate(divide='ignore',invalid='ignore'):
                    Kk=np.where(r>0,num/r**1.5,0.0)
                A[:,k]=Kk@(v*hz)
            np.fill_diagonal(A,0.0)
            M=np.sqrt(w)[:,None]*np.sqrt(h)[:,None]*A*np.sqrt(h)[None,:]/np.sqrt(w)[None,:]
            return np.linalg.norm(M,2)
        one=norm(np.ones(n),2)
        # coherent choice: v = -sign(z) (positive kernel (x-z)_1 paired with a decreasing function)
        coh=max(norm(-np.sign(z),2),norm(-np.sign(z),1))
        rnd=0
        for t in range(3):
            lev=np.floor(np.log2(np.abs(z))).astype(int); s=rng.choice([-1,1],size=2*J+10)
            v=np.where(z<0,s[lev+J+3],0.0); rnd=max(rnd,norm(v,2))
        out[name]=(one,rnd,coh)
    return out
print('eps  1/eps | w: v=1, random v, v=-sgn | dual weight: v=1, random v, v=-sgn')
for eps in (0.4,0.2,0.1):
    o=opnorm(eps); print(eps,round(1/eps,2),[round(a,2) for a in o['w']],[round(a,2) for a in o['dual']],flush=True)
