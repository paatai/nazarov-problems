# Curated by Paata Ivanisvili
# Second reading of Remark 6.1 (insertion of a ball at the apex), made during the merge of the audits; evidence only, the proof is in the paper.
# n = 2: K = {|angle| <= th0, |x| <= 1}, C = {|x| <= s}.
# G = K minus A is a union of grid squares (no grid line through 0) that satisfies the core condition (1.4) with the smallest possible delta;
# then the largest share of G_R on segments [x,y], x in C_R, y in K_R, is compared with this delta for growing R.
# Both maxima are taken over random segments, so they are lower bounds. Expected: no share clearly above delta(G) for large R.
import numpy as np
rng=np.random.default_rng(104); th0=0.7; s=0.35
def inG(p,cubes,h):
    i=np.floor(p/h-.5).astype(int); out=np.zeros(p.shape[:-1],bool)
    for c in cubes: out|=(i[...,0]==c[0])&(i[...,1]==c[1])
    r=np.hypot(p[...,0],p[...,1]); return out&(r<=1)&(np.abs(np.arctan2(p[...,1],p[...,0]))<=th0)
def pts(r,a): return np.stack([r*np.cos(a),r*np.sin(a)],-1)
def share(x,y,f,m=1500):
    t=(np.arange(m)+.5)/m; z=x[:,None,:]+(y-x)[:,None,:]*t[None,:,None]; return f(z).mean(1)
for trial in range(3):
    h=0.06; cubes=[]
    for _ in range(4):
        r=rng.uniform(.72,.97); a=rng.uniform(-th0,th0); p=pts(r,a); cubes.append(tuple(np.floor(p/h-.5).astype(int)))
    f=lambda z:inG(z,cubes,h)
    # delta for the original pair: random x with |x| = s, y in K
    d0=0
    for _ in range(40):
        a=rng.uniform(-th0,th0,3000); b=rng.uniform(-th0,th0,3000); d0=max(d0,share(pts(np.full(3000,s),a),pts(rng.uniform(s,1,3000),b),f,700).max())
    e=np.array([f(pts(np.linspace(s,1,4000),w)).mean()*(1-s) for w in np.linspace(-th0,th0,400)]).mean()
    line='trial %d: delta(G) ~ %.4f, mean over directions of |{r}| / (1-s) = %.4f ;'%(trial,d0,e/(1-s))
    for R in (5,50,500,5000,50000):
        g=lambda z:(lambda rr:inG(z*((rr-R)/rr)[...,None],cubes,h)&(rr>s+R))(np.hypot(z[...,0],z[...,1]))
        w=0
        for _ in range(30):
            n=3000; a=rng.uniform(-th0,th0,n); y=pts(rng.uniform(s,1,n)+R,a)
            # segments that start on |x| = s+R: tangential ones have length ~ sqrt(R)
            T=np.sqrt((1-s)*(1+s+2*R)); b=a+rng.choice([-1,1],n)*T/R*rng.uniform(0,1,n)**2; b=np.clip(b,-th0,th0); x=pts(np.full(n,s+R),b)
            w=max(w,share(x,y,g,700).max())
        line+=' R=%d: %.4f'%(R,w)
    print(line,flush=True)
# Output of the run of 30 December 2026 (about 90 seconds):
# trial 0: delta(G) ~ 0.1700, mean over directions of |{r}| / (1-s) = 0.0186 ; R=5: 0.1629 R=50: 0.1571 R=500: 0.1571 R=5000: 0.1543 R=50000: 0.1557
# trial 1: delta(G) ~ 0.2300, mean over directions of |{r}| / (1-s) = 0.0188 ; R=5: 0.2257 R=50: 0.2300 R=500: 0.2257 R=5000: 0.2229 R=50000: 0.2286
# trial 2: delta(G) ~ 0.1500, mean over directions of |{r}| / (1-s) = 0.0183 ; R=5: 0.1457 R=50: 0.1443 R=500: 0.1429 R=5000: 0.1443 R=50000: 0.1443
