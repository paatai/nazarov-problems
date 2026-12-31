# Curated by Paata Ivanisvili
# cube: maximise R(f,t) = log(||f||_p/||P_t f||_p) / (t I_p(f)), I_p(f) = E phi(f)Nf/E|f|^p, over all real f.  Gauss space: R <= p for all f and t [proved in the text].
import numpy as np, sys
from scipy.optimize import minimize
def fw(v,n):
    v=v.reshape((2,)*n)
    for i in range(n):
        a=np.take(v,0,i);b=np.take(v,1,i);v=np.stack([a+b,a-b],i)
    return v.reshape(-1)
def run(n,p,t,tr=8,seed=0,start=None):
    M=2**n;deg=np.array([bin(k).count('1') for k in range(M)]).astype(float);e=np.exp(-t*deg);mul=lambda m,f:fw(m*fw(f,n),n)/M
    def F(f):
        A=abs(f)**(p-2);E=np.mean(A*f*f);g=mul(deg,f);I=np.mean(A*f*g)/E;h=mul(e,f);B=abs(h)**(p-2);H=np.mean(B*h*h);num=np.log(E/H)/p
        dE=p*A*f/M;dI=(((p-1)*A*g+mul(deg,A*f))/M-I*dE)/E;dn=(dE/E-mul(e,p*B*h)/M/H)/p
        if I<1e-12:return 0.,np.zeros(M)
        return -num/(t*I),-(dn/(t*I)-num/(t*I*I)*dI)
    rng=np.random.default_rng(seed);best=(0,None);xs=1-2*np.array([[(k>>i)&1 for i in range(n)] for k in range(M)])
    for s in range(tr):
        if start is not None and s==0:f=start
        else:
            k=s%4;f=rng.normal(size=M) if k==0 else mul(np.where(deg>=rng.integers(1,n+1),1.,0.)*np.exp(-rng.uniform(0,1)*deg),np.eye(M)[0]*M)+.05*rng.normal(size=M) if k==1 else np.exp(xs @ rng.normal(size=n)*.5)*np.cos(xs @ rng.normal(size=n)*2+rng.uniform(0,6)) if k==2 else mul(np.exp(-rng.uniform(0,1)*deg),rng.normal(size=M))
        o=minimize(F,f/abs(f).max(),jac=True,method='L-BFGS-B',options=dict(maxiter=2000,maxfun=3000,ftol=1e-13,gtol=1e-9))
        if -o.fun>best[0]:best=(-o.fun,o.x)
    return best
if __name__=="__main__":
    p=float(sys.argv[1])
    for n in [int(x) for x in sys.argv[2].split(',')]:
        out=[]
        for t in (.01,.05,.2,.5,1.,2.,5.):
            v,f=run(n,p,t,tr=12 if n<7 else 8);out.append(f"{t}:{v:.3f}")
        print(f"p={p} n={n}: max R by t: "+"  ".join(out),flush=True)
