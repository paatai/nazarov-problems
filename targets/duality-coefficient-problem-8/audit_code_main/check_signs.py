# Curated by Paata Ivanisvili
# Theorem A (duality-coefficient-problem-8, Section 1A): blocks, weights tau, random signs. Adversarial data: large spill into both neighbouring blocks.
import numpy as np, itertools
rng=np.random.default_rng(7)
def run(delta, blocks=6, size=3, gens=40):
    beta=delta/4; r=1+beta; m=blocks*size; J=[range(k*size,(k+1)*size) for k in range(blocks)]
    sig=[r**(-k) for k in range(blocks)]; tau=np.repeat(sig,size); W=[]
    for k in range(blocks):
        G=np.zeros((gens,m))
        for l in range(blocks):                                   # l>=k+2: tail allowed by (iii) with index l-1 (blocks numbered from 1)
            amp=1.0 if l==k else (1.5 if l in (k-1,k+1) else (0.7 if l<k else np.sqrt(beta*2.0**(-l)*r**(-2*l)/size)*.5))
            G[:,J[l]]=amp*rng.normal(size=(gens,size))/(1 if l<=k+1 else 3)
        G/=np.maximum(1,np.linalg.norm(G,axis=1))[:,None]; W.append(G)
    # constant c of (ii): min over b in the block of max_G sum b_j |G_j| (sampled, then divided by 1-beta)
    c=1
    for k in range(blocks):
        b=abs(rng.normal(size=(20000,size))); b/=np.linalg.norm(b,axis=1)[:,None]; c=min(c,(b @ abs(W[k][:,J[k]]).T).max(1).min()*0.98/(1-beta))
    worstA2=9; worstN=0; meanN2=0; meanA=9; signs=np.array(list(itertools.product((1,-1),repeat=blocks)))
    for t in range(4000):
        b=abs(rng.normal(size=m))*np.exp(rng.normal(size=m)*2)*(rng.random(m)<rng.uniform(.2,1)); 
        if b.sum()==0: continue
        b/=np.linalg.norm(b); th=np.array([np.linalg.norm(b[J[k]]) for k in range(blocks)]); V=np.zeros((blocks,m))
        for k in range(blocks):
            if th[k]>0: V[k]=sig[k]*th[k]*W[k][np.argmax(abs(W[k][:,J[k]]) @ b[J[k]])]
        F=signs @ V/tau; N=np.linalg.norm(F,axis=1); A=abs(F) @ b; meanN2=max(meanN2,(N**2).mean()); meanA=min(meanA,A.mean()/c)
        i=np.argmax(A/N); worstA2=min(worstA2,A[i]/N[i]/c)
    return c,meanN2,1+3*beta,meanA,1-beta,worstA2,1-delta
for d in (0.5,0.2,0.05):
    print('delta=%.2f  c=%.3f | max E N^2 = %.4f (claim <= %.4f) | min E A/c = %.4f (claim >= %.4f) | min over b of best A/(cN) = %.4f (claim >= %.2f)'%((d,)+run(d)))
