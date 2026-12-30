# Curated by Paata Ivanisvili
# Adversarial search for Lemma 3 (and Lemma 2): fixed random matrix measure, optimize the rank-one forms Lambda_P.
# For a given measure the best Lambda for a given phi is an SDP; here: alternating ascent
#  - phi = top eigenvector of sum y*Lambda y,  - multiplicative update Lambda_P -> favour y_P(phi), then normalize so that LL_P <= sigma(P).
import numpy as np, sys
from lemmas123 import measure, psd_pow
def setup(t,S,r,depth):
    n=len(t); V=[np.hstack([np.eye(r),np.exp(-2j*np.pi*x)*np.eye(r)]) for x in t]
    H=[V[k].conj().T @ S[k] @ V[k] for k in range(n)]; sh=[psd_pow(S[k],.5) for k in range(n)]
    F=np.zeros((2*r,n*r),complex)
    for k in range(n): F[:,k*r:(k+1)*r]=V[k].conj().T @ sh[k]
    w,U=np.linalg.eigh(sum(H)); Xb=U[:,w>1e-11*w.max()]; d=Xb.shape[1]
    nodes={}
    for j in range(depth+1):
        for k in range(n): nodes.setdefault((j,int(t[k]*2**j)),[]).append(k)
    sig={P:Xb.conj().T @ sum(H[k] for k in ks) @ Xb for P,ks in nodes.items()}
    m={};g={};y={};Y={}; par=lambda P:(P[0]-1,P[1]//2)
    for P in sorted(nodes):
        G=np.zeros((2*r,n*r),complex)
        for k in nodes[P]: G[:,k*r:(k+1)*r]=F[:,k*r:(k+1)*r]
        G=Xb.conj().T @ G; top=P[0]==0
        m[P]=sig[P]+(0 if top else m[par(P)]/4)
        g[P]=np.linalg.solve(m[P],G+(0 if top else m[par(P)] @ g[par(P)]/4))
        q=psd_pow(sig[P],.5); pr=psd_pow(sig[P],0.0,1e-11)
        y[P]=pr @ (psd_pow(sig[P],-1,1e-11) @ G-g[P]); Y[P]=np.eye(d)-np.linalg.solve(m[P],sig[P])
    ch={P:[Q for Q in nodes if Q[0]==P[0]+1 and Q[1]//2==P[1]] for P in nodes}
    return nodes,sig,Y,y,ch,d
def B3(nodes,sig,Y,ch,Lam):
    LL={};b=0
    for P in sorted(nodes,reverse=True):
        In=Lam[P]+sum((LL[C] for C in ch[P]),0*Lam[P]); LL[P]=Y[P].conj().T @ In @ Y[P]
        qi=psd_pow(sig[P],-.5,1e-10); b=max(b,np.linalg.eigvalsh(qi @ LL[P] @ qi).max())
    return b
def attack(t,S,r,depth,steps,rng):
    nodes,sig,Y,y,ch,d=setup(t,S,r,depth)
    vec={P:psd_pow(sig[P],.5) @ (rng.normal(size=d)+1j*rng.normal(size=d)) for P in nodes}
    val=lambda v:(lambda L:np.linalg.eigvalsh(sum(y[P].conj().T @ L[P] @ y[P] for P in nodes)).max()/max(B3(nodes,sig,Y,ch,L),1e-300))({P:np.outer(v[P],v[P].conj()) for P in nodes})
    best=val(vec); sc=.5
    for it in range(steps):
        P0=list(nodes)[rng.integers(len(nodes))]; new=dict(vec)
        if rng.random()<.5: new[P0]=vec[P0]*np.exp(rng.normal()*2*sc)
        else: new[P0]=vec[P0]+sc*np.linalg.norm(vec[P0])*(lambda q:q/np.linalg.norm(q+1e-300))(psd_pow(sig[P0],.5) @ (rng.normal(size=d)+1j*rng.normal(size=d)))
        b=val(new)
        if b>best: best,vec=b,new
    return best
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1]))
    for r in (1,2):
        for (n,depth) in ((3,4),(5,6),(8,9)):
            out=[]
            for trial in range(3):
                t,S=measure(['random','lacunary','cluster'][trial%3],n,r,depth); out.append(attack(t,S,r,depth,350,rng))
            print('r=%d n=%d depth=%d  best ratios Lemma 3:'%(r,n,depth),np.round(out,3),flush=True)
