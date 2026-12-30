# Curated by Paata Ivanisvili
# Random test (not part of a proof) of the construction in Lemma 2 and of the inequality R_I >= m_I * mean_J |phi_J|.
import numpy as np
rng=np.random.default_rng(3)
def rand_data(n,N,Q,c0,cls):
    """levels[k]: arrays phi,psi of length N^k ; weight on the finest level with A1 constant <= Q"""
    phi=[np.zeros(1)]; psi=[np.array([-c0])]
    for k in range(n):
        s=c0*rng.choice([0.05,0.3,1.0])
        D=rng.normal(size=(N**k,N))*s; D-=D.mean(1,keepdims=True)
        D*=(rng.random((N**k,1))<0.7)
        eps=rng.choice([-1.,1.],size=(N**k,1)) if cls=="pm" else rng.uniform(-1,1,(N**k,1))
        phi.append((phi[-1][:,None]+D).ravel()); psi.append((psi[-1][:,None]+eps*D).ravel())
    w=np.exp(rng.normal(size=N**n)*rng.choice([0.3,1,2]))
    for _ in range(60):                       # raise the weight until <w>_K <= Q min_K w for all K
        new=w.copy()
        for k in range(n+1):
            A=new.reshape(N**k,-1); A=np.maximum(A,A.mean(1,keepdims=True)/(Q*(1-1e-9))); new=A.ravel()
        if np.allclose(new,w,rtol=1e-13,atol=0): break
        w=new
    return phi,psi,w
def a1(w,N):
    n=round(np.log(len(w))/np.log(N)); return max((w.reshape(N**k,-1).mean(1)/w.reshape(N**k,-1).min(1)).max() for k in range(n+1))
def winning(x,y,w,m,N,L):
    """explicit datum on N^L cells: start x, y>0, mean w, min m, cost m|x|; psi=y+|x|>=0 off the last cube"""
    M=N**L; u=(w-m/M)/(1-1/M); om=np.full(M,u); om[0]=m; ph=np.zeros(M); ph[0]=x*M
    ps=np.full(M,y+abs(x)); ps[0]=y-abs(x)*(M-1); return ph,ps,om
bad=0; tests=0; worst=0
for N,n,L in [(2,6,4),(4,3,2)]:
  for cls in ["pm","le1"]:
    for _ in range(1500):
        Q=rng.choice([1.2,2.,6.]); c0=1.0; c1=rng.uniform(0.05,0.95)
        phi,psi,w=rand_data(n,N,Q,c0,cls)
        if a1(w,N)>Q*(1+1e-9): continue
        M=N**n; S=N**L; W2=np.repeat(w,S).astype(float); P2=np.repeat(phi[n],S); Y2=np.repeat(psi[n]+c1,S)
        done=np.zeros(M,bool); I_w=0.; R=(abs(phi[n])*w).mean()
        for k in range(n):
            for i in range(N**k):
                a,b=i*M//N**k,(i+1)*M//N**k
                if done[a]: continue
                ch=psi[k+1][i*N:(i+1)*N]
                if (ch>-c1).any():
                    assert psi[k][i]<=-c1+1e-12
                    done[a:b]=True; wi=w[a:b].mean(); mi=w[a:b].min(); I_w+=wi/N**k; J1=int(np.argmax(ch>-c1)); ln=(b-a)//N
                    assert (abs(phi[n][a:b])*w[a:b]).mean()>=mi*abs(phi[k+1][i*N:(i+1)*N]).mean()*(1-1e-9)
                    for j in range(N):
                        lo,hi=(a+j*ln)*S,(a+(j+1)*ln)*S; x=phi[k+1][i*N+j]; y=ch[j]+c1
                        if j!=J1: W2[lo:hi]=mi; P2[lo:hi]=x; Y2[lo:hi]=y
                        else:
                            ph,ps,om=winning(x,y,wi,mi,N,L); r=ln*S//len(ph)
                            P2[lo:hi]=np.repeat(ph,r); Y2[lo:hi]=np.repeat(ps,r); W2[lo:hi]=np.repeat(om,r)
        assert not ((psi[n]>=0)&~done).any()
        P1=(W2*(Y2>=0)).mean(); R1=(abs(P2)*W2).mean(); tests+=1
        ok=a1(W2,N)<=Q*(1+1e-8) and P1>=I_w/N*(1-1.0/S)-1e-12 and R1<=R*(1+1e-9)+1e-12 and abs(P2.mean())<1e-9 and abs(Y2.mean()+c0-c1)<1e-9
        bad+=not ok
        if R>0: worst=max(worst,I_w*(c0-c1)/(N*R)/(2*Q))
print("tests",tests,"failures",bad,"; max of sum|I|w_I*(c0-c1)/(2^d R) divided by 2Q (allowed: C/2Q > 1):",round(worst,4))
