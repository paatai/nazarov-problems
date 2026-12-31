# Curated by Paata Ivanisvili
# [MC], Corollary 3 for T = interval (d(T)=0): max_{K_i} u_S <= (1/2)|K_i| zeta_0, for random S, clusters with inner structure, P = 2..4.  Unconditional case, sharp for small clusters.
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','abn-exponent-4','P_point_reflection','code_audit_PR'))
import numpy as np, time
from fubini import solve,uval
def umax(S,m=12):
    c,r,C=solve(S,m); s=np.linspace(-.97,.97,25); return [float(uval(c,r,C,i,s).max()) for i in range(len(S))]
def zeta0(h1,M,g,X):
    D=h1-M; s=g+M; a=(np.arange(400)+.5)/400*s; V=np.sqrt((X+h1)/(X+M))
    if D<1e-12: m=np.ones(400)
    else: c=1+2*(a+X-g)/D; m=c/np.sqrt(c*c-1)
    E=lambda y: min(np.minimum(y,m).mean()*s,V*s); lo,hi=.5,V*s/g+1
    for _ in range(60):
        y=.5*(lo+hi)
        if E(y)>=g*y: lo=y
        else: hi=y
    return hi*1.0005
rng=np.random.default_rng(11); t0=time.time(); W=[];n=0;err=0;top=0
while time.time()-t0<200:
    P=rng.integers(2,5); cl=[]
    for i in range(P):
        k=rng.integers(1,4); L=rng.dirichlet(np.ones(k)); q=10**rng.uniform(-2,0,size=k-1); sc=10**rng.uniform(-2.5,0) if i else 1.; I=[];x=0
        for j in range(k):
            I.append((x*sc,(x+L[j]+.01)*sc)); x+=L[j]+.01+(q[j] if j<k-1 else 0)
        cl.append(I)
    rng.shuffle(cl); S=[];lab=[];x=0;hull=[]
    for i,I in enumerate(cl):
        w=I[-1][1]; S+=[(x+a,x+b) for a,b in I]; lab+=[i]*len(I); hull.append((x,x+w)); x+=w+10**rng.uniform(-1.7,.7)
    h=np.array([b-a for a,b in hull]); K1=int(np.argmax(h)); M=max(np.delete(h,K1)); D=lambda i,j: max(hull[i][0]-hull[j][1],hull[j][0]-hull[i][1]); g=min(D(i,j) for i in range(P) for j in range(P) if i!=j); X=min(D(K1,j) for j in range(P) if j!=K1)
    u=umax(S); tot=sum(b-a for a,b in S)
    if n%50==0:
        u2=umax(S,18); err=max(err,max(abs(x/y-1) for x,y in zip(u,u2)))
    assert min(u)>0 and max(u)<=.5*tot*(1+1e-6),(S,u)
    top=max(top,max(u)/(.5*tot))
    n+=1; z=zeta0(h[K1],M,g,X)
    for i in range(P):
        m=sum(b-a for (a,b),l in zip(S,lab) if l==i); ui=max(v for v,l in zip(u,lab) if l==i); W.append((ui/(.5*m*z),P,i==K1,round(m,4),round(h[i],4),round(g,3),round(h[K1],2),round(M,3),round(z,3)))
W.sort(key=lambda w:-w[0]); print('solver: max relative change 12->18 Chebyshev terms %.1e; max u_S/(|S|/2) = %.4f (must be <= 1)'%(err,top)); print(n,'sets S,',len(W),'clusters; largest u_S/(|K_i| zeta_0/2):'); [print('  %.4f  P=%d K_1:%s |K_i|=%.4f hull=%.4f g=%.3f h1=%.2f M=%.3f zeta0=%.3f'%w) for w in W[:5]]
