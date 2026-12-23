# (7.4): |D| <= C zeta zeta' W.  Random vectors X, X', Y, Y' in R^n, near and far; P = P_1 or P_2 (series of (4.4)) for m = 1, 3, 4.  Prints the largest quotient.
import numpy as np
rng=np.random.default_rng(11)
def series(n,m,l,J=4000):
    a=np.cumprod(np.concatenate([[1.0],1+1/(2.0*np.arange(1,J+1))])); j=np.arange(m,J+1)
    return j,((n-3)*a[j-1]-a[j])*(4.0*j*j*n)**(l-1)
def ev(j,c,t):
    t=abs(t); e=2.0*j
    return np.sum(c*t**e),np.sum(c*e*t**(e-1)),np.sum(c*e*(e-1)*t**(e-2))
worst=0
for n in (8,30,100):
    for m in (1,3,4):
        for l in (1,2):
            j,c=series(n,m,l); w0=0
            for _ in range(1500):
                corr=rng.choice([0,0.5,0.9]); X=rng.normal(size=n); Y=corr*X+rng.normal(size=n)*(1-corr*corr)**.5
                X*=rng.choice([0.05,0.3,1,3]); Y*=rng.choice([0.05,0.3,1,3])
                dx=rng.normal(size=n); dx*=rng.choice([1e-3,1e-2,.1,.9,3,20])/np.linalg.norm(dx); dy=rng.normal(size=n); dy*=rng.choice([1e-3,1e-2,.1,.9,3,20])/np.linalg.norm(dy)
                if rng.random()<.5: dx=np.linalg.norm(dx)*Y/np.linalg.norm(Y)*rng.choice([-1,1])
                if rng.random()<.5: dy=np.linalg.norm(dy)*X/np.linalg.norm(X)*rng.choice([-1,1])
                X1=X+dx; Y1=Y+dy; N=np.linalg.norm
                g=lambda x,y: ev(j,c,x@y/N(x)/N(y))[0]/N(x)/N(y)
                ts=max(abs(x@y)/N(x)/N(y) for x in (X,X1) for y in (Y,Y1))
                if ts>0.97: continue
                D=g(X,Y)-g(X1,Y)-g(X,Y1)+g(X1,Y1); al=1/N(X)+1/N(X1); be=1/N(Y)+1/N(Y1); p,p1,p2=ev(j,c,ts)
                W=al*be*(p+(al+be)*(p+p1)+al*be*(p+p1+p2)); q=abs(D)/(min(N(dx),1)*min(N(dy),1)*W); w0=max(w0,q)
            print(n,m,l,'max |D|/(zeta zeta\' W) =',round(w0,4)); worst=max(worst,w0)
print('largest quotient',round(worst,4))
