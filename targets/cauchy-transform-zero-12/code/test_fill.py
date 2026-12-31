# Curated by Paata Ivanisvili
# S=(P+Q)/2, K=(P-Q)/2 on the double cover t^2=w: contraction |K(x)-K(y)|<|S(x)-S(y)|, K = conj(S)+const on each hole,
# omitted area of S = pi*R, second coefficients of S+kappa K.
import numpy as np
from slitdisc import slit
def coeffs(C,Rr,vertical,N=40,M=400):
    K=len(C); rows=[];rhs=[]; nun=2*K*N+K
    for k,(z,r) in enumerate(zip(C,Rr)):
        th=2*np.pi*(np.arange(M)+.5)/M; w=z+r*np.exp(1j*th); s=np.sqrt(z+0j)*np.sqrt(w/z); A=np.zeros((M,nun)); pr=np.real if vertical else np.imag
        for j,(zz,rr) in enumerate(zip(C,Rr)):
            for n in range(1,N+1):
                b=((rr/(w-zz))**n-(rr/(-zz))**n)/s; A[:,2*(j*N+n-1)]=pr(b); A[:,2*(j*N+n-1)+1]=pr(1j*b)
        A[:,2*K*N+k]=-1; rows.append(A); rhs.append(-pr(1/s))
    x=np.linalg.lstsq(np.vstack(rows),np.concatenate(rhs),rcond=1e-13)[0]; return (x[0:2*K*N:2]+1j*x[1:2*K*N:2]).reshape(K,N)
def ev(a,C,Rr,t):
    w=t*t; H=np.ones_like(w)
    for j,(zz,rr) in enumerate(zip(C,Rr)):
        for n in range(1,a.shape[1]+1): H=H+a[j,n-1]*((rr/(w-zz))**n-(rr/(-zz))**n)
    return H/t
rng=np.random.default_rng(7)
for C,Rr in [([1.0],[.5]),([1.0,-1.5+1j],[.5,.8]),([1.0,1j,-2.0],[.4,.3,1.2])]:
    a0=coeffs(C,Rr,False); a1=coeffs(C,Rr,True); P=lambda t:ev(a0,C,Rr,t); Q=lambda t:ev(a1,C,Rr,t); S=lambda t:(P(t)+Q(t))/2; K=lambda t:(P(t)-Q(t))/2
    w=rng.normal(size=200000)*2+1j*rng.normal(size=200000)*2
    w=np.concatenate([w]+[z+r*(1+10**rng.uniform(-4,0,40000))*np.exp(1j*rng.uniform(0,6.28,40000)) for z,r in zip(C,Rr)])
    ok=np.ones(len(w),bool)
    for z,r in zip(C,Rr): ok&=abs(w-z)>r
    t=np.sqrt(w[ok]); t*=rng.choice([-1,1],len(t)); p=rng.permutation(len(t)); s=t[p]
    rat=abs(K(t)-K(s))/abs(S(t)-S(s)); print(C,Rr,'max |K-K|/|S-S| =%.8f'%np.nanmax(rat[abs(t-s)>1e-9]))
    R=(slit(C,Rr)[0]-slit(C,Rr,True)[0]).real/2; area=0; dev=0
    for z,r in zip(C,Rr):
        th=2*np.pi*np.arange(4000)/4000; tt=np.sqrt(z+0j)*np.sqrt((z+r*np.exp(1j*th))/z); q=S(tt); dev=max(dev,abs(K(tt)-np.conj(q)-(K(tt)-np.conj(q)).mean()).max())
        area+=2*.5*np.sum((np.conj(q)*(np.roll(q,-1)-q)).imag)     # both lifts of the hole; sign = orientation
    print('   K-conj(S) constant on holes up to %.1e ; omitted area of S %.8f, pi*R %.8f'%(dev,area,np.pi*R))
