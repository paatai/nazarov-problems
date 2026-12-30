# Curated by Paata Ivanisvili
# Proposition 12.4 and Remark 12.5: exact constants of the finite examples (no search over cubes is lost:
# for finite supports every trace of an interval/cube on the supports is realised by finitely many intervals).
import numpy as np, itertools, sys
def cantor(J):
    lev=[[(0.0,1.0)]]
    for j in range(J):
        nx=[]
        for a,b in lev[-1]:
            q=(b-a)/4; nx+= [(a,a+q),(b-q,b)]
        lev.append(nx)
    return lev
def example(n,J):
    N=n+1; lev=cantor(J)
    u=np.array([(a+b)/2 for a,b in lev[J]]); w=np.full(len(u),2.0**-J)
    v=[];s=[]
    for j in range(J):
        for a,b in lev[j]: v.append((a+b)/2); s.append(2.0**j*4.0**(-2*N*j))
    v=np.array(v);s=np.array(s); o=np.argsort(v); v=v[o]; s=s[o]
    return N,u,w,v,s
def run(n,J):
    N,u,w,v,s=example(n,J)
    K=np.abs(u[:,None]-v[None,:])**(-N)
    # (1) intervals of the support of sigma0
    c1=0
    for i in range(len(v)):
        for j in range(i,len(v)):
            f=K[:,i:j+1] @ s[i:j+1]; c1=max(c1,(f*f @ w)/s[i:j+1].sum())
    c2=0
    for i in range(len(u)):
        for j in range(i,len(u)):
            f=w[i:j+1] @ K[i:j+1,:]; c2=max(c2,(f*f @ s)/w[i:j+1].sum())
    f=w @ K; c3=(f*f @ s)
    # full example in the plane (t,u) / v
    eps=4.0**-J/4
    t=[];m=[]
    for l in range(1,J+1):
        for sg in (1,-1): t.append(sg*2.0**-l*eps); m.append(4.0**l/2/(J*eps**2))
    t=np.array(t);m=np.array(m)
    X1=np.repeat(t,len(u)); X2=np.tile(u,len(t)); W=np.repeat(m,len(u))*np.tile(w,len(t))
    k=X1[:,None]/(X1[:,None]**2+(X2[:,None]-v[None,:])**2)**(N/2)
    A=np.sqrt(W)[:,None]*k*np.sqrt(s)[None,:]
    nrm=np.linalg.norm(A,2)**2
    # tests on cubes: E interval for t, I interval for u,v of the same length; use all intervals of u- and v-support with 0 in E
    # T 1_R: sigma-part depends on I only
    tT=0
    for i in range(len(v)):
        for j in range(i,len(v)):
            g=k[:,i:j+1] @ s[i:j+1]; tT=max(tT,(g*g @ W)/s[i:j+1].sum())
    tTs=0
    ts=np.sort(t)
    # all sets E∩supp x I∩supp (superset of the sets given by cubes)
    for a in range(len(ts)):
        for b in range(a,len(ts)):
            E=(X1>=ts[a])&(X1<=ts[b])
            for i in range(len(u)):
                for j in range(i,len(u)):
                    M=E&(X2>=u[i])&(X2<=u[j])
                    g=(W[M]) @ k[M,:]; tTs=max(tTs,(g*g @ s)/W[M].sum())
    return c1,c2/J,c3/J,nrm/J,tT,tTs
for n in (2,3):
    for J in range(1,7 if n==2 else 6):
        print(n,J,' '.join('%.4g'%x for x in run(n,J)),' lower bound claimed: c3/J>=%g, norm^2/J>=%g'%(4**(n+1),2**(n+1)),flush=True)
