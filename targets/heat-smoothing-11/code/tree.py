# Curated by Paata Ivanisvili
# Reversible chain = distance to the root in a v-ary tree of depth M (thin end y = 0): inf of k_p(f)/d over f in the spectral subspace [d,oo)
import numpy as np, mpmath as mp, sys
from scipy.optimize import minimize
mp.mp.dps=60
def chain(M,v):
    # conductances w_{y,y+1} = v^{y+1}, measure pi_0 = v+... : simple random walk, rate 1
    w=[mp.mpf(v)**(y+1) for y in range(M)]
    pi=[(w[y-1] if y>0 else 0)+(w[y] if y<M else 0) for y in range(M+1)]
    return w,pi
def run(M,v,p,Ks):
    w,pi=chain(M,v);n=M+1
    # symmetric matrix in double for eigenvalues, refine eigenvectors by recursion in mp
    S=np.zeros((n,n))
    for y in range(M):
        r=float(w[y]/mp.sqrt(pi[y]*pi[y+1]));S[y,y+1]=S[y+1,y]=-r
    for y in range(n): S[y,y]=1.
    ev=np.linalg.eigvalsh(S)
    def psi(lam):   # N psi = lam psi, psi(0)=1
        f=[mp.mpf(1)];
        for y in range(M):
            left=(w[y-1]*(f[y]-f[y-1]) if y>0 else 0)
            f.append(f[y]-(lam*pi[y]*f[y]-left)/w[y])
        res=lam*pi[M]*f[M]-w[M-1]*(f[M]-f[M-1])
        return f,res
    out=[]
    low=[]
    for i in range(max(Ks)):
        lam=mp.findroot(lambda l:psi(l)[1],(mp.mpf(ev[i])-mp.mpf(10)**-10,mp.mpf(ev[i])+mp.mpf(10)**-10),solver='secant',tol=mp.mpf(10)**-60,maxsteps=100,verify=False)
        low.append((lam,psi(lam)[0]))
    ip=[mp.power(pi[y],1-mp.mpf(1)/p) for y in range(n)]
    w1=np.array([float(w[y]) for y in range(M)]);
    pf=np.array([float(mp.power(pi[y],-mp.mpf(1)/p)) for y in range(n)])
    for K in Ks:
        # constraint vectors in F = f pi^{1/p}
        Q=[]
        for (lam,f) in low[:K]:
            c=[ip[y]*f[y] for y in range(n)]
            for _ in range(2):
                for q in Q:
                    s=mp.fdot(c,q);c=[a-s*b for a,b in zip(c,q)]
            s=mp.sqrt(mp.fdot(c,c));Q.append([a/s for a in c])
        Qn=np.array([[float(a) for a in q] for q in Q])   # K x n
        d=ev[K]
        lw=np.array([float(w[y]*mp.power(pi[y],-1)) for y in range(M)])
        # energy: sum_y w_y (f_y-f_{y+1})(f_y^{p-1}-f_{y+1}^{p-1})
        W=[w[y] for y in range(M)]
        al=np.array([float(mp.power(W[y],mp.mpf(1)/p)*mp.power(pi[y],-mp.mpf(1)/p)) for y in range(M)])
        be=np.array([float(mp.power(W[y],mp.mpf(1)/p)*mp.power(pi[y+1],-mp.mpf(1)/p)) for y in range(M)])
        def fg(F0):
            F=F0-Qn.T @ (Qn @ F0);a=al*F[:-1];b=be*F[1:]
            pa=np.sign(a)*np.abs(a)**(p-1);pb=np.sign(b)*np.abs(b)**(p-1)
            E=((a-b)*(pa-pb)).sum();G=(np.abs(F)**p).sum()
            da=(pa-pb)+(a-b)*(p-1)*np.abs(a)**(p-2);db=-(pa-pb)-(a-b)*(p-1)*np.abs(b)**(p-2)
            gE=np.zeros(n);gE[:-1]+=al*da;gE[1:]+=be*db
            gG=p*np.sign(F)*np.abs(F)**(p-1)
            r=E/G;g=(gE-r*gG)/G;g=g-Qn.T @ (Qn @ g)
            return r,g
        best=9
        for kap in (.3,.5,.8,1.2,2):
            F0=np.exp(-kap*np.log(v)*np.arange(n)/p)
            for _ in range(3):
                o=minimize(fg,F0,jac=True,method='L-BFGS-B',options=dict(maxiter=4000,maxfun=8000,maxcor=30));F0=o.x/np.abs(o.x).max()
            if o.fun<best: best=o.fun;bF=F0
        out.append((K,d,best,best/d))
    return ev,out
if __name__=="__main__":
    v=float(sys.argv[1]);p=float(sys.argv[2])
    for M in [int(a) for a in sys.argv[3].split(',')]:
        Ks=[int(a) for a in sys.argv[4].split(",")] if len(sys.argv)>4 else [k for k in (1,2,3,4,6,8,10,12,16,20,24) if k<=M-2]
        ev,out=run(M,v,p,Ks)
        print('M',M,' '.join('K%d d=%.4f k=%.4f k/d=%.3f;'%o for o in out),flush=True)
