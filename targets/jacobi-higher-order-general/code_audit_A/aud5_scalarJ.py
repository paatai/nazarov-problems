# Curated by Paata Ivanisvili
# The whole chain on scalar two-sided J (finite perturbations, coefficients p_n-1, q_n <= amp, length n), m=1,2,3:
# (i) linear part: M -> <A_m(J_0)dj,dj> (condition (r2)); (ii) extremes of 2H_{A_m}(J)/(M+Sigma), H from Phi_A and a_0 by definition, M,S by (1.2);
# starts: slowly modulated waves at the zeros of T_m and U_m, sums of them, and noise.
import jax, jax.numpy as jnp, numpy as np, sys
from scipy.optimize import minimize
from aud3_tools import TU, Phi_a0
jax.config.update("jax_enable_x64",True)
T=lambda X:jnp.swapaxes(X,-1,-2); tr=lambda X:jnp.trace(X,axis1=-2,axis2=-1)
binom=[1.]; [binom.append(binom[-1]*(0.5-k)/(k+1)) for k in range(40)]
def msqrt(P):                      # (I+E)^{1/2} by the binomial series, |E|<1/2
    I=jnp.eye(P.shape[-1]); E=P-I; W=I*0+binom[30]*I
    for k in range(29,-1,-1): W=E@W+binom[k]*I
    return W
def inv(P):
    I=jnp.eye(P.shape[-1]); return jnp.linalg.inv(P)
def setup(m,n):
    pad=6*m+2; N0=n+2*pad; N0+=(-N0)%m; nb=N0//m; Tm,Um=TU(m); A=m*Tm**4*Um**2; Ph,a0=Phi_a0(A); J0=jnp.diag(jnp.ones(N0-1),1)+jnp.diag(jnp.ones(N0-1),-1)
    horner=lambda P_,M_:_h(P_.coef,M_)
    def _h(c,M_):
        R=jnp.zeros_like(M_)
        for x in c[::-1]: R=R@M_+x*jnp.eye(N0)
        return R
    d0=jnp.diag(_h(Ph.coef,J0)); ed=6*m
    def parts(u,q):                # u=p-1 : bonds pad..pad+n-1 ; q: sites pad..pad+n-1
        off=jnp.ones(N0-1).at[pad:pad+n].add(u); dg=jnp.zeros(N0).at[pad:pad+n].set(q); J=jnp.diag(off,1)+jnp.diag(off,-1)+jnp.diag(dg)
        H=(jnp.diag(_h(Ph.coef,J))-d0)[ed//2:N0-ed//2].sum()-a0*jnp.log(off).sum()
        G=_h(Tm.coef,J); I=jnp.eye(m); ii=np.arange(nb-1)
        Ab=jnp.stack([G[i*m:i*m+m,i*m+m:i*m+2*m] for i in ii]); Bb=jnp.stack([G[i*m:i*m+m,i*m:i*m+m] for i in ii]); Bb=Bb.at[0].set(0*I) if m>1 else Bb
        L=msqrt(Ab@T(Ab)); R=msqrt(T(Ab)@Ab); V=inv(L)@Ab; up=lambda x,j=1:jnp.roll(x,-j,0); Nn=(R@up(L)+up(L)@R)/2-I
        mu=((-1.0)**(jnp.arange(nb-1)+1))[:,None,None]*(Bb@Ab+Ab@up(Bb)); Rm=up(R,-1); Vm=up(V,-1); P1=V@Nn@T(V); P2=T(Vm)@up(Nn,-2)@Vm
        X=2*I-Rm@Rm-L@L-Bb@Bb-P1-P2; Y=P1-P2; Z=V@up(V)@T(up(mu))-mu; S=(Rm-L)@(Rm-L)+Bb@Bb; sl=slice(2,nb-3)
        return (X[sl]**2).sum()+(Y[sl]**2).sum()+(Z[sl]**2).sum(), tr(S@S@S)[sl].sum(), H
    return parts,A
if __name__=="__main__":
    rng=np.random.default_rng(5)
    for m in (1,2,3):
        n=20; parts,A=setup(m,n); u,q=rng.normal(size=(2,n)); e=1e-4; M,Sg,H=[float(v) for v in parts(e*u,e*q)]
        dj=np.zeros(2*n+200); dj[100:100+2*n:2]=2*u; dj[101-0:101+2*n:2]=0
        # dj=(...,2dp_k,dq_k,2dp_{k+1},...): bond j couples sites j,j+1, so 2dp_{j+1} stands after dq_j
        dj=np.zeros(2*n+200); dj[100:100+2*n:2]=q; dj[101:101+2*n:2]=2*u
        s=np.arange(4096)*2*np.pi/4096; fh=abs(np.fft.fft(dj,4096))**2; quad=(fh*A(2*np.cos(s))).mean()
        print(f"m={m}: linear part: M/<A(J_0)dj,dj> = {M/e**2/quad:.6f},  2H/<A(J_0)dj,dj> = {2*H/e**2/quad:.6f}",flush=True)
    for m,n,amp in [(1,80,.15),(2,80,.15),(2,120,.1),(3,90,.12)]:
        parts,A=setup(m,n); out=[]
        for sign in (1,-1):
            def obj(v): M,Sg,H=parts(amp*jnp.tanh(v[:n]),amp*jnp.tanh(v[n:])); return sign*2*H/(M+Sg)
            f=jax.jit(jax.value_and_grad(obj)); best=1e9
            for t in range(4):
                j=np.arange(2*n); ell=1/amp*2; win=np.clip(np.minimum(j+1,2*n-j)/ell,0,1)**2; w=np.zeros(2*n)
                for l in range(1,2*m):
                    if t<2 and l%2==0: continue
                    env=sum(rng.normal()*np.cos(np.pi*k*j/(2*n)+rng.uniform(0,6.3)) for k in range(4)); w+=env*np.cos(np.pi*l/(2*m)*j+rng.uniform(0,6.3))
                if t==3: w=rng.normal(size=2*n); win=1
                w=w*win; w*=0.6*amp/abs(w).max(); x=np.r_[np.arctanh(w[1::2]/2/amp),np.arctanh(w[0::2]/amp)]
                r=minimize(lambda v:tuple(np.asarray(g,dtype=float) for g in f(v)),x,jac=True,method='L-BFGS-B',options=dict(maxiter=300,maxcor=20))
                if r.fun<best: best=r.fun; bx=r.x; st=float(f(x)[0]); bt=t
            M,Sg,H=[float(v) for v in parts(amp*jnp.tanh(bx[:n]),amp*jnp.tanh(bx[n:]))]; out.append(f"{sign*best:.4f} (start {sign*st:.3f}, share of Sigma {Sg/(M+Sg):.2f})")
        print(f"m={m} n={n} amp={amp}: 2H/(M+Sigma): min {out[0]}, max {out[1]}",flush=True)
