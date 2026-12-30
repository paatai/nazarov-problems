# Curated by Paata Ivanisvili
# Lemma 3.1: exact constants (b) sum ||D_S f||^2_alpha <= C ||f||^2_alpha on random non-doubling trees, as a generalized eigenvalue problem;
# and the Carleson sums (3.2). The weight alpha is built so that <alpha><1/alpha> <= A0 on all nodes.
import numpy as np
rng=np.random.default_rng(1)
def build(depth,A0,skew):
    # returns atoms' sigma and alpha, by splitting (X,Y) in the domain 1<=XY<=A0
    atoms=[]
    def rec(X,Y,s,d,path):
        if d==0 or X*Y<1+1e-9:
            # two-valued density realising (X,Y): alpha in {a,b} with prob 1/2 each: a+b=2X, 1/a+1/b=2Y -> ab = X/Y
            q=X/Y; r=np.sqrt(max(X*X-q,0)); a,b=X+r,X-r
            atoms.append((s/2,a,path+'L')); atoms.append((s/2,b,path+'R')); return
        for _ in range(200):
            p=rng.random()**skew
            if rng.random()<.5: p=1-p
            p=min(max(p,1e-9),1-1e-9)
            x1=X*np.exp(rng.normal()*rng.choice([.1,.5,2])); y1=Y*np.exp(rng.normal()*rng.choice([.1,.5,2]))
            x2=(X-p*x1)/(1-p); y2=(Y-p*y1)/(1-p)
            if x2>0 and y2>0 and 1<=x1*y1<=A0 and 1<=x2*y2<=A0:
                rec(x1,y1,s*p,d-1,path+'0'); rec(x2,y2,s*(1-p),d-1,path+'1'); return
        rec(X,Y,s,0,path)
    rec(1.0,np.sqrt(A0),1.0,depth,'')
    return atoms
def consts(at):
    s=np.array([a[0] for a in at]);al=np.array([a[1] for a in at]);pa=[a[2] for a in at]
    nodes=sorted({p[:k] for p in pa for k in range(len(p)+1)},key=len)
    n=len(at); Q=np.zeros((n,n)); A0=0; cs={}
    idx={nd:np.array([i for i,p in enumerate(pa) if p.startswith(nd)]) for nd in nodes}
    for nd in nodes:
        I=idx[nd]; X=(s[I] @ al[I])/s[I].sum(); Y=(s[I]/al[I]).sum()/s[I].sum(); A0=max(A0,X*Y)
        ch=[c for c in (nd+'0',nd+'1',nd+'L',nd+'R') if c in idx]
        if not ch: continue
        D=np.zeros((len(ch),n)); w=[]; c=0
        for k,h in enumerate(ch):
            H=idx[h]; D[k,H]+=s[H]/s[H].sum(); D[k,I]-=s[I]/s[I].sum(); w.append((s[H]*al[H]).sum())
            Yh=(s[H]/al[H]).sum()/s[H].sum(); Xh=(s[H] @ al[H])/s[H].sum(); c+=s[H].sum()*Xh*(Yh-Y)**2
        Q+=(D.T*np.array(w)) @ D; cs[nd]=c
    M=np.sqrt(s*al); b=np.linalg.eigvalsh(Q/np.outer(M,M)).max()
    car=max(sum(cs[k] for k in cs if k.startswith(nd))/(s[idx[nd]]/al[idx[nd]]).sum() for nd in cs)
    return A0,b,car
for A0 in (2,5,20):
    for depth in (2,4,6,8):
        best=(0,0)
        for t in range(150 if depth<8 else 25):
            a,b,c=consts(build(depth,A0,rng.choice([1,3,8])))
            best=(max(best[0],b),max(best[1],c))
        print('A0<=%g depth %d: max constant in (b) %.3f, max Carleson quotient (3.2) %.3f'%(A0,depth,*best),flush=True)
