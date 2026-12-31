# Curated by Paata Ivanisvili
# check_uniformity.py : check of the integrator for the section on uniformity of the sheet. Floating point, no part of a proof.
# (1) Localization inequality in the printed form: L = log C(E,S), l > 0, a = (L+1)/l. There is an interval W, |W| = 8l,
#     with L <= log C(E n W, S+[0,a]) + log 4.   (2) Sharpness example: separated pieces against N intervals.
import numpy as np
rng=np.random.default_rng(1231)
gx,gw=np.polynomial.legendre.leggauss(24)
def nodes(iv,h):
    X=[];W=[]
    for a,b in iv:
        n=max(1,int(np.ceil((b-a)/h)))
        for k in range(n):
            c=a+(b-a)*(k+.5)/n; r=(b-a)/(2*n); X.append(c+r*gx); W.append(r*gw)
    return np.concatenate(X),np.concatenate(W)
def merge(iv):
    iv=sorted(iv); out=[list(iv[0])]
    for a,b in iv[1:]:
        if a<=out[-1][1]: out[-1][1]=max(b,out[-1][1])
        else: out.append([a,b])
    return [tuple(p) for p in out]
def logC(E,S):
    """log C(E,S) = -log(1-sqrt(lam)), lam = largest eigenvalue of P_E P_S P_E; C = 1 for an empty set"""
    if not E or not S: return 0.
    D=max(b for a,b in S)-min(a for a,b in S)
    x,w=nodes(E,min(6./D,1.)); d=x[:,None]-x[None,:]; K=np.zeros(d.shape,complex)
    for a,b in S: K+=np.exp(1j*np.pi*(a+b)*d)*(b-a)*np.sinc((b-a)*d)
    lam=np.linalg.eigvalsh(np.sqrt(w)[:,None]*K*np.sqrt(w)[None,:])[-1]
    return -np.log1p(-np.sqrt(min(lam,1-1e-15)))
def clip(E,p,q): return [(max(a,p),min(b,q)) for a,b in E if min(b,q)-max(a,p)>1e-9]
def rand(n,m):
    L=np.exp(rng.uniform(-1.5,.5,n)); L*=m/L.sum(); G=np.exp(rng.uniform(-2.5,1.5,n)); x=0; out=[]
    for l,g in zip(L,G): out.append((x,x+l)); x+=l+g
    return out
print("check: two unit intervals C(I,I): log C = %.6f"%logC([(0,1)],[(0,1)]))
worst=9.; cnt=0; sharp=0
for tr in range(260):
    E=rand(rng.integers(1,6),rng.uniform(.8,2.5)); S=rand(rng.integers(1,6),rng.uniform(.8,2.2)); L=logC(E,S)
    for l in np.exp(rng.uniform(-2.5,1.,3)):
        Sp=merge([(a,b+(L+1)/l) for a,b in S]); lo,hi=E[0][0],E[-1][1]
        starts=np.unique(np.concatenate([[a for a,b in E],[b-8*l for a,b in E],np.linspace(lo-7*l,hi-l,9)]))
        best=0.
        for p in starts:
            best=max(best,logC(clip(E,p,p+8*l),Sp))
            if best+np.log(4)-L>worst+3: break
        cnt+=1; worst=min(worst,best+np.log(4)-L); sharp=max(sharp,L-best)
print("(1) %d cases: smallest value of [max_W log C(E n W, S+[0,a]) + log 4 - log C(E,S)] = %.4f (must be >= 0); largest L - max_W = %.4f"%(cnt,worst,sharp))
print("(2) S = u[i,i+rho], i<q; Sigma = u[m,m+1/2], m<N: values of log(1/delta), limit bound pi rho(N-1)-log(4N), pi b|Sigma| = pi rho N/2")
def E_(E,S):
    c=logC(E,S); s=1-np.exp(-c); return -np.log(1-s*s)
for rho,N,qs in ((.5,7,(2,4,8,14)),(.3,12,(4,8,14))):
    for q in qs:
        e=E_([(i,i+rho) for i in range(q)],[(m,m+.5) for m in range(N)])
        print("   rho=%.1f N=%d q=%2d  E=%.3f  bound for q->inf %.3f  pi b|Sigma| %.3f"%(rho,N,q,e,np.pi*rho*(N-1)-np.log(4*N),np.pi*rho*N/2))
