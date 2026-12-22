# Curated by Paata Ivanisvili
# Sanity check (evidence only) for Theorem 3(b): n = 1, m = 2, p = 2, r = 4, kernel of D^{(1,2)}: (y1-y2)/((x-y1)^2+(x-y2)^2)^{3/2},
# which vanishes at (u,u). Weight of Section 6 with rho = 1/4, L_0 = 2, alpha = 2, delta = J^{-2}.
# Expected: norm <= C J^2 (a lower estimate of the norm is found by alternating maximization), sparse norm >= c J^3.
import numpy as np, sys, time
rng=np.random.default_rng(1)
def weight(J):
    rho,L0,al,de=0.25,2,2.0,float(J)**-2
    I=range(2,J-L0+1)
    ed=set()
    q=3
    for l in range(-2*q,(J+1)*q+1): ed.add(2.0**(-l/q))
    base=sorted(ed)
    pos=[e for e in base if not any(abs(e-2.0**-i)<rho*2.0**-i*0.999 for i in I)]
    for i in I:
        v=[de/2,de]; 
        while v[-1]*1.5<rho: v.append(v[-1]*1.5)
        v.append(rho)
        for t in v: pos+= [2.0**-i*(1+t),2.0**-i*(1-t)]
    pos=np.array(sorted(set(pos)))
    e=np.concatenate([-pos[::-1],pos]); x=(e[1:]+e[:-1])/2; h=np.diff(e)
    a=np.abs(x)
    s0=np.where(a<=2.0**-J,2.0**J,np.where(a<=1,np.maximum(1/(J*np.maximum(a,2.0**-J)),2.0**-J*np.maximum(a,2.0**-J)**-2.0),1.0/J))
    w=s0**-3.0
    for i in I:
        v=np.abs(x-2.0**-i)*2.0**i; m=v<=rho
        w[m]*=(np.maximum(v[m],de)/rho)**-al
    return x,h,w,I
def run(J,it=60,starts=6):
    x,h,w,I=weight(J); n=len(x)
    X=x[:,None,None]; Y=x[None,:,None]; Z=x[None,None,:]
    R=(X-Y)**2+(X-Z)**2
    with np.errstate(divide='ignore',invalid='ignore'): K=np.where(R>0,(Y-Z)/R**1.5,0.0)
    # discretized form: B(f1,f2)(x)=sum K f1 h f2 h ; norms with weights
    K=K*h[None,:,None]*h[None,None,:]
    W=w*h
    best=0
    nrm=lambda f:(np.sum(np.abs(f)**4*W))**0.25
    sg=w**(-1/3.)
    seeds=[sg*(np.abs(x)<1),]+[sg*rng.normal(size=n)*(np.abs(x)<1.5) for _ in range(starts-1)]
    for f in seeds:
        f1=f/nrm(f); f2=(f*np.sign(rng.normal(size=n)+0.5)); f2/=nrm(f2)
        val=0
        for k in range(it):
            for which in (0,1):
                A=np.tensordot(K,f2,axes=([2],[0])) if which==0 else np.tensordot(K,f1,axes=([1],[0]))
                g=A@(f1 if which==0 else f2)
                val=np.sqrt(np.sum(g*g*W))
                d=A.T@(g*W)            # gradient of the square / 2
                u=np.sign(d)*(np.abs(d)/W)**(1/3.); u/=nrm(u)
                if which==0: f1=u
                else: f2=u
        best=max(best,val)
    # sparse operator on f=sigma 1_{|x|<1}: averages over (-2^{1-i},2^{1-i})
    f=sg*(np.abs(x)<1); s=np.zeros(n)
    for i in I:
        m=np.abs(x)<2.0**(1-i); s[m]+=(np.sum((f*h)[m])/2.0**(2-i))**2
    sp=np.sqrt(np.sum(s*s*W))/nrm(f)**2
    return n,best,sp
for J in (6,8,12):
    t=time.time(); n,b,s=run(J)
    print(f"J={J} n={n} norm>= {b:.3g}  /J^2={b/J**2:.3g} | sparse>= {s:.3g} /J^3={s/J**3:.3g} | ratio/J={s/b/J:.3g}  ({time.time()-t:.0f}s)",flush=True)
