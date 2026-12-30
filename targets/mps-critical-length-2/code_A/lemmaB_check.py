# Curated by Paata Ivanisvili
# Evidence for Lemma B of constructor_A2.md: sup ||a||_4/||phi||_4 for n alternating runs of length L in Z and 1/2+Z (gaps 3/2).
# phi = Fourier coefficients on Z of f restricted to (0,1); they are computed exactly on a window that contains the frequencies.
import numpy as np
rng=np.random.default_rng(1)
def lam(n,L,gap=1.5):
    out=[];x=0.0
    for i in range(n):
        out+= [x+j for j in range(L)]; x=out[-1]+gap
    return np.array(out)
def op(l,pad):
    N=np.arange(int(np.floor(l[0]))-pad,int(np.ceil(l[-1]))+pad+1)
    d=l[None,:]-N[:,None]
    with np.errstate(divide='ignore',invalid='ignore'):
        A=(np.exp(2j*np.pi*d)-1)/(2j*np.pi*d)
    A[np.abs(d)<1e-12]=1
    return A
def maxratio(A,p,iters=300,starts=3):
    # maximize ||a||_p/||A a||_p for 2<=p by a power-type iteration on the dual problem via least squares steps (heuristic local search)
    best=0
    G=np.linalg.svd(A,full_matrices=False)
    for s in range(starts):
        a=G[2][-1-s].conj()
        lr=None
        w=np.ones(A.shape[0])
        for it in range(iters):
            y=A @ a; r=np.linalg.norm(a,p)/np.linalg.norm(y,p); best=max(best,r)
            wy=(np.abs(y)/np.linalg.norm(y,p)+1e-9)**(p-2)
            wa=(np.abs(a)/np.linalg.norm(a,p))**(p-1)*np.exp(1j*np.angle(a))
            M=(A.conj().T*wy) @ A
            anew=np.linalg.solve(M+1e-13*np.eye(len(a)),wa)
            anew/=np.linalg.norm(anew,p)
            a=0.5*a/np.linalg.norm(a,p)+0.5*anew
    return best
print(" n   L   N   sup l2 ratio   sup l4 ratio (local search)")
for n,L in ((2,8),(2,32),(4,8),(4,32),(8,8),(8,16),(8,32),(16,8),(16,16)):
    l=lam(n,L); A=op(l,2*L+40)
    s=np.linalg.svd(A,compute_uv=False)[-1]
    print(f"{n:3d} {L:4d} {len(l):4d}   {1/s:9.4f}   {maxratio(A,4,iters=40):9.4f}", flush=True)
