# Curated by Paata Ivanisvili.  Checks (evidence only): identity (6.1), XU-UX=K, rank 3 (random data), and the norm of the pattern on the line.
import numpy as np
rng=np.random.default_rng(1); M=300; J=3
cr=lambda *s: rng.normal(size=s)+1j*rng.normal(size=s)
a=cr(J,M); b=cr(J,M); c=cr(J,M)
def bold(n):
    A=a[:n].sum(0); B=b[:n].sum(0); C=sum((c[j]-a[j]*b[:j].sum(0) for j in range(n)),np.zeros(M,complex)); return A,B,C
def k(A,B,C): return C[None,:]-C[:,None]+B[:,None]*(A[None,:]-A[:,None])   # rows x', columns x
err=0
for n in range(1,J+1):
    d=k(*bold(n))-k(*bold(n-1)) if n>1 else k(*bold(1))
    j=n-1; am=a[:j].sum(0); bm=b[:j].sum(0)
    kj=k(a[j],b[j],c[j]); rj=b[j][:,None]*(am[None,:]-am[:,None])-a[j][None,:]*(bm[None,:]-bm[:,None])
    err=max(err,abs(d-kj-rj).max())
print("identity (6.1), max error:",err)
x=np.sort(rng.uniform(0,2*np.pi,M)); z=np.exp(1j*x); wt=rng.uniform(size=M); wt/=wt.sum()
Kk=k(*bold(J)); D=z[None,:]-z[:,None]; np.fill_diagonal(D,1); X=Kk/D*wt[None,:]; Kop=Kk*wt[None,:]
print("max|XU-UX-K|:",abs(X*z[None,:]-z[:,None]*X-Kop).max()," singular values of K:",np.linalg.svd(Kop,compute_uv=False)[:5])
# pattern on the line: fibre r in (0,1): H_r = sgn(D+r)
M=1024; w=2*np.pi*(np.arange(M)+0.5)/M; z=np.exp(1j*w); fr=np.fft.fftfreq(M,1/M); F=np.exp(1j*np.outer(w,fr))/np.sqrt(M)
s0=np.sign(fr); s0[M//2]=0; H0=(F*s0)@F.conj().T
chi=np.sign(np.sin(w)); p=z*(1-z**2)**2*(z**2-1/7); q=z**2*(1-z**2)**2; A=(1+chi)*p; B=(1-chi)*np.conj(q)
aa=H0@A; bb=H0@B; cc=-H0@(bb*A)
for r in (0,0.5):
    s=np.sign(fr+r); s[M//2]=0; H=(F*s)@F.conj().T
    T=H*cc[None,:]-cc[:,None]*H+bb[:,None]*(H*aa[None,:]-aa[:,None]*H)
    print("fibre r=",r,"norm of the pattern:",round(np.linalg.norm(T,2),3))
