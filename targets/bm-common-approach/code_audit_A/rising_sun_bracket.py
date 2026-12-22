# Curated by Paata Ivanisvili
# Independent checks (evidence only) of Lemma 4.1 (rising sun, with atoms) and of the bracket in Proposition 5.1(B):  g/pi <= rho (1 + O(eps)),
# for multisets of density exactly rho = 1 whose points are concentrated in single points of heavy-tailed multiplicity (up to 10^5), far from 0.
import numpy as np
rng=np.random.default_rng(6)
def family(p,m,rho):                                      # components (a_j,b_j] from the right: a point inside the current interval extends it to the left
    out=[]; i=len(p)-1
    while i>=0:
        b=p[i]; mass=m[i]; i-=1
        while i>=0 and p[i]>b-mass/rho: mass+=m[i]; i-=1
        out.append((b-mass/rho,b,mass))
    return np.array(out[::-1])
bad=0; tests=0
for T in range(200):                                      # comparison with the definition U = {x: m((x,y]) > rho (y-x) for some y > x}
    n=rng.integers(1,25); p=np.sort(rng.uniform(0,40,n)); m=rng.integers(1,6,n).astype(float); rho=rng.uniform(.3,3); I=family(p,m,rho)
    bad+=(np.diff(np.c_[I[:-1,1],I[1:,0]],axis=1)<-1e-9).sum() if len(I)>1 else 0
    x=rng.uniform(-60,45,400); C=np.concatenate([[0],np.cumsum(m)]); k=np.searchsorted(p,x,side='right')
    U=np.array([any(C[j+1]-C[kk]>rho*(p[j]-xx)+1e-12 for j in range(kk,n)) for xx,kk in zip(x,k)]); V=((x[:,None]>I[:,0])&(x[:,None]<I[:,1])).any(1); tests+=400; bad+=(U!=V).sum()
print("Lemma 4.1: %d membership tests against the definition, disagreements %d"%(tests,bad))
def bav(s):                                               # b for the weight w = 1 on (1,2): int_1^2 M/(s sqrt(s^2-M^2)) dM
    s=np.maximum(abs(s),1.0); q1=np.sqrt(s*s-1); q2=np.sqrt(np.maximum(s*s-4,0)); return np.where(s>2,3/(s*np.maximum(q1+q2,1e-9)),q1/s)
Mg=np.linspace(1,2,2001)
tail=lambda r:np.trapezoid(np.arcsin(np.minimum(1,Mg/r)),Mg)            # int_r^oo b(s) ds, exact
for W,alpha,cap in ((8e6,1.2,2e3),(8e6,1.05,2e3),(1.6e7,.9,4e3)):   # window much larger than L (L <= 2 A cap)
    ln=[]; tot=0
    while tot<W: z=min(cap,np.ceil((1-rng.random())**(-1/alpha))); ln.append(z); tot+=z
    ln=np.array(ln); b=np.cumsum(ln)-W/2; I=family(b,ln,1.0); l=I[:,1]-I[:,0]; c=(I[:,0]+I[:,1])/2
    for eps,ratio in ((1/16,30.),(1/16,300.),(1/32,300.)):
        A=2/eps; big=np.argsort(-l)[:400]
        def L(t):
            t=np.atleast_1d(t); r=np.zeros(len(t))
            for i in big: r=np.maximum(r,A*l[i]*(1+abs(t-c[i])/(A*ratio*l[i]))**-2)
            return 1/eps+r
        Lb=L(b); okb=(l<=eps*Lb*(1+1e-9)).mean(); xs=np.concatenate([rng.uniform(-.1,.1,150)*W,b[np.argsort(-ln)[:20]],b[np.argsort(-ln)[:20]]+1.5*Lb[np.argsort(-ln)[:20]]]); xs=xs[abs(xs)<.2*W][:110]
        G=[]
        for x in xs:
            g=(ln*bav((x-b)/Lb)/Lb).sum(); far=.5*W; Lx=L(x)[0]; g+=tail((far-x)/Lx)+tail((far+x)/Lx); G.append(g/np.pi)   # outside the window: density 1
        G=np.array(G); print("W=%.0e tail %.2f: %6d points, multiplicity up to %.0e, eps=1/%d, A'/A=%4.0f: |I_j|<=eps L for %.4f of the intervals; g/pi in [%.3f, %.3f]  (window/L_max = %.0f)"%(W,alpha,len(b),ln.max(),round(1/eps),ratio,okb,G.min(),G.max(),W/Lb.max()),flush=True)
