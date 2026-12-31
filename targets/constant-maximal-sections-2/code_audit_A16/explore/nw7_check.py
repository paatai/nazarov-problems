# Curated by Paata Ivanisvili
# FFT check of the seven-direction solution of nw7.py (small-amplitude limit of the flat cell equation): for the 7 rays the Fourier coefficients of (d_u g-a_j)^2 at all multiples of p_j vanish.
import numpy as np
from nwave import build, LM
dirs=((0,1),(1,0),(1,-1),(1,-2),(2,-1),(1,-3),(3,-1)); R=np.eye(2); Ks=[8,12,16,20,26]; S=build(dirs,R,Ks[0]); best=(9,None)
for sd in range(40):
    rng=np.random.default_rng(sd); c=rng.normal(size=S['n'])*np.exp(-S['ln']/(1+2*rng.random()))/S['ln']; c/=np.sqrt(2*np.sum(S['ln']**2*c*c)); c,f,a=LM(S,c,1.0,200)
    if f<best[0]: best=(f,c)
c=best[1]
for K in Ks[1:]:
    T=build(dirs,R,K); d=np.zeros(T['n']); pos={p:i for i,p in enumerate(S['pts'])}
    for i,p in enumerate(T['pts']):
        if p in pos: d[i]=c[pos[p]]
    c,f,a=LM(T,d,1.0,300); S=T
n=128; gh=np.zeros((n,n),complex)
for p,v in zip(S['pts'],c): gh[p[0]%n,p[1]%n]+=1j*v; gh[-p[0]%n,-p[1]%n]-=1j*v
k=np.fft.fftfreq(n,1/n); K1,K2=np.meshgrid(k,k,indexing='ij'); d1=(np.fft.ifft2(1j*K1*gh)*n*n).real; d2=(np.fft.ifft2(1j*K2*gh)*n*n).real
print("K=26 weighted residual %.1e, mean |grad g|^2 = %.6f"%(f,(d1**2+d2**2).mean()))
for j,p in enumerate(dirs):
    q=np.array(p,float); u=q/np.linalg.norm(q); du=u[0]*d1+u[1]*d2; out=[]
    for sg in (1,-1):
        F=np.fft.fft2((du-sg*a[j])**2)/n/n; out.append(max(abs(F[(l*p[0])%n,(l*p[1])%n]) for l in range(1,int(52/np.linalg.norm(q))+1)))
    print("  ray",p,"detuning %.4f"%a[j],"largest coefficient of (d_u g-a)^2 on the ray: %.1e"%min(out),"; amplitude of the wave %.3f"%np.sqrt(2*np.sum((S['ln']*c)[S['ray']==j]**2)))
