# Curated by Paata Ivanisvili
# Evidence only (N029, endpoint). n=3, radial f. (1) beta(lambda): root of z(a)=E|(1-lam/4)e+U/4|^(a-1)=1. (2) Theorem 1 of constructor_A5.md on random radial f:
# largest observed value of b(er)/[ (r/R)^beta b(R) + int_{r<|y|<R} g |y|^-2 (r/|y|)^beta dy/|S| ], g computed with radii on a grid and centre shifts -lam*r, 0, lam*r.
import numpy as np
s=(np.arange(4000)+.5)/4000
def z(a,lam):    # mean over the ball B(c,1/4), c=1-lam/4, of |x|^(a-1), n=3
    c=1-lam/4; r=.25; t=c-r+2*r*s; w=t*(r*r-(t-c)**2)/c*3/(4*r**3)*2*r/4000
    return np.sum(w*t**(a-1))
def beta(lam):
    lo,hi=0.0,0.5
    for _ in range(60):
        m=(lo+hi)/2
        if z(m,lam)>1: lo=m
        else: hi=m
    return lo
print("beta/lambda:",[(l,round(beta(l)/l,3)) for l in (0.01,0.005,0.002,0.001)])
L=np.linspace(-6,6,1201); rho=np.exp(L); dl=L[1]-L[0]
def avg(c,r,f):   # mean of radial f over B(c,r), n=3
    lo=abs(c-r) if r<c else 0; t=np.linspace(lo,c+r,161); t=(t[1:]+t[:-1])/2; dt=(c+r-lo)/160
    w=t*np.clip(r*r-(t-c)**2,0,None)/max(c,1e-12)*3/(4*r**3)*dt
    v=np.sum(w*np.interp(np.log(t),L,f,left=f[0],right=0))
    if r>c: tt=(np.arange(80)+.5)/80*(r-c); v+=0; m=tt*tt*3/r**3*(r-c)/80; v+=np.sum(m*np.interp(np.log(tt),L,f,left=f[0],right=0))
    return v
print('1-z(1/2):',[(l,round(1-z(.5,l),6)) for l in (0,0.0025,0.005,0.0075,0.01,0.0125)])
for lam in (0.0,0.0025,0.005,0.0075,0.01):
    rng=np.random.default_rng(5); b0=beta(lam) if lam>0 else 0.0; worst=0
    for trial in range(10):
        k=rng.integers(2,6); h=sum(rng.uniform(.2,1)*np.exp(-((L-rng.uniform(-4,4))/rng.uniform(.3,3))**2) for _ in range(k)); f=h/rho
        F=f.copy()
        for i in range(0,1201,6):
            for r in rho[i]*np.exp(np.linspace(-3,3,19)):
                for v in ({0.0,lam*r,-lam*r}): F[i]=max(F[i],avg(abs(rho[i]+v),r,f))
        idx=np.arange(0,1201,6); g=np.interp(L,L[idx],F[idx]-f[idx]); hb=f*rho; gb=g*rho
        cum=lambda a,i,j: np.sum(a[i:j])*dl
        for i in range(100,900,40):
            for j in range(i+200,1200,100):
                w=np.exp(-b0*(L-L[i])); den=np.exp(-b0*(L[j]-L[i]))*cum(hb,j-100,j)+cum(gb*w,i,j)
                worst=max(worst,cum(hb,i,i+100)/den)
    print("lambda",lam,"beta",round(b0,4),"largest ratio",round(float(worst),3),"ratio*(1-z(1/2))",round(float(worst)*(1-z(.5,lam)),5),flush=True)
