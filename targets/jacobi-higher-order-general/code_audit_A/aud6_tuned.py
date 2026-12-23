# Curated by Paata Ivanisvili
# m=2, A=2x^2(x^2-2)^4.  (i) Sheet Theorem 3 with x_0=sqrt2: dj_j=(j+1)^{-1/4}cos(pi j/4) must give divergence although dj in l^r, r>4; the same wave with the
# local correction (4-periodic matrix with only the gap at sqrt2 open) must give convergence.  (ii) scalar J made of tuned pieces, slowly modulated on
# the scale 1/amp (not of bounded variation uniformly), then optimized: extremes of 2H/(M+Sigma) in the regime where tr S^3 dominates.
import os, numpy as np, scipy.sparse as sp
from scipy.optimize import least_squares
from aud_blocks import sqrtm_sym
from aud3_tools import TU, Phi_a0
from aud4_periodic import coords
m=2; Tm,Um=TU(2); A=2*Tm**4*Um**2; Ph,a0=Phi_a0(A)
def cond_and_H(p,q):                        # p[n] couples n-1,n (p[0] unused); returns block sums per block i and H-density summed over blocks
    N=len(p); J=sp.diags([p[1:],q,p[1:]],[-1,0,1],format='csr'); J0=sp.diags([np.ones(N-1),np.ones(N-1)],[-1,1],format='csr'); I=sp.identity(N,format='csr')
    def pol(P_,M_):
        R=sp.csr_matrix((N,N))
        for c in P_.coef[::-1]: R=R@M_+c*I
        return R
    h=(pol(Ph,J)-pol(Ph,J0)).diagonal()-a0*np.log(np.r_[p[1:],1.])
    G=(J@J-2*I).tocsr(); d0=G.diagonal(); d1=G.diagonal(1); d2=G.diagonal(2); nb=N//2-2; i=np.arange(nb)
    B=np.zeros((nb,2,2)); B[:,0,0]=d0[2*i]; B[:,1,1]=d0[2*i+1]; B[:,0,1]=B[:,1,0]=d1[2*i]; Ab=np.zeros((nb,2,2)); Ab[:,0,0]=d2[2*i]; Ab[:,1,1]=d2[2*i+1]; Ab[:,1,0]=d1[2*i+1]
    Tt=lambda X:np.swapaxes(X,1,2); up=lambda x,j=1:np.roll(x,-j,0); E=np.eye(2); L=sqrtm_sym(Ab@Tt(Ab)); R=sqrtm_sym(Tt(Ab)@Ab); V=np.linalg.solve(L,Ab); Nn=(R@up(L)+up(L)@R)/2-E
    mu=((-1.0)**(i+1))[:,None,None]*(B@Ab+Ab@up(B)); Rm=up(R,-1); Vm=up(V,-1); P1=V@Nn@Tt(V); P2=Tt(Vm)@up(Nn,-2)@Vm; X=2*E-Rm@Rm-L@L-B@B-P1-P2; Y=P1-P2; Z=V@up(V)@Tt(up(mu))-mu; S=(Rm-L)@(Rm-L)+B@B
    f=lambda W:(W**2).sum((1,2)); Mi=f(X)+f(Y)+f(Z); Si=np.trace(S@S@S,axis1=1,axis2=2); Hi=2*(h[0:2*nb:2]+h[1:2*nb:2]); s=slice(4,nb-4); return Mi[s],Si[s],Hi[s]
def tuned(eps,ph,guess=None):               # 4-periodic, only the gap at +sqrt2 open: G_1=eps e^{i ph}
    t=np.zeros(8); t[2]=eps*np.cos(ph); t[3]=eps*np.sin(ph); rng=np.random.default_rng(0)
    for k in range(8):
        x0=guess if (guess is not None and k==0) else rng.normal(size=8)*eps*.3
        r=least_squares(lambda v:coords(v,4)-t,x0,xtol=1e-15,ftol=1e-15,gtol=1e-15)
        if abs(r.fun).max()<1e-11: return r.x
    raise RuntimeError
