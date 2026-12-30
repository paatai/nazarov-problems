# Curated by Paata Ivanisvili
# own tests: (3.1) by finite differences; limits do not depend on the exterior (Theorems 1.3, 6.6), periodic masses (Cor. 1.5)
import numpy as np
rng=np.random.default_rng(5)
def eq(w,b,ext=None,theta=0.,iters=300):        # minimize the convex energy; ext(x) returns confining force and its derivative (force to the left is negative)
    n=len(w); W=np.cumsum(w)-w/2; x=(W-W.mean())/w.mean(); x*= (w.mean()/max(theta,1e-3))**(1/(1+b))/np.sqrt(n) if theta>0 else 1.
    for it in range(iters):
        d=x[:,None]-x[None,:]; np.fill_diagonal(d,1); a=np.abs(d)**(-b); K=np.sign(d)*a; np.fill_diagonal(K,0); F=K @ w
        H=-b*np.abs(d)**(-1-b)*w[None,:]; np.fill_diagonal(H,0); np.fill_diagonal(H,-H.sum(1)); R=F-theta*x; J=H+theta*np.eye(n)     # -dF/dx = H
        if ext is not None: f,df=ext(x); R=R+f; J=J-np.diag(df)
        s=np.linalg.solve(J,R); t=1.
        while np.any(np.diff(x+t*s)<=0.2*np.diff(x)): t*=.5
        x=x+t*s
        if abs(s).max()<1e-11*(1+abs(x).max()): break
    return x
b=0.4
# half-line: the first gaps, trap against a wall of two very different kinds on the right
w=np.exp(rng.normal(0,.8,1600))
for n in (50,200,800,1600):
    x=eq(w[:n],b,theta=1.); r1=(x[1:7]-x[0])/(x[1]-x[0])
    print('half-line, trap, n=%4d: positions 2..6 ='%n,np.round(r1[1:6],4))
def ext(n,L,q):                                  # push from the right by q*|L-x|^-1-type force, from the left nothing: right exterior of density
    t=np.linspace(L,40*L,4000); dt=t[1]-t[0]; rho=q*(t/L)**.2
    return lambda x: (-(rho*dt*(t[None,:]-x[:,None]+1e-9)**(-b)).sum(1)+(rho*dt*t**(-b)).sum(), -(b*rho*dt*(t[None,:]-x[:,None]+1e-9)**(-1-b)).sum(1))
# two-sided: alternating masses are equally spaced; period 3 gives period 3
for pat in ([1,5.],[1,2.,6.]):
    for m in (60,240):
        ww=np.array(pat*(2*m//len(pat)+1)); x=eq(ww,b,theta=1.); c=len(ww)//2; c-=c%len(pat); g=np.diff(x)[c:c+2*len(pat)]; print('masses',pat,'n',len(ww),'gaps in the middle / mean:',np.round(g/g.mean(),4))
# (3.1) by finite differences, one-sided and two-sided exterior
k=lambda t: np.sign(t)*np.abs(t)**(-b); worst=0
for tr in range(20):
    n=5; w=np.exp(rng.normal(0,1,n+1)); g=rng.uniform(.2,2,n); phi=rng.normal(size=n); rt=rng.uniform(.3,9,3); rw=rng.uniform(.2,2,3); lu=rng.uniform(.2,9,3); lw=rng.uniform(.2,2,3)
    def F(s):
        gg=g*(1+s*phi); z=-np.concatenate([np.cumsum(gg[::-1])[::-1],[0]]); T=np.concatenate([rt,z[0]-lu*(1+s)]); Wt=np.concatenate([rw,lw])
        f=np.array([sum(w[j]*k(z[i]-z[j]) for j in range(n+1) if j!=i)+(Wt*k(z[i]-T)).sum() for i in range(n+1)]); return np.diff(f),z
    D,z=F(0.); num=(F(1e-5)[0]-F(-1e-5)[0])/2e-5
    A=lambda i,t: (b*np.minimum(abs(t-z[i]),abs(t-z[i+1]))**(-1-b)-b*np.maximum(abs(t-z[i]),abs(t-z[i+1]))**(-1-b))/g[i]
    for i in range(n):
        S=0; R=(rw*A(i,rt)*rt).sum(); L=(lw*A(i,z[0]-lu)*lu).sum()
        for l in range(n):
            if l>i: S+=g[l]*(sum(w[j]*A(i,z[j]) for j in range(l+1,n+1))+(rw*A(i,rt)).sum())*(phi[i]-phi[l])
            if l<i: S+=g[l]*(sum(w[j]*A(i,z[j]) for j in range(0,l+1))+(lw*A(i,z[0]-lu)).sum())*(phi[i]-phi[l])
        worst=max(worst,abs(num[i]-(-g[i]*(S+(L+R)*phi[i]-L)-b*D[i]*phi[i])))
print('(3.1): largest difference to finite differences',worst)
