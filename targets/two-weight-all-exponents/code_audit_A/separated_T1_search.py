# Curated by Paata Ivanisvili
# Hostile audit of n017_A: adversarial search for Theorem 1, p = 2, in a perfectly separated (Cantor) model.
# Tree with b children per node, side 4^{-level}; one sigma-atom and one w-atom in every leaf group; the kernel between two
# different children a, b of P is l(P)^{-n} * polynomial of degree <= deg in (x-c_a)/l(P) and in (y-c_b)/l(P), coefficients free in [-1,1]
# (so a "general smooth kernel": no convolution structure, no sign, no ellipticity).  Masses free.
# maximize ||T||^2/(A2 + T^2 + T*^2), tests on indicators of the groups only (global output), A2 = sup sigma(P)w(P) l(P)^{-2n}.
import torch, sys, itertools
torch.set_default_dtype(torch.float64); torch.set_num_threads(1)
def run(m,b,n,deg,steps,seed,lin=False):
    torch.manual_seed(seed); G=torch.Generator().manual_seed(1000*m+seed)
    N=b**m; r=4.0
    dig=torch.stack([(torch.arange(N)//b**(m-1-l))%b for l in range(m)],1)          # digits
    corners=torch.tensor(list(itertools.product([0.,1.],repeat=n)))[:b]*(1-1/r)+0.5/r - 0.0
    # centre of children relative to the parent's lower corner, side of child = 1/r
    pos=torch.zeros(N,n); 
    for l in range(m): pos+= (corners[dig[:,l]]-0.5/r)*r**(-l)
    px=pos+r**(-m)*torch.rand(N,n,generator=G); py=pos+r**(-m)*torch.rand(N,n,generator=G)
    mon=[k for k in itertools.product(range(deg+1),repeat=n) if sum(k)<=deg]; q=len(mon)
    def feat(p,l):  # monomials of (p - centre of its level-(l+1) cube)/l(P)
        base=torch.zeros(N,n)
        for i in range(l+1): base+=(corners[dig[:,i]]-0.5/r)*r**(-i)
        u=(p-(base+0.5*r**(-l-1)))*r**l*r*2            # normalized to [-1,1]
        return torch.stack([torch.stack([u[:,i]**k[i] for i in range(n)],0).prod(0) for k in mon],1)
    FX=[feat(px,l) for l in range(m)]; FY=[feat(py,l) for l in range(m)]
    node=[torch.arange(N)//b**(m-l) for l in range(m+1)]
    masks=[(node[l][:,None]==node[l][None,:])&(node[l+1][:,None]!=node[l+1][None,:]) for l in range(m)]
    ls=torch.randn(N)-0.5*m; lw=torch.randn(N)-0.5*m-2*n*0*m; dg=torch.randn(N)*.1
    ls=ls-n*m*0.7; lw=lw-n*m*0.7
    C=[torch.randn(b**l,b,b,q,q)*.5 for l in range(m)]
    par=[ls,lw,dg]+C
    for x in par: x.requires_grad_(True)
    opt=torch.optim.Adam(par,lr=0.04); best=0
    Inc=torch.cat([ (node[l][None,:]==torch.arange(b**l)[:,None]).double() for l in range(m+1)],0)   # groups x points
    side=torch.cat([torch.full((b**l,),r**(-l)) for l in range(m+1)])
    for t in range(steps):
        s=torch.exp(ls); w=torch.exp(lw)
        K=torch.diag(torch.tanh(dg)*r**(n*m))
        for l in range(m):
            c=torch.tanh(C[l])[node[l]]                    # N,b,b,q,q
            ca=c[torch.arange(N),dig[:,l]]                 # N,b,q,q
            row=torch.einsum('iq,ibqp->ibp',FX[l],ca)      # N,b,p
            val=torch.einsum('ijp,jp->ij',row[:,dig[:,l]],FY[l])/ (1.0)
            K=K+torch.where(masks[l],val*r**(n*l),torch.zeros(()))
        T1=K @ (s[:,None]*Inc.T); T1s=(K.T @ (w[:,None]*Inc.T))
        ts=(w[:,None]*T1**2).sum(0)/(Inc @ s); tw=(s[:,None]*T1s**2).sum(0)/(Inc @ w)
        A=(Inc @ s)*(Inc @ w)*side**(-2*n)
        M=torch.sqrt(w)[:,None]*K*torch.sqrt(s)[None,:]
        nn=torch.linalg.svdvals(M)[0]**2
        p=4*2**(4*t/steps)
        sm=lambda v:(v.max().detach())*((v/v.max().detach())**p).sum()**(1/p)
        loss=-(torch.log(nn)-torch.log(sm(ts)+sm(tw)+sm(A)))
        opt.zero_grad(); loss.backward(); opt.step()
        val=(nn/(ts.max()+tw.max()+A.max())).item(); best=max(best,val)
        if t==int(.7*steps):
            for g in opt.param_groups: g['lr']=.015
    return best
if __name__=='__main__':
    b,n,deg=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); ms=[int(x) for x in sys.argv[4].split(',')]; ns=int(sys.argv[5]); st=int(sys.argv[6])
    for m in ms:
        r=[run(m,b,n,deg,st,s) for s in range(ns)]
        print(f'b={b} n={n} deg={deg} depth={m}: best ||T||^2/(A2+T^2+T*^2) = {max(r):.3f}  {["%.2f"%x for x in r]}',flush=True)
