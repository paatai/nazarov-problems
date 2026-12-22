# Curated by Paata Ivanisvili
# Last statement of Theorem A: sup of sum(|h|^3+|mu|^3+|k|^3)/(M+Sigma) must stay bounded when the length n grows (amplitude fixed).
import jax, jax.numpy as jnp, numpy as np
from aud2_ratio import start,T,tr
from scipy.optimize import minimize
def q3(A,B):
    m=A.shape[1]; I=jnp.eye(m); z=jnp.zeros((4,m,m)); al=jnp.concatenate([z,A-I,z]); B=jnp.concatenate([z,B,z]); A=al+I; N=len(A); up=lambda x,j=1:jnp.roll(x,-j,0)
    L=al+up(al)+al@up(al); h=(L+T(L))/2; mu=((-1.0)**(jnp.arange(N)+1))[:,None,None]*(B@A+A@up(B)); D=up(al,-1)-al; S=D@D+B@B; k=-S-2*up(h,-1); X=k-h-up(h,-2); Y=h-up(h,-2); Z=T(up(mu))-mu
    c=lambda W:(((W**2).sum((1,2))+1e-30)**1.5).sum(); return (c(h)+c(mu)+c(k))/((X**2).sum()+(Y**2).sum()+(Z**2).sum()+tr(S@S@S).sum())
rng=np.random.default_rng(4)
for m,amp in ((1,.2),(2,.2),(3,.15)):
    out=[]
    for n in (20,40,80,160):
        iu=np.triu_indices(m); d=len(iu[0])
        def obj(v):
            v=v.reshape(2,n,d); s=amp*jnp.tanh(v); W=jnp.zeros((2,n,m,m)).at[:,:,iu[0],iu[1]].set(s); W=W+jnp.triu(W,1).swapaxes(-1,-2); return -q3(jnp.eye(m)+W[0],W[1])
        f=jax.jit(jax.value_and_grad(obj)); best=0
        for kind in ('plateau','smooth','smooth'):
            r=minimize(lambda v:tuple(np.asarray(g,dtype=float) for g in f(v)),start(n,m,amp,kind,rng),jac=True,method='L-BFGS-B',options=dict(maxiter=300,maxcor=20)); best=max(best,-r.fun)
        out.append(round(best,2))
    print(f"m={m}, amplitude {amp}: sup of the l^3 quotient for n=20,40,80,160: {out}",flush=True)
