# Curated by Paata Ivanisvili
# Tries to refute Proposition 3.1 and the steps of its proof (floating point), with pairs A, B that have many popular differences.
import numpy as np, collections
from helpers import rng, greedy_B3, make_B, R_of
def family(n,N,mode,A,B):
    if mode=='pairs':       # gamma = (e_a + e_{a-k})/sqrt2 for disjoint pairs, then random rotation
        V=[]; used=set(); idx={x:i for i,x in enumerate(A+B)}
        for a in A:
            for b in B:
                if a not in used and b not in used and (a-b) in pop:
                    v=np.zeros(n,complex); v[idx[a]]=1/np.sqrt(2); v[idx[b]]=np.exp(2j*np.pi*rng.random()*0)/np.sqrt(2); V.append(v); used|={a,b}; break
        V=np.array(V[:N]).T
        return V if V.size else None
    G=rng.normal(size=(n,N))+1j*rng.normal(size=(n,N)); return np.linalg.qr(G)[0]
worst=0; tests=0; mxS=0; fails=[]
for trial in range(400):
    nA=int(rng.integers(5,16)); A=greedy_B3(nA,4000 if nA<12 else 20000); sh=[int(x) for x in rng.choice(np.arange(1,3000),int(rng.integers(1,7)),replace=False)]; pop=set(sh)
    R=int(rng.integers(1,5)); B=make_B(A,sh,1.0,R,int(rng.integers(0,6)),4000)
    if len(B)<2: continue
    R=max(1,R_of(B)); L=A+B; n=len(L)
    for mode in ('random','pairs'):
        N=int(rng.integers(1,max(2,n//2+1))); V=family(n,N,mode,A,B)
        if V is None: continue
        N=V.shape[1]; rho=V @ V.conj().T/N; d=np.real(np.diag(rho)); sA=set(A); iA={a:i for i,a in enumerate(A)}; iB={b:nA+i for i,b in enumerate(B)}
        w=collections.defaultdict(complex); s=collections.defaultdict(float)
        for a in A:
            for b in B: w[a-b]+=rho[iA[a],iB[b]]; s[a-b]+=d[iA[a]]
        for tau in (1,.5,.2,.1,.05,.02,.01,min(1,max(s.values())*1.0001)):
            S={k for k in s if s[k]>=tau}; K=[k for k in s if k not in S]; lhs=sum(abs(w[k])**2 for k in K); rhs=(R*(tau+2/N))**(1/3)+1/N; tests+=1; worst=max(worst,lhs/rhs)
            if lhs>rhs*(1+1e-9): fails.append(('main',trial,mode,tau))
            c=int(np.ceil(2/tau))
            if N>=R*c*c and len(S)>=c: fails.append(('S',trial))
            Bp=[b for b in B if d[iB[b]]>1e-14]; kk={k:i for i,k in enumerate(K)}; Y=np.zeros((len(Bp),len(K)),complex)
            for i,b in enumerate(Bp):
                for a in A:
                    if a-b in kk: Y[i,kk[a-b]]=rho[iA[a],iB[b]]/np.sqrt(d[iB[b]])
            if not len(Bp) or not K: continue
            Z=Y @ Y.conj().T; Z-=np.diag(np.diag(Z)); ev=np.linalg.eigvalsh(Z); u=np.sqrt(np.array([d[iB[b]] for b in Bp])); y=np.real(u @ Z @ u)
            sumd=sum(abs(rho[iA[a],iB[b]])**2 for a in A for b in B if a-b in kk)
            ok=(abs(lhs-(sumd+y))<1e-9 and ev[0]>=-1/N-1e-9 and (ev**2).sum()<=R+1e-9 and (ev**3).sum()<=R*(tau+1/N)+1e-9 and ev[-1]>=y-1e-9)
            if not ok: fails.append(('step',trial,mode,tau))
print('tests',tests,' largest LHS/RHS in (3.1): %.4f'%worst,' failures:',fails[:5])
