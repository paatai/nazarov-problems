# Curated by Paata Ivanisvili
# p = V_Lambda(t_1..t_N, .) with N positive real zeros; V_theta(0) = net change of arg p on the line through 0 with direction theta (normalised by the dominant terms)
import numpy as np, sys
from mpmath import mp, matrix, det, mpf, mpc
def coeffs(L,t):
    mp.dps=60; n=len(L); N=n-1
    # solve sum_j c_j e^{i l_j t_k}=0, k=1..N by cofactors
    A=[[mp.expj(mpf(l)*mpf(x)) for l in L] for x in t]
    c=[]
    for j in range(n):
        M=matrix(N,N)
        for a in range(N):
            cc=0
            for b in range(n):
                if b==j: continue
                M[a,cc]=A[a][b]; cc+=1
        c.append((-1)**j*det(M) if N>0 else mpf(1))
    m=max(abs(x) for x in c); return np.array([complex(x/m) for x in c])
def ray(L,c,th,l0,cl,R=60,nr=6000):
    # change of arg along r e^{i th}, r from 0 to infinity, after division by e^{i l0 z}
    span=max(L)-min(L); gap=np.diff(np.sort(L)).min(); y=abs(np.sin(th))
    rmax=R/(gap*y); r=np.concatenate([[0],np.geomspace(1e-4/span,rmax,nr)])
    z=r*np.exp(1j*th); E=(np.asarray(L)[None,:]-l0)*1j*z[:,None]; f=(c[None,:]*np.exp(np.clip(E.real,-700,50)+1j*E.imag)).sum(1)
    d=np.angle(f[1:]/f[:-1]); 
    return d.sum(),np.abs(d).max()
def Vth(L,c,th):
    L=np.asarray(L); i0=L.argmin(); i1=L.argmax()
    a,m1=ray(L,c,th,L[i0],c[i0]); b,m2=ray(L,c,th-np.pi,L[i1],c[i1]); return a-b,max(m1,m2)
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
    ths=(np.arange(40)+.5)*np.pi/40
    for N in (1,2,3,4,5):
        ext=[9,-9]; exav=[9,-9]; bad=0
        for it in range(60):
            L=np.sort(rng.random(N+1)*rng.choice([2,6,15,40])); 
            if np.diff(L).min()<0.02*L.max(): continue
            t=np.sort(rng.random(N)); c=coeffs(L,t); v=[]
            for th in ths:
                a,m=Vth(L,c,th); 
                if m>2.6: bad+=1
                v.append(a/np.pi/N)
            v=np.array(v); ext=[min(ext[0],v.min()),max(ext[1],v.max())]; exav=[min(exav[0],v.mean()),max(exav[1],v.mean())]
        print("N",N,"V_theta/(pi N) range",np.round(ext,3)," average over theta range",np.round(exav,3),"bad steps",bad,flush=True)
