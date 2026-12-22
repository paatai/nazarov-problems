# Curated by Paata Ivanisvili
# Third attack on the lower bound of Proposition 5: minimization of the quotient R of minimize_ring.py over structured
# sequences: alpha = sum z_k e_k + (cubic correction) + v, z_k with 13 Fourier modes, v free and preconditioned.
# The second part recomputes minimizers in 40-digit arithmetic: for sup|alpha| ~ 0.001 the double precision values of R
# are wrong, because H ~ 1e-17 is the difference of terms of size 1e-6.
import numpy as np, jax, jax.numpy as jnp
from scipy.optimize import minimize
from circle import weight_coeffs, D_const, a_of
from minimize import bump
from minimize_ring import H_ring
def run(P,hs,mult,kappa,amp,seed,iters,m0=6):
    pts=[2*np.pi*h/P for h in hs]; c=weight_coeffs(pts,mult); ph=2*np.pi*np.arange(P)/P; a=np.maximum(a_of(c,ph),0); K=len(pts)
    n=jnp.arange(P); D=[D_const(c,o,m) for o,m in zip(pts,mult)]
    modes=jnp.asarray(np.exp(2j*np.pi*np.outer(np.arange(-m0,m0+1),np.arange(P))/P)); car=[jnp.exp(1j*o*n) for o in pts]
    tri=[]
    for p in range(K):
        for q in range(K):
            for r in range(K):
                s=pts[p]-pts[q]+pts[r]
                if min(abs(np.sin((s-o)/2)) for o in pts)>1e-9: tri.append((p,q,r,0.25*(1+1/np.tan((s-pts[p])/2)/np.tan((s-pts[r])/2))))
    dist=np.min([np.abs(2*np.arcsin(np.sin((ph-o)/2))) for o in pts],axis=0)
    pre=jnp.asarray(np.where(dist>m0*2*np.pi/P*1.01,1/np.sqrt(a+1e-14),0)); aj=jnp.asarray(a)
    cuts=[jnp.asarray(bump(((ph-o+np.pi)%(2*np.pi)-np.pi)/kappa)) for o in pts]
    nz=K*(2*m0+1); sc=np.sqrt(max(D))*amp**3
    def alpha(w):
        Zc=(w[:nz]+1j*w[nz:2*nz]).reshape(K,2*m0+1)*amp; Z=Zc@modes
        al=sum(Z[k]*car[k] for k in range(K))
        for p,q,r,f in tri: al=al-f*Z[p]*jnp.conj(Z[q])*Z[r]*car[p]*jnp.conj(car[q])*car[r]
        v=w[2*nz:2*nz+P]+1j*w[2*nz+P:]
        return al+jnp.fft.ifft(v*pre)*sc*np.sqrt(P)
    def den(al):
        F=jnp.fft.fft(al)
        return sum((aj*jnp.abs(F*q)**2).sum()/P+D[k]*((jnp.abs(jnp.fft.ifft(F*q))**2)**(mult[k]+1)).sum() for k,q in enumerate(cuts))
    pen=lambda al: 10*jnp.sum(jax.nn.relu(jnp.abs(al)/(3*amp)-1)**2)
    f=jax.jit(jax.value_and_grad(lambda w:(lambda al: jnp.log(H_ring(al,c))-jnp.log(den(al))+pen(al))(alpha(w))))
    rng=np.random.default_rng(seed); w=np.zeros(2*nz+2*P); z=rng.normal(size=(2,K,2*m0+1))*np.exp(-np.abs(np.arange(-m0,m0+1))/1.5)*0.6; w[:2*nz]=z.reshape(-1)
    r=minimize(lambda y:(lambda v:(float(v[0]),np.asarray(v[1],float)))(f(jnp.asarray(y))),w,jac=True,method="L-BFGS-B",options=dict(maxiter=iters,maxfun=2*iters,ftol=1e-12,gtol=1e-8,maxcor=40))
    al=alpha(jnp.asarray(r.x)); return np.asarray(al), float(H_ring(al,c)), float(den(al))
from mpmath import mp, mpf, mpc
mp.dps=40
def H_mp(al,hs,P,mult):
    c=[mpc(1)]
    for h,m in zip(hs,mult):
        om=2*mp.pi*h/P
        for _ in range(m):
            f=[-mp.expj(-om)/2,mpc(1),-mp.expj(om)/2]; r=[mpc(0)]*(len(c)+2)
            for i,x in enumerate(c):
                for j,y in enumerate(f): r[i+j]+=x*y
            c=r
    M=(len(c)-1)//2; A=[mpc(float(z.real),float(z.imag)) for z in al]; F=[mpc(0)]*(M+1); tot=mpf(0)
    for step in range(P+M+1,0,-1):
        x=A[step%P]; xc=mp.conj(x); zF=[mpc(0)]+F[:-1]; u=[xc*y for y in zF]
        if step<=P:
            lg=[mpc(0)]*(M+1)
            for k in range(1,M+1): lg[k]=u[k]-sum(j*lg[j]*u[k-j] for j in range(1,k))/k
            tot+=-mp.re(c[M])*mp.log(1-abs(x)**2)+2*mp.re(sum(mp.conj(c[j+M])*lg[j] for j in range(1,M+1)))
        inv=[mpc(1)]+[mpc(0)]*M
        for k in range(1,M+1): inv[k]=-sum(u[j]*inv[k-j] for j in range(1,k+1))
        num=list(zF); num[0]+=x
        F=[sum(num[j]*inv[k-j] for j in range(k+1)) for k in range(M+1)]
    return tot
def den_mp(al,hs,P,mult,kappa):
    # exact quadratic form a in mp at the discrete frequencies; cut-offs in double are irrelevant (values in [0,1])
    FT=np.fft.fft(np.asarray(al,np.clongdouble)); s=mpf(0)
    pts=[2*mp.pi*h/P for h in hs]
    for h,m in zip(hs,mult):
        D=mpf(1)/2**m
        for h2,m2 in zip(hs,mult):
            if h2!=h: D*=(1-mp.cos(2*mp.pi*(h-h2)/P))**m2
        ks=[k for k in range(-int(kappa*P/6.283)-1,int(kappa*P/6.283)+2)]
        G=np.zeros(P,np.clongdouble)
        for k in ks:
            b=float(bump(np.array([2*np.pi*k/P/kappa]))[0]); q=(h+k)%P
            aa=mpf(1)
            for h2,m2 in zip(hs,mult): aa*=(1-mp.cos(2*mp.pi*(h+k-h2)/P))**m2
            s+=aa*mpf(float(abs(FT[q])*b))**2/P; G[q]=FT[q]*b
        z=np.fft.ifft(G); s+=D*mpf(float((np.abs(z)**(2*m+2)).sum()))
    return s

if __name__=="__main__":
    for hs0,mult in (((24,90,163,229),(2,2,2,2)),((30,100,170),(2,2,2))):
        for P,amp,digits40 in ((512,0.04,False),(1024,0.02,False),(2048,0.01,True),(4096,0.005,True)):
            hs=[P//512*h for h in hs0]
            for seed in range(2):
                al,H,D=run(P,hs,mult,0.1,amp,seed,600)
                line="h/512 = %s P=%d seed %d sup|alpha| = %.4f: R = %.4f"%(hs0,P,seed,np.abs(al).max(),H/D)
                if digits40: line+="  (40 digits: %s)"%mp.nstr(H_mp(al,hs,P,mult)/den_mp(al,hs,P,mult,0.1),5)
                print(line,flush=True)
