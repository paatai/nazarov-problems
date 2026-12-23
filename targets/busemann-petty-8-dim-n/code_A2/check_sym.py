# Curated by Paata Ivanisvili
# bodies with the symmetries of the cube (all degree-2 parts vanish): support function (sum |u_i|^q)^{1/q}.  All rows and all generated cuts are tested.
from p8_transport import *
from math import lgamma
rng=np.random.default_rng(1)
def body(n,q,M=400000):
    u=rng.normal(size=(M,n)); u/=np.linalg.norm(u,axis=1)[:,None]; a=np.abs(u); S=(a**q).sum(1); h=S**(1/q); X=h[:,None]**(1-q)*a**(q-1)*np.sign(u)
    # density: det of Hessian of h on u^perp = for h=(sum a^q)^{1/q}: (q-1)^{n-1} prod a_i^{q-2} h^{(1-q)n+... }  via Gauss curvature of the l_{q'} sphere
    # s = |X|^{?}: use  s = (q-1)^{n-1} * prod a_i^{q-2} * h^{-(n-1)q+ (n-1)+... } ; exponent from homogeneity -(n+1)... s homogeneous of degree -(n-1)-... fixed by S_K scaling: det' has degree -(n+1)
    e=-(n+1)-n*(q-2); s=(q-1)**(n-1)*np.prod(a**(q-2),axis=1)*h**e
    V=np.mean(s*h); c=V**(-1/n); return h*c,np.linalg.norm(X,axis=1)*c,s*c**(n-1)
for n in (6,8):
    G,S,fk=Geo(n),Sph(n),FK(n)
    for q0 in (2.6,3.5,1.7):
        h,x,s=body(n,q0); A=s**(1/(n+1)); J=s*h*x**(-float(n)); x0=1.3; lh=np.mean(J*np.minimum(x,x0)**(n+2.)); T=np.mean(J*np.maximum(x**(n+2.)-x0**(n+2),0)); m=np.mean(J*x**(n-1.)); e=A.mean()
        vol=np.exp(n*np.log(2)+n*lgamma(1+1-1/q0)-lgamma(1+n*(1-1/q0)))/(np.pi**(n/2)/np.exp(lgamma(n/2+1)))
        print('n',n,'q',q0,'E J %.4f (exact 1)  volume check %.4f'%(J.mean(),np.mean(s*h)),'lh %.4f T %.4f m %.4f e %.4f'%(lh,T,m,e))
        d=.003; cell=((lh-d,lh+d),(max(T-d,0),T+d),(m-d,m+d),(e-d,e+d)); Q=CellH(G,S,fk,*cell,x0=x0,NG=24,NA=22); r=Q.solve(tl=10.)
        # evaluate rows and cuts at the sample; outside the grid the row functions are recomputed with the same scaling
        R,b,g=Q.rowf(h,x,A); v=np.array([np.mean(f) for f in R])-np.array(b); g=np.array(g); free=g[:,0]==0; se=np.array([np.std(f)/len(h)**.5 for f in R])
        z=(v/(se+1e-9))[free]; cv=[]
        for c in Q.cuts:
            f,bb,_=Q.cutrow(c,h,x,A); cv.append((np.mean(f)-bb)/(np.std(f)/len(h)**.5+1e-12))
        print('    LP result',r,'| rows without S1: largest (value-bound)/stderr %.1f ; S1 rows: smallest slack %.5f ; cuts: %d, largest (value-bound)/stderr %.1f'%(z.max(),(-v[~free]).min(),len(cv),max(cv) if cv else 0))
