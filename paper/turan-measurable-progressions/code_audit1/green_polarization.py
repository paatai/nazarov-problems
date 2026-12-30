# Curated by Paata Ivanisvili
# Tests for O1 (full version). Circle R/dZ with d = 1.
# G_E(t) = Green function of the sphere minus E (E = union of arcs of the unit circle) with pole 0, at the point e^{2 pi i t}.
# Test 1 (polarization lemma): G_{E^s}(t) >= G_E(t) on the half circle H+, where E^s = E n sE in H+, E u sE in H-.
# Test 2 (exact bound): E in [0,L], |E| = b, t in [0,L]:
#    cosh G_E(t) <= sin(pi(L-b/2))/sin(pi b/2) if b >= 2L-1,   <= 1/sin(pi b/2) if b <= 2L-1.
import numpy as np
rng=np.random.default_rng(5)
TH=(np.arange(200)+0.5)*np.pi/200
def clean(iv):                       # sorted disjoint arcs in [0,1), merges touching arcs, circular
    iv=sorted([a,b] for a,b in iv if b-a>1e-12); out=[]
    for a,b in iv:
        if out and a<=out[-1][1]+1e-12: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return out
def green(iv):
    """iv: disjoint arcs [a_j,b_j], 0<=a_1<b_1<a_2<...<=1 (joined over 1 = 0 if they touch). returns function G(t)"""
    iv=[list(x) for x in iv]
    if len(iv)>1 and iv[0][0]<=1e-12 and iv[-1][1]>=1-1e-12:
        l=iv.pop(); iv[0][0]=l[0]-1
    n=len(iv); a=np.array([x[0] for x in iv]); b=np.array([x[1] for x in iv])
    gaps=[(b[j],(a[j+1] if j+1<n else a[0]+1)) for j in range(n)]
    fr=np.array([(k-n/2) for k in range(n+1)])
    def basis(t):
        t=np.asarray(t)[...,None]; pos=fr[fr>0]
        c=[np.cos(2*np.pi*pos*t),np.sin(2*np.pi*pos*t)]
        if n%2==0: c.append(np.ones(t.shape))
        return np.concatenate(c,axis=-1)
    def w(t,j):      # sqrt of |prod sin sin| divided by sqrt((t-lo)(hi-t))
        t=np.asarray(t); p=np.ones(t.shape); lo,hi=gaps[j]
        for k in range(n):
            for e in (a[k],b[k]):
                s=np.abs(np.sin(np.pi*(t-e)))
                if abs(((e-lo+0.5)%1)-0.5)<1e-13: s=np.where(np.abs(t-lo)>0,s/np.maximum(np.abs(t-lo),1e-300),np.pi)
                elif abs(((e-hi+0.5)%1)-0.5)<1e-13: s=np.where(np.abs(t-hi)>0,s/np.maximum(np.abs(t-hi),1e-300),np.pi)
                p=p*s
        return np.sqrt(p)
    M=[]
    for j,(lo,hi) in enumerate(gaps):
        t=(lo+hi)/2-(hi-lo)/2*np.cos(TH); M.append((basis(t)/w(t,j)[:,None]).mean(axis=0))
    _,_,V=np.linalg.svd(np.array(M)); c=V[-1]
    pos=fr[fr>0]; m=len(pos); top=np.hypot(c[m-1],c[2*m-1])/2      # modulus of the leading coefficient of T
    c=c/top*2.0**(-n)
    def G(t):
        t=np.atleast_1d(np.asarray(t,float)); r=np.zeros(t.shape)
        for i,x in enumerate(t):
            for j,(lo,hi) in enumerate(gaps):
                y=x
                while y<lo: y+=1
                while y>hi: y-=1
                if lo<y<hi:
                    tm=np.arccos(np.clip(((lo+hi)/2-y)/((hi-lo)/2),-1,1)); th=TH/np.pi*tm
                    s=(lo+hi)/2-(hi-lo)/2*np.cos(th)
                    r[i]=abs(np.pi*(basis(s) @ c/w(s,j)).mean()*tm)
        return r
    return G
def inside(iv,t):
    t=np.asarray(t)%1; r=np.zeros(t.shape,bool)
    for a,b in iv: r|=((t>=a)&(t<=b))
    return r
def polar(iv,c):                    # mirror points c, c+1/2; H+ = (c,c+1/2)
    pts={0.0,1.0,c%1,(c+.5)%1}
    for a,b in iv:
        for e in (a,b): pts|={e%1,(2*c-e)%1}
    pts=np.array(sorted(pts)); mid=(pts[1:]+pts[:-1])/2
    A=inside(iv,mid); B=inside(iv,2*c-mid); hp=((mid-c)%1)<.5
    S=np.where(hp,A&B,A|B)
    return clean([[pts[i],pts[i+1]] for i in range(len(mid)) if S[i] and pts[i+1]-pts[i]>1e-9])
if __name__=="__main__":
    G=green([[.1,.4]]); t=np.array([.5,.75,.95]); print("check with one arc:",np.abs(np.cosh(G(t))-np.abs(np.sin(np.pi*(t-.25)))/np.sin(np.pi*.15)).max())
    worst=1e9; n1=0; small=[]
    for it in range(3000):
        n=rng.integers(1,5); e=np.sort(rng.random(2*n))
        if np.diff(e).min()<.004 or e[0]+1-e[-1]<.004: continue
        iv=[[e[2*i],e[2*i+1]] for i in range(n)]; c=rng.random()
        E2=polar(iv,c); L=[x for x in E2]
        if min(b-a for a,b in L)<.002: continue
        z=np.sort(np.concatenate([[x[0] for x in L],[x[1] for x in L]])); 
        if len(z)>2 and np.diff(z).min()<.002: continue
        t=(c+rng.random(12)/2)%1
        g0=green(iv)(t); d=green(E2)(t)-g0; worst=min(worst,d.min()); n1+=1; small+=list(d[g0>.01])
    print("Test 1: %d configurations, min of G_{E^s}-G_E on H+ = %.2e"%(n1,worst))
    small=np.array(small); print("        points with G_E > 0.01: %d, smallest difference %.2e, median %.3f"%(len(small),small.min(),np.median(small)))
    q=0; n2=0; rec=None
    for it in range(6000):
        L=rng.uniform(.05,.999); n=rng.integers(1,5); e=np.sort(rng.random(2*n))*L
        if rng.random()<.5: e[0]=0
        if rng.random()<.3: e[-1]=L
        if np.diff(e).min()<.003*L or L-sum(e[1::2]-e[0::2])<1e-6: continue
        iv=[[e[2*i],e[2*i+1]] for i in range(n)]; b=sum(y-x for x,y in iv)
        B=np.sin(np.pi*(L-b/2))/np.sin(np.pi*b/2) if b>=2*L-1 else 1/np.sin(np.pi*b/2)
        t=np.concatenate([[1e-9,L-1e-9],rng.random(25)*L]); g=np.cosh(green(iv)(t)); r=(np.arccosh(np.maximum(g,1))/np.arccosh(B)).max(); n2+=1
        if r>q: q=r; rec=(L,b,iv)
    print("Test 2: %d sets, max of G_E(t)/arccosh(bound) = %.6f"%(n2,q), rec)
