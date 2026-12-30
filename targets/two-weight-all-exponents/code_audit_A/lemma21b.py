# Curated by Paata Ivanisvili
# Hostile audit of n017_A: Lemma 2.1(b) on non-homogeneous binary trees: maximize sum ||D_S f||_alpha^2/||f||_alpha^2 / A0^2, A0 = max <alpha><1/alpha>
import torch
torch.set_default_dtype(torch.float64); torch.set_num_threads(1)
def run(m,seed,steps=700):
    torch.manual_seed(seed); n=2**m
    ls=(torch.randn(n)*2).requires_grad_(True); la=(torch.randn(n)*1.5).requires_grad_(True)
    ind=[torch.zeros(2**j,n) for j in range(m+1)]
    for j in range(m+1):
        for i in range(2**j): ind[j][i,i*2**(m-j):(i+1)*2**(m-j)]=1.
    opt=torch.optim.Adam([ls,la],lr=.05); best=0
    for t in range(steps):
        s=torch.softmax(ls,0); a=torch.exp(la-la.mean()); E=[]; A=[]
        for j in range(m+1):
            sS=ind[j] @ s; E.append(ind[j].T @ (ind[j]*s[None,:]/sS[:,None])); A.append((ind[j] @ (s*a))*(ind[j] @ (s/a))/sS**2)
        A=torch.cat(A); W=s*a; B=torch.zeros(n,n)
        for j in range(m): 
            D=E[j+1]-E[j]; B=B+D.T @ (W[:,None]*D)
        r=torch.rsqrt(W); lam=torch.linalg.eigvalsh(r[:,None]*B*r[None,:])[-1]
        p=8*2**(3*t/steps); A0=A.max().detach()*((A/A.max().detach())**p).sum()**(1/p)
        loss=-(torch.log(lam)-2*torch.log(A0)); opt.zero_grad(); loss.backward(); opt.step()
        best=max(best,(lam/A.max()**2).item())
    return best,A.max().item(),lam.item()
for m in range(1,8):
    r=[run(m,s) for s in range(2)]; print(m,['ratio %.3f (A0=%.2f, sum=%.2f)'%x for x in r],flush=True)
