# Curated by Paata Ivanisvili
# Evidence for Theorem 7 of constructor_A4.md: runs of length L with all gaps 5/3 (cosets of (1/3)Z, n = 3, exponent q = 6).
# Local search for the largest quotient ||a||_p / ||(phi(m))_{m in Z}||_p, phi = Fourier coefficients of f on (0,1).
import numpy as np, sys
def lam(nr,L,gap):
    out=[];x=0.0
    for i in range(nr):
        out+=[x+j for j in range(L)]; x=out[-1]+gap
    return np.array(out)
def op(l,pad):
    N=np.arange(int(np.floor(l[0]))-pad,int(np.ceil(l[-1]))+pad+1)
    d=l[None,:]-N[:,None]
    with np.errstate(divide='ignore',invalid='ignore'):
        A=(np.exp(2j*np.pi*d)-1)/(2j*np.pi*d)
    A[np.abs(d)<1e-9]=1
    return A
def maxratio(A,p,iters,starts=3):
    best=0; V=np.linalg.svd(A,full_matrices=False)[2]
    for s in range(starts):
        a=V[-1-s].conj()
        for it in range(iters):
            y=A @ a; best=max(best,np.linalg.norm(a,p)/np.linalg.norm(y,p))
            wy=(np.abs(y)/np.linalg.norm(y,p)+1e-6)**(p-2)
            wa=(np.abs(a)/np.linalg.norm(a,p))**(p-1)*np.exp(1j*np.angle(a))
            M=(A.conj().T*wy) @ A
            b=np.linalg.solve(M+1e-12*np.eye(len(a)),wa); b/=np.linalg.norm(b,p)
            a=0.6*a/np.linalg.norm(a,p)+0.4*b
    return best
gap=5/3
print("runs  L    N   sup l2 quotient  sup l6 quotient (local search)",flush=True)
for nr,L in ((2,8),(2,32),(4,8),(4,16),(4,32),(6,32),(9,8),(9,16)):
    l=lam(nr,L,gap); A=op(l,2*L+40)
    s=np.linalg.svd(A,compute_uv=False)[-1]
    print(f"{nr:4d} {L:3d} {len(l):4d}   {1/s:10.4f}     {maxratio(A,6,40):10.4f}",flush=True)
