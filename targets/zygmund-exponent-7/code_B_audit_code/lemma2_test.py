# Curated by Paata Ivanisvili
# Audit of N133 (constructor B): Lemma 2 (linear Remez inequality for solid exceptional sets) and its internal quantity
# k = number of eigenvalues > 1/2 of the form int_{B' cap J'} |g|^2 on the span Ex (norm of L^2(J')).
# Sets B: one interval, periodic holes, Cantor dust, geometric accumulation at an interior point; spectra: AP, polynomials,
# Cantor sums, blocks. Reported: k/(q v log(eq)), and log sup / ((q v log(eq)+1) log(q/beta)) with sup from an LP.
import numpy as np, sys, time
from scipy.optimize import linprog
from lf1_attack import basis, lp
from lf1_families_def import spectra
rng=np.random.default_rng(int(sys.argv[1])); N=2000; x=(np.arange(N)+0.5)/N*2-1; iy=N//2; t0=time.time(); worstk=(0,None); worst=(0,None)
def sets(cells):      # cells = grid cells per beta-interval; returns list of (name, mask)
    out=[]; n=N//cells; G=lambda idx: np.isin(np.arange(N)//cells,idx); c=iy//cells
    for m in (1,2,4,8,16):
        out.append(('interval m=%d'%m,G(np.arange(c-m//2,c-m//2+m))))
        for per in (3,6,12,25):
            ii=c+per*(np.arange(-m,m+1)); ii=ii[(ii>=0)&(ii<n)]; out.append(('periodic m=%d per=%d'%(m,per),G(ii)))
    p=np.array([0]); 
    for l in range(5):
        p=np.concatenate([p,p+3**l*2]); ii=c-p.max()//2+p; ii=np.append(ii,c); ii=ii[(ii>=0)&(ii<n)]; out.append(('cantor lev=%d'%(l+1),G(ii)))
    ii=np.concatenate([c+2**np.arange(0,int(np.log2(n/2))),c-2**np.arange(0,int(np.log2(n/2))),[c]]); ii=ii[(ii>=0)&(ii<n)]; out.append(('geometric',G(ii)))
    return out
for name,kind,par in spectra(rng,N/16):
    B0=basis(kind,par,x,rng); q=B0.shape[1]
    if q>60: continue
    for cells in (2,8,25):
        beta=cells/N   # relative to |J| (=2, normalised to 1)
        for sname,H in sets(cells):
            v=H.mean()
            if v>1/8 or v==0: continue
            Hb=np.convolve(H,np.ones(2*cells+1),'same')>0; J=np.abs(x)<0.8
            Q,R=np.linalg.qr(B0[J]); 
            if np.abs(np.diag(R)).min()<1e-11*np.abs(np.diag(R)).max(): continue
            ev=np.linalg.eigvalsh(Q[Hb[J]].T @ Q[Hb[J]]); k=int((ev>0.5).sum()); rk=k/(q*v*np.log(np.e*q))
            if k>0 and rk>worstk[0]: worstk=(rk,(name,sname,cells,q,round(v,4),k))
            r=lp(B0,iy,H)
            if r is None or r[0]<=0: continue
            L=np.log(max(r[0],1)); rr=L/((q*v*np.log(np.e*q)+1)*np.log(q/beta))
            if rr>worst[0]: worst=(rr,(name,sname,cells,q,round(v,4),round(L,3)))
    print('%-22s q=%d worst k/(q v log eq)=%.3f %s | worst ratio of Lemma 2=%.4f %s  %.0fs'%(name,q,worstk[0],worstk[1],worst[0],worst[1],time.time()-t0),flush=True)
