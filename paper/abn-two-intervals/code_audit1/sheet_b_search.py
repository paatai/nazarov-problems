# Curated by Paata Ivanisvili
# sheet, remark (b): random search and local improvement for R_1+R_2 > 2 (double precision, |E||Sigma| <= 6)
import numpy as np, time
from functions import gl
from functools import lru_cache
@lru_cache(None)
def leg(n): return np.polynomial.legendre.leggauss(n)
def nodes(S,M,f=1.):
    X=[];W=[]
    for a,b in S: x,w=leg(int(f*(14+np.pi*(b-a)*M))); X.append((a+b)/2+(b-a)/2*x); W.append((b-a)/2*w)
    return np.concatenate(X),np.concatenate(W)
def dm(S,p):  # derivative of the Boole map at an end point p
    l=np.array([a for a,b in S]); r=np.array([b for a,b in S]); be=(r-l).sum()/2; A=lambda x:np.prod(x-l); B=lambda x:np.prod(x-r)
    if np.any(p==l): i=np.argmin(abs(l-p)); return 2*be*np.prod(np.delete(p-l,i))/(0-B(p))      # m+be=2be A/(A-B)
    i=np.argmin(abs(r-p)); return 2*be*np.prod(np.delete(p-r,i))/(A(p)-0)                          # m-be=2be B/(A-B)
def R(E,S,f=1.):
    t,w=nodes(E,S[-1][1],f); y,v=nodes(S,E[-1][1],f); A=np.sqrt(v)[:,None]*np.exp(-2j*np.pi*np.outer(y,t))*np.sqrt(w)[None,:]; U,s,V=np.linalg.svd(A); d=1-s[0]**2; gap=s[0]-s[1]
    u=V[0].conj(); F=lambda x:abs(np.sum(u*np.sqrt(w)*np.exp(-2j*np.pi*x*t)))**2; g=U[:,0]; G=lambda x:abs(np.sum(g*np.sqrt(v)*np.exp(2j*np.pi*x*y)))**2
    e=sum(b-a for a,b in E); o=sum(b-a for a,b in S); r1=sum(F(p)/(2*dm(S,p)) for I in S for p in I)/(np.pi*e*d); r2=sum(G(p)/(2*dm(E,p)) for I in E for p in I)/(np.pi*o*d); return r1,r2,d,gap
def sets(q,ne): q=np.abs(q)+1e-3; c=np.cumsum(q); c=c-c[-1]/2; c=np.concatenate([[-(np.sum(q))/2],c]); return [(c[2*i],c[2*i+1]) for i in range(ne)]
if __name__=="__main__":
    a=R([(-1.4,1.4)],[(-1.4,1.4)]); h=1e-4; g=lambda L:R([(-1.4,1.4)],[(-L/2,L/2)])[2]; print('check on two intervals: formula %.6f, finite difference %.6f'%(a[0],(np.log(g(2.8-h))-np.log(g(2.8+h)))/(2*h)/(np.pi*2.8)))
    rng=np.random.default_rng(11); t0=time.time(); best=(-9,); b1=(-9,); n=0
    while time.time()-t0<210:
        ne,ns=rng.integers(1,4,2); q=np.concatenate([rng.exponential(1,2*ne-1),rng.exponential(1,2*ns-1)]); T=rng.uniform(.3,6)
        q[1:2*ne-1:2]*=rng.choice([.01,.1,1]); q[2*ne::2]*=rng.choice([.01,.1,1])
        def val(q):
            E=sets(q[:2*ne-1],ne); S=sets(q[2*ne-1:],ns); k=np.sqrt(T/(sum(b-a for a,b in E)*sum(b-a for a,b in S))); E=[(a*k,b*k) for a,b in E]; S=[(a*k,b*k) for a,b in S]
            if E[-1][1]>6 or S[-1][1]>6: return (-9,0,0,1,0)
            r=R(E,S); return (r[0]+r[1],)+r
        cur=val(q)
        for _ in range(40):
            z=q*np.exp(rng.normal(size=len(q))*rng.choice([.02,.1,.4])); v=val(z); n+=1
            if v[0]>cur[0] and v[3]>1e-9: q,cur=z,v
        if cur[0]>best[0]: best=cur+(T,ne,ns); qb=(q.copy(),T,ne,ns)
        if cur[1]>b1[0]: b1=(cur[1],)+cur+(T,ne,ns)
    print(n,'evaluations; largest R1+R2: %.5f (R1=%.4f R2=%.4f delta=%.2e s0-s1=%.1e) T=%.2f comps %d,%d'%best); print('largest single R among these: %.4f'%b1[0])
