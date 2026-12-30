# Curated by Paata Ivanisvili
# Test of Lemma Z5: int log|q-c| dw_E <= log c + arcosh(1+2N/(c delta)) <= log(4N/delta+2|c|), q = sum 1/(z-zeta_j), Im zeta_j <= 0, E a union of K intervals, w_E canonical measure.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1])); worst=-9
def roots(a,b,y):
    # solutions of G(x)=y : (y-1)prod(x-a_i)=(y+1)prod(x-b_i)
    return np.sort(np.roots((y-1)*np.poly(a)-(y+1)*np.poly(b)).real)
for it in range(int(sys.argv[2])):
    K=rng.integers(1,6); e=np.sort(rng.random(2*K)); 
    if rng.random()<.5: # small set
        s=np.sort(rng.random(K)); l=10**rng.uniform(-3,-1)*rng.random(K); a=s; b=np.minimum(s+l,np.append(s[1:],2)-1e-6)
        if np.any(b<=a): continue
    else: a=e[0::2]; b=e[1::2]
    d=np.sum(b-a); 
    M=1200; g=np.cos((np.arange(M)+.5)*np.pi/M)
    X=np.array([roots(a,b,y) for y in g]); h=1e-6
    # weights: x_i'(y)/ (pi sqrt(1-y^2) e) dy -> with y=cos phi: x_i'(y)/e * dphi/pi
    T=lambda x: np.prod((x[...,None]-a)/(x[...,None]-b),axis=-1)
    dlogT=lambda x: np.sum(1/(x[...,None]-a)-1/(x[...,None]-b),axis=-1)
    t=T(X); Gp=-2*t*dlogT(X)/(t-1)**2; w=1/(Gp*(d/2))/M
    if abs(w.sum()-1)>1e-3: continue
    N=rng.integers(1,12); mode=rng.integers(3)
    if mode==0: z=rng.random(N)*1.4-.2
    elif mode==1: z=np.array([rng.choice(np.concatenate([a,b]))+d*rng.normal()*.3 for _ in range(N)])
    else:
        i=rng.integers(K,size=N); z=a[i]+(b[i]-a[i])*rng.random(N)
    z=z-1j*np.min(b-a)*10**rng.uniform(-1.3,1,size=N)
    q=np.sum(1/(X[...,None]-z),axis=-1)
    for c in [1e-6,1,N/d*.1,N/d,-N/d,10*N/d]:
        L=np.sum(w*np.log(np.abs(q-c))); B=np.log(abs(c))+np.arccosh(1+2*N/(abs(c)*d))
        if L-B>worst: worst=L-B; print("%.5f"%worst,K,N,mode,"c d/N=%.2g"%(c*d/N),"delta=%.3g"%d,flush=True)
print("final worst (<=0 expected up to quadrature)",worst)
