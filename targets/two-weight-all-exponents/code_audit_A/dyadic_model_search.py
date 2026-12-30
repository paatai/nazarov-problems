# Curated by Paata Ivanisvili
# Hostile audit of n017_A: adversarial search in the dyadic model of Section 5.0.
# maximize ||V||^2 / max(C_N, C_LT) by gradient ascent; w = exponent in (N): weight 2^{w d(l,P)} (w = 1: the text; w = 0: calibration, false theorem)
import torch, sys, math
torch.set_default_dtype(torch.float64); torch.set_num_threads(1)
def run(m,D,w,q=1,steps=1500,seed=0,init=None):
    torch.manual_seed(seed)
    n=2**m
    lev=torch.cat([torch.full((2**j,),j) for j in range(m+1)]); pos=torch.cat([torch.arange(2**j) for j in range(m+1)])
    nn_=len(lev); off=[2**j-1 for j in range(m+1)]
    # leaves: q per node
    Ql=torch.arange(nn_).repeat(q); Ll=lev[Ql]; Pl=pos[Ql]; nl=len(Ql)
    # incidence leaf-node: l in S iff level(S)<=level(Q) and prefix
    inc=torch.zeros(nl,nn_); 
    for j in range(m+1):
        ok=Ll>=j
        idx=torch.where(ok)[0]; anc=off[j]+(Pl[idx]>>(Ll[idx]-j))
        inc[idx,anc]=1.
    strict=inc.clone(); strict[torch.arange(nl),Ql]=0
    d=(Ll[:,None]-lev[None,:]).clamp(min=0).double()
    cub=torch.zeros(nn_,n)
    for j in range(m+1):
        for i in range(2**j): cub[off[j]+i,i*2**(m-j):(i+1)*2**(m-j)]=1.
    # node-node: strict ancestors
    nanc=torch.zeros(nn_,nn_)
    for j in range(1,m+1):
        for i in range(2**j):
            for k in range(j): nanc[off[j]+i,off[k]+(i>>(j-k))]=1.
    if init is None:
        ls=torch.randn(n)*1.0; v=torch.randn(nl,D)*torch.exp(torch.randn(nl,1)); kap=torch.randn(nl); mu=torch.randn(nn_,D)
    else: ls,v,kap,mu=[x.clone() for x in init(m,D,nl,nn_,lev,Ql,cub,nanc)]
    par=[ls,v,kap,mu]
    for x in par: x.requires_grad_(True)
    opt=torch.optim.Adam(par,lr=0.03)
    best=0
    def ev():
        sig=torch.exp(ls); sS=cub @ sig                       # sigma(S)
        inside=inc
        A=(inside*2.0**(w*d)).T @ (v**2)                      # nn x D
        cN=(mu**2*A/sS[:,None])                             # (N)
        M=nanc @ mu                                           # M(S) = sum over strict ancestors
        yl=kap[:,None]+ (v*M[Ql]).sum(1)[:,None]-v @ M.T      # y^S_l, valid where inc
        cLT=((yl**2)*inside).sum(0)/sS
        avg=cub/sS[:,None]                                  # f_P = avg @ (sig f)
        # V: l -> kap f_Q + v . sum_{P>Q} f_P mu_P ; as matrix on normalized L2(sigma)
        W=(nanc[:,:,None]*mu[None,:,:])                     # nn x nn x D
        row=torch.einsum('ld,lpd->lp',v,W[Ql])
        mat=(kap[:,None]*avg[Ql]+row @ avg)*torch.sqrt(sig)[None,:]
        s=torch.linalg.svdvals(mat)[0]**2
        return s,cN,cLT
    for t in range(steps):
        p=4*2**(4*t/steps)
        s,cN,cLT=ev()
        c=torch.cat([cN.reshape(-1),cLT]); top=c.max().detach()
        den=top*((c/top)**p).sum()**(1/p)
        loss=-(torch.log(s)-torch.log(den))
        opt.zero_grad(); loss.backward(); opt.step()
        r=(s/c.max()).item()
        if r>best: best=r
        if t==int(steps*.7):
            for gq in opt.param_groups: gq['lr']=0.01
    return best
if __name__=='__main__':
    D=int(sys.argv[1]); w=float(sys.argv[2]); ms=[int(x) for x in sys.argv[3].split(',')]; ns=int(sys.argv[4]); st=int(sys.argv[5])
    for m in ms:
        b=[run(m,D,w,seed=s,steps=st) for s in range(ns)]
        print(f'D={D} weight 2^({w} d) depth m={m}: best ||V||^2/max(C_N,C_LT) = {max(b):.3f}   all {["%.2f"%x for x in b]}',flush=True)