if __name__=="__main__":
    n=40000; j=np.arange(2*n+2); dj=.5*(j+8.)**(-.25)*np.cos(np.pi*j/4+.3); p=1+dj[0:2*n:2]/2; q=dj[1:2*n+1:2]
    Mi,Si,Hi=cond_and_H(p,q); cuts=[312,1250,5000,19980]; print("pure wave:      sums over blocks up to",cuts,": M",np.round([Mi[:c].sum() for c in cuts],4)," tr S^3",np.round([Si[:c].sum() for c in cuts],4)," 2H",np.round([Hi[:c].sum() for c in cuts],4))
    # corrected: amplitude table for the tuned family, interpolated
    es=np.linspace(0.006,.3,int(os.environ.get("NTAB","197"))); tab=[]; g=None
    for e in es: g=tuned(e,.6,g if g is None else g*1.0); tab.append(g)
    tab=np.array(tab); amp=.5*(np.arange(n)*2+8.)**(-.25)/2
    # H is a sum of local terms only up to a telescoping part, so partial sums contain boundary terms of the size of the coefficients there;
    # to compare with M+Sigma the perturbation is closed smoothly at both ends (window) and all sums are complete.
    k=np.arange(n)%4; smooth=lambda x:np.clip(x,0,1)**3*(10-15*np.clip(x,0,1)+6*np.clip(x,0,1)**2)
    for N1 in (2000,8000,30000):
        w=smooth((np.arange(n)-40)/600.)*smooth((N1-np.arange(n))/(.3*N1)); a1=amp*w; ok=a1>es[0]
        def fam(col): return np.where(ok,np.interp(a1,es,tab[:,col]),tab[0,col]*a1/es[0])
        cols=np.array([fam(c) for c in range(8)]); pc=1+cols[k,np.arange(n)]; qc=cols[4+k,np.arange(n)]
        Mi,Si,Hi=cond_and_H(pc,qc); dw=.5*(np.arange(2*n)+8.)**(-.25)*np.cos(np.pi*np.arange(2*n)/4+.3)*np.repeat(w,2); Mu,Su,Hu=cond_and_H(1+dw[0::2]/2,dw[1::2])
        print(f"closed at {N1}: corrected wave M={Mi.sum():.3e} trS^3={Si.sum():.3e} 2H={Hi.sum():.3e} ratio {Hi.sum()/(Mi.sum()+Si.sum()):.3f} | pure wave M={Mu.sum():.3f} trS^3={Su.sum():.3f} 2H={Hu.sum():.3f} ratio {Hu.sum()/(Mu.sum()+Su.sum()):.3f}",flush=True)
    # (ii)
    from scipy.optimize import minimize
    rng=np.random.default_rng(2)
    for a,fac in ((.2,2),(.2,8),(.1,8)):
        ell=int(2/a); nn=4*max(10,ell*fac); tt=np.arange(nn)/nn; out=[]
        for trial in range(3):
            env=np.sin(np.pi*tt)**2*(1+.5*np.cos(2*np.pi*tt*rng.integers(1,3)+rng.uniform(0,6))); env*=a/env.max(); phz=rng.uniform(0,6)+ (1.5*np.sin(2*np.pi*tt+rng.uniform(0,6)) if trial else 0*tt); v=np.zeros((nn,2)); g=None
            for b in range(nn//4):
                e,phb=env[4*b+1],phz[4*b+1]
                if e<1e-3*a: continue
                g=tuned(max(e,2e-3),phb); v[4*b:4*b+4,0]=g[:4]; v[4*b:4*b+4,1]=g[4:]
            z=np.zeros((24,2))
            def val(v): w=np.concatenate([z,v.reshape(-1,2),z]); M,S,H=cond_and_H(1+w[:,0],w[:,1]); return M.sum(),S.sum(),H.sum()
            M,S,H=val(v); out.append(f"{H/(M+S):.3f} (share of tr S^3 {S/(M+S):.2f})")
        print(f"tuned pieces, amp={a}, length {nn}: 2H/(M+Sigma) =",", ".join(out),flush=True)
