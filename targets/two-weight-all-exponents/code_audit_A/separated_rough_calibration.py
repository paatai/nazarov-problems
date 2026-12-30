# Curated by Paata Ivanisvili
# Calibration for separated_T1_search.py: the same model, but the kernel only satisfies the size bound |k(x,y)| <= l(P)^{-n} (no smoothness at all).
import torch, sys
torch.set_default_dtype(torch.float64); torch.set_num_threads(1)
def run(m,b,n,steps,seed):
    torch.manual_seed(seed); N=b**m; r=4.0
    node=[torch.arange(N)//b**(m-l) for l in range(m+1)]
    lev=torch.zeros(N,N)
    for l in range(1,m+1): lev+= (node[l][:,None]==node[l][None,:]).double()
    size=r**(n*lev)
    ls=torch.randn(N)-0.5*m-n*m*0.7; lw=torch.randn(N)-0.5*m-n*m*0.7; c=torch.randn(N,N)*.5
    par=[ls,lw,c]
    for x in par: x.requires_grad_(True)
    opt=torch.optim.Adam(par,lr=0.04); best=0
    Inc=torch.cat([(node[l][None,:]==torch.arange(b**l)[:,None]).double() for l in range(m+1)],0)
    side=torch.cat([torch.full((b**l,),r**(-l)) for l in range(m+1)])
    for t in range(steps):
        s=torch.exp(ls); w=torch.exp(lw); K=torch.tanh(c)*size
        T1=K @ (s[:,None]*Inc.T); T1s=(K.T @ (w[:,None]*Inc.T))
        ts=(w[:,None]*T1**2).sum(0)/(Inc @ s); tw=(s[:,None]*T1s**2).sum(0)/(Inc @ w); A=(Inc @ s)*(Inc @ w)*side**(-2*n)
        nn=torch.linalg.svdvals(torch.sqrt(w)[:,None]*K*torch.sqrt(s)[None,:])[0]**2
        p=4*2**(4*t/steps); sm=lambda v:(v.max().detach())*((v/v.max().detach())**p).sum()**(1/p)
        loss=-(torch.log(nn)-torch.log(sm(ts)+sm(tw)+sm(A)))
        opt.zero_grad(); loss.backward(); opt.step()
        best=max(best,(nn/(ts.max()+tw.max()+A.max())).item())
        if t==int(.7*steps):
            for g in opt.param_groups: g['lr']=.015
    return best
b,n=int(sys.argv[1]),int(sys.argv[2])
for m in [int(x) for x in sys.argv[3].split(',')]:
    R=[run(m,b,n,int(sys.argv[5]),s) for s in range(int(sys.argv[4]))]
    print(f'rough kernel, b={b} n={n} depth={m}: best ratio {max(R):.3f} {["%.2f"%x for x in R]}',flush=True)
