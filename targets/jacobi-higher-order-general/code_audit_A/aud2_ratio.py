# Curated by Paata Ivanisvili
# Extremes of F/(M+Sigma) over finite perturbations with symmetric blocks, |entries| of A_i-I, B_i <= amp, length n.
# Starts: slowly varying NON-COMMUTING profiles B_i=(-1)^i y(i), A_i=I-y^2/8-(-1)^i z(i)/2 on the natural scale 1/amp, and noise.
import jax, jax.numpy as jnp, numpy as np, sys, time
from scipy.optimize import minimize
jax.config.update("jax_enable_x64",True)
T=lambda X:jnp.swapaxes(X,-1,-2); tr=lambda X:jnp.trace(X,axis1=-2,axis2=-1)
def MSF(A,B):
    m=A.shape[1]; I=jnp.eye(m); z=jnp.zeros((4,m,m)); al=jnp.concatenate([z,A-I,z]); B=jnp.concatenate([z,B,z]); A=al+I; N=len(A)
    sg=(-1.0)**(jnp.arange(N)+1)[:,None,None]; up=lambda x,j=1:jnp.roll(x,-j,0)
    L=al+up(al)+al@up(al); h=(L+T(L))/2; mu=sg*(B@A+A@up(B)); D=up(al,-1)-al; S=D@D+B@B; k=-S-2*up(h,-1)
    X=k-h-up(h,-2); Y=h-up(h,-2); Z=T(up(mu))-mu; mm=up(mu,-1); L2=up(L,-2)
    M=(X**2).sum()+(Y**2).sum()+(Z**2).sum(); Sg=tr(S@S@S).sum()
    C=-tr(k@k@k)/3-tr(k@(mu@T(mu)+T(mm)@mm))-tr(k@(L@T(L)+T(L2)@L2))-2*tr(mu@up(mu)@T(L))-4/3*tr(L@L@L)
    P=L@L@L; R=0.
    for j in range(4,26): P=P@L; R=R+(-1)**(j+1)*tr(P)/j
    return M,Sg,(M+C.sum()-4*R.sum())/2
def make(n,m,amp,sign):
    iu=np.triu_indices(m); d=len(iu[0])
    def blocks(v):
        v=v.reshape(2,n,d); s=amp*jnp.tanh(v); W=jnp.zeros((2,n,m,m)).at[:,:,iu[0],iu[1]].set(s); W=W+jnp.triu(W,1).swapaxes(-1,-2); return jnp.eye(m)+W[0],W[1]
    def obj(v):
        M,Sg,F=MSF(*blocks(v)); return sign*F/(M+Sg+1e-300)
    return jax.jit(jax.value_and_grad(obj)),blocks,iu
def start(n,m,amp,kind,rng):
    t=np.arange(n); ell=max(4,1.0/amp); K=max(1,int(n/ell/2)); sy=lambda: (lambda Q:(Q+Q.T)/2)(rng.normal(size=(m,m)))
    win=np.clip(np.minimum(t+1,n-t)/ell,0,1)**2*(3-2*np.clip(np.minimum(t+1,n-t)/ell,0,1))
    def prof():
        f=np.zeros((n,m,m))
        for j in range(K+1): f+=np.cos(np.pi*j*t/n+rng.uniform(0,6.28))[:,None,None]*sy()
        return f
    if kind=='noise': y,z=rng.normal(size=(2,n,m,m)); y=(y+y.swapaxes(1,2))/2; z=(z+z.swapaxes(1,2))/2; win=win*0+1
    elif kind=='plateau': y=np.repeat(sy()[None],n,0); z=np.repeat(sy()[None],n,0)
    else: y,z=prof(),prof()
    c=0.7*amp/max(abs(y).max(),abs(z).max()/2); y=y*c*win[:,None,None]; z=z*c*win[:,None,None]; e=((-1.0)**t)[:,None,None]
    al=-(y@y)/8-e*z/2; B=e*y; iu=np.triu_indices(m); v=np.stack([al[:,iu[0],iu[1]],B[:,iu[0],iu[1]]])/amp
    return np.arctanh(np.clip(v,-.97,.97)).ravel()
if __name__=="__main__":
    rng=np.random.default_rng(1); tm=float(sys.argv[1]) if len(sys.argv)>1 else 1e9; t0=time.time()
    for m,n,amp in [(1,40,.2),(1,160,.1),(2,20,.2),(2,40,.2),(2,80,.1),(2,160,.1),(2,160,.05),(3,40,.15),(3,80,.1)]:
        if time.time()-t0>tm: break
        out={}
        for sign in (1,-1):
            f,bl,iu=make(n,m,amp,sign); best=1e9
            for kind in ('plateau','smooth','smooth','noise'):
                x=start(n,m,amp,kind,rng)
                r=minimize(lambda v:tuple(np.asarray(q,dtype=float) for q in f(v)),x,jac=True,method='L-BFGS-B',options=dict(maxiter=400,maxcor=20))
                if r.fun<best: best=r.fun; bx=r.x; bk=kind; st=float(f(x)[0])
            A,B=bl(bx); M,Sg,F=[float(q) for q in MSF(A,B)]; c=np.asarray(A)@np.asarray(B)-np.asarray(B)@np.asarray(A)
            out[sign]=f"{sign*best:.4f} (start '{bk}' {sign*st:.4f}; Sigma/(M+Sigma)={Sg/(M+Sg):.2f}, max|[A,B]|/amp^2={abs(c).max()/amp**2:.2f})"
        print(f"m={m} n={n} amp={amp}: min F/(M+Sigma) = {out[1]}; max = {out[-1]}",flush=True)
