# Curated by Paata Ivanisvili
# Test of the exact identities of constructor_B7.md: P_{ts} = G_s(x_t,x_s)/lambda_s, the level identity (3.3),
# the record formula (3.1), and the inequality (3.5) in path form.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def kset(kind,m=6000):
    if kind=='circle': return np.exp(2j*np.pi*np.arange(m)/m)/2
    if kind=='rings':
        out=[]
        for r in (0.1,0.2,0.35,0.5):
            th=np.linspace(0.3,2*np.pi-0.3,m//4); out.append(r*np.exp(1j*th))
        return np.concatenate(out)
    if kind=='cantor':
        p=np.array([0.0])
        for k in range(1,7): p=np.concatenate([p,p+0.7*0.3**(k-1)])
        q=(p[:,None]+1j*p[None,:]).ravel()/1.5
        return q
def leja(K,N,tau):
    logw=np.zeros(len(K)); idx=[]; M=[0.0]; H=[]
    free=np.ones(len(K),bool); i=int(rng.integers(len(K))); 
    for t in range(N+1):
        if t>0:
            m=logw[free].max(); M.append(m)
            cand=np.where(free&(logw>=m+np.log(tau)))[0]; i=int(rng.choice(cand))
        H.append(M[-1]-logw.copy()); idx.append(i); free[i]=False
        with np.errstate(divide='ignore'): logw=logw+np.log(np.abs(K-K[i]))
        logw[i]=-np.inf
    return np.array(idx),np.array(M),H
if __name__=="__main__":
  for kind in ('circle','rings','cantor'):
      K=kset(kind); N=60; tau=0.5
      idx,M,H=leja(K,N,tau); x=K[idx]; ell=np.log(1/tau)
      d=np.abs(x[:,None]-x[None,:]); np.fill_diagonal(d,9); eps=d.min()/25
      k=-np.log(np.where(d==9,eps,d)); np.fill_diagonal(k,np.log(1/eps))
      h=np.array([H[t][idx] for t in range(N+1)])   # h[t,i]=h_t(x_i), i>=t
      j=3
      def solve(z_row,S):
          n=len(S); A=np.zeros((n+1,n+1)); A[:n,:n]=k[np.ix_(S,S)]; A[:n,n]=1; A[n,:n]=1
          b=np.append(z_row[S],1.0); sol=np.linalg.solve(A,b); return sol[:n],-sol[n]
      pi={};c=np.zeros(N+1);lam=np.zeros(N+1);G={}
      for s in range(j,N):
          S=list(range(s+1,N+1)); p_,c_=solve(k[s],S); pi[s]=p_;c[s]=c_
          G[s]=k[s,:]+c_-k[:,S] @ p_      # G_s(x_s, x_t), t<=s
          lam[s]=G[s][s]
      P=np.zeros((N+1,N+1))
      for a in range(j,N+1):
          nu=np.zeros(N+1); nu[a]=1
          for s in range(a,N):
              q=nu[s]; P[a,s]=q; nu[s]=0; nu[s+1:]+=q*pi[s]
          P[a,N]=nu[N]
      e1=max(abs(P[t,s]-G[s][t]/lam[s]) for s in range(j,N) for t in range(j,s))
      p=P[j]
      D=M[N]-M[j]-np.log(d[j,j+1:N]).sum()+np.log(1/eps)
      rec=sum(p[l]*(lam[l]-(N-l)*c[l]+pi[l] @ (np.array([h[i,i] for i in range(l+1,N+1)])-h[l,l+1:])) for l in range(j,N))
      # level identity
      err=0;worst=-9
      for (t0,t1) in ((j,30),(10,50),(20,60),(40,55),(j,60)):
          nu=np.zeros(N+1); nu[j]=1; nus=[None]*(N+2)
          for s in range(j,N+1):
              nus[s]=nu.copy()
              if s<N: q=nu[s]; nu=nu.copy(); nu[s]=0; nu[s+1:]+=q*pi[s]
          A=nus[t1] @ np.where(np.arange(N+1)>=t1,h[t0],0); y=nus[t0] @ np.where(np.arange(N+1)>=t0,h[t0],0)
          rhs=y-sum(p[t]*h[t,t] for t in range(t0,t1))+sum(p[t]*(pi[t] @ h[t,t+1:]) for t in range(t0,t1))
          rhs+=sum(p[s]*(G[s][t]-c[s]) for t in range(t0,t1) for s in range(t+1,t1))
          err=max(err,abs(A-rhs))
          lhs=sum(p[s]*G[s][t] for t in range(t0,t1) for s in range(t+1,t1))
          r=A+ell*p[t0:t1].sum()+sum((s-t0)*p[s]*c[s] for s in range(t0,t1)); worst=max(worst,lhs-r)
      print(kind,'P=G/lam err %.1e'%e1,' record formula err %.1e'%abs(D-rec),' level identity err %.1e'%err,' ineq lhs-rhs max %.3f'%worst,' lam range %.2f %.2f'%(lam[j:N].min(),lam[j:N].max()),' visits %.2f'%p[j:N].sum(),' min pi %.1e'%min(pi[s].min() for s in range(j,N)))
