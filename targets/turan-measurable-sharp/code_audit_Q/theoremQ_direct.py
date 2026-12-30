# Curated by Paata Ivanisvili
# Direct attack on Theorem Q and Theorem U: products with arbitrary real h_k (also 0, negative, very large, equal, incommensurable), zeros real or complex.
# For given p the worst E of given measure is a sublevel set {|p|<=c}; R_Q = max_c [log sup_I|p| - log c - N log(4L/|E_c|)] must be <= 0.
# R_U = max over E (sublevel sets are again extremal) of log sup_I|p| - N log(2e L/|E|) - mean_E log|p| must be <= 0.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def logp(par,t):
    h,x,r=par; s=np.zeros_like(t)
    for hk,xk,rk in zip(h,x,r):
        if hk==0: continue
        # |e^{iht}-r e^{ihx}|^2 / (scale)^2, scale chosen to avoid underflow for small h
        s+=.5*np.log(np.maximum((1-rk)**2/min(1,abs(hk))**2+4*rk*(np.sin(hk*(t-xk)/2)/min(1,abs(hk)))**2,1e-300))
    return s
def R(par,n):
    t=(np.arange(n)+.5)/n; g=np.sort(logp(par,t)); N=len(par[0]); M=g[-1]; b=(np.arange(n)+1)/n
    q=M-g-N*np.log(4/b); u=M-np.cumsum(g)/(np.arange(n)+1)-N*np.log(2*np.e/b)
    k0=max(3,n//2000)      # ignore the smallest sets (grid resolution)
    return q[k0:].max(),u[k0:].max(),b[k0+int(np.argmax(q[k0:]))]
def rnd(N):
    typ=rng.integers(0,6); 
    if typ==0: h=np.exp(rng.normal(0,2,N))*rng.choice([-1,1],N)
    elif typ==1: h=rng.uniform(1,60,N)
    elif typ==2: h=np.full(N,np.exp(rng.normal(0,2)))
    elif typ==3: h=np.exp(rng.normal(-1,1,N)); h[:N//2]=rng.uniform(5,40,N//2)
    elif typ==4: h=np.abs(rng.normal(0,1e-3,N))+1e-4
    else: h=rng.uniform(0,30,N); h[rng.random(N)<.3]=0; h[-1]=max(h[-1],1.)
    x=rng.random(N) if rng.random()<.5 else rng.random()*rng.random(N)
    r=np.ones(N) if rng.random()<.6 else np.exp(rng.normal(0,.5,N)); return [h,x,r]
res={}
for tr in range(int(sys.argv[2]) if len(sys.argv)>2 else 300):
    N=int(rng.choice([1,2,3,4,6,8,12])); p=rnd(N); v,u,b=R(p,4000); st=.5; umax=u
    for it in range(220):
        q=[p[0]*np.exp(rng.normal(0,.3*st,N)),np.clip(p[1]+rng.normal(0,.3*st,N),-.3,1.3),p[2]*np.exp(rng.normal(0,.2*st,N)*(rng.random()<.5))]
        a,u,bb=R(q,4000); umax=max(umax,u)
        if a>v: p,v,b=q,a,bb
        elif it%25==24: st*=.75
    a,u,b=R(p,60000); hmax=np.abs(p[0]).max()
    key=(N,'h|I|<1' if hmax<1 else 'h|I|<2pi' if hmax<2*np.pi else 'some h|I|>2pi')
    o=res.get(key,(-9,-9)); res[key]=(max(o[0],a),max(o[1],u))
print('max of R_Q (Theorem Q; must be <=0, -log 2 = -0.6931 is attained in the limit h->0) and of R_U (Theorem U; <=0)')
for k in sorted(res): print('  N=%2d %-14s R_Q=%.4f  R_U=%.4f'%(k+res[k]))
