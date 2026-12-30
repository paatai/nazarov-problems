# Curated by Paata Ivanisvili
# Sanity test of 7.2/7.3: T_kappa(q) = int V[q].W[q] q dx on R^k for random positive Gaussian mixtures q,
# V, W by the heat representation (7.1), constants c_3 = c_4 = 1. Quotient T/I_kappa must stay above a positive constant as kappa' -> 0.
import numpy as np
rng=np.random.default_rng(5)
def lognodes(lo,hi,n):
    x,w=np.polynomial.legendre.leggauss(n); u=.5*(hi-lo)*x+.5*(hi+lo); return np.exp(u),.5*(hi-lo)*w
def triple(k,x1,s1,x2,s2,x3,s3,e1,e2):
    # int d_{e1}p_{s1}(x-x1).d_{e2}p_{s2}(x-x2) p_{s3}(x-x3) dx (gradients if e=1), p_s = heat kernel
    a,b,c=1/(4*s1),1/(4*s2),1/(4*s3); S=a+b+c
    m=(a[...,None]*x1+b[...,None]*x2+c[...,None]*x3)/S[...,None]
    E=a*((x1-m)**2).sum(-1)+b*((x2-m)**2).sum(-1)+c*((x3-m)**2).sum(-1)
    Z=(np.pi/S)**(k/2)*np.exp(-E)*(4*np.pi*s1)**(-k/2)*(4*np.pi*s2)**(-k/2)*(4*np.pi*s3)**(-k/2)
    dot=((m-x1)*(m-x2)).sum(-1)+k/(2*S)
    return Z*dot/(4*s1*s2) if (e1 and e2) else Z
def run(k,s,kp,n,trials):
    al=k+1-s; ka=kp+2*(k-s); v,wv=lognodes(-22,16,110); best=1e9
    for _ in range(trials):
        X=rng.normal(size=(n,k))*rng.choice([.3,1,3]); sg=10**rng.uniform(-3,.3,n); A=10**rng.uniform(-1.5,1,n)
        T=0.
        V1,V2=np.meshgrid(v,v,indexing='ij'); W=np.outer(wv*v**(al/2),wv*v**((al-ka)/2))
        for i in range(n):
            for j in range(n):
                for l in range(n):
                    T+=A[i]*A[j]*A[l]*(W*triple(k,X[i],sg[i]+V1,X[j],sg[j]+V2,X[l],np.full_like(V1,sg[l]),1,1)).sum()
        # I_kappa by Monte Carlo free quadrature: |grad q_sigma|^3 on a grid adapted to the mixture (k=2)
        g=np.unique(np.concatenate([np.concatenate([x0+np.sqrt(sg0)*np.linspace(-9,9,37) for x0,sg0 in zip(X[:,0],sg)]),np.linspace(-14,14,57)]))
        h=np.unique(np.concatenate([np.concatenate([x0+np.sqrt(sg0)*np.linspace(-9,9,37) for x0,sg0 in zip(X[:,1],sg)]),np.linspace(-14,14,57)]))
        wg=np.gradient(g); wh=np.gradient(h); G,Hh=np.meshgrid(g,h,indexing='ij'); I=0.
        sv,sw=lognodes(-9,3,24)
        for sig,w in zip(sv,sw):
            gx=gy=0
            for i in range(n):
                t=sg[i]+sig; P=A[i]*np.exp(-((G-X[i,0])**2+(Hh-X[i,1])**2)/(4*t))/(4*np.pi*t); gx=gx-P*(G-X[i,0])/(2*t); gy=gy-P*(Hh-X[i,1])/(2*t)
            I+=w*sig**((3-kp)/2)*(((gx**2+gy**2)**1.5)*np.outer(wg,wh)).sum()
        best=min(best,T/I)
    return best
for s in (1.55,1.8,1.95):
    for kp in (1e-3,.05,.3):
        if kp<s-1: print(f"k=2 s={s} kappa'={kp}: min T/I over 12 mixtures = {run(2,s,kp,4,12):.4g}",flush=True)
