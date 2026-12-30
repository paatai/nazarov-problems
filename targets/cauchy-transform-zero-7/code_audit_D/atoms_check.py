# Curated by Paata Ivanisvili
# random positive point masses: lines of steepest descent from oo, sets A_j, merging levels J, rule (G5), |A_j| = 2 pi m_j, and the identity (2.3) of [A2] on a level curve
import numpy as np
rng=np.random.default_rng(2)
def test(n,N=720):
    x=rng.normal(size=n)+1j*rng.normal(size=n); q=rng.uniform(.3,1.5,size=n); m=q.sum()
    F=lambda z:(q/(z[...,None]-x)).sum(-1); U=lambda z:(q*np.log(np.abs(z[...,None]-x))).sum(-1)
    # critical points
    P=np.zeros(1,complex)
    for j in range(n): P=np.polyadd(P,q[j]*np.poly(np.delete(x,j)))
    crit=np.roots(P); lev=U(crit)
    # starting points on a large circle with arg of exp(W/m) = v/m, W = primitive of F : W = sum q_j log(z-x_j)
    R=60.0; v=(np.arange(N)+.5)*2*np.pi*m/N; th=v/m
    W0=lambda z:m*np.log(z)+ (q*np.log(1-x/z[...,None])).sum(-1)
    z=R*np.exp(1j*th)
    for _ in range(50):
        g=np.imag(W0(z)-m*np.log(z))+m*np.angle(z*np.exp(-1j*th)); z=z*np.exp(-1j*g/m)
    # descend: dz/ds = -conj(F)/|F| * local step, RK4 with step proportional to distance to charges and to |F|/|F'|
    end=-np.ones(N,int); act=np.ones(N,bool)
    f=lambda z:-np.conj(F(z))/np.abs(F(z))
    for it in range(60000):
        za=z[act]
        if za.size==0: break
        d=np.abs(za[:,None]-x).min(1); dc=np.abs(za[:,None]-crit).min(1); h=np.maximum(.03*np.minimum(d,dc),1e-5)
        k1=f(za);k2=f(za+h/2*k1);k3=f(za+h/2*k2);k4=f(za+h*k3); za=za+h/6*(k1+2*k2+2*k3+k4); z[act]=za
        d=np.abs(za[:,None]-x); j=d.argmin(1); done=d.min(1)<1e-3; idx=np.where(act)[0]; end[idx[done]]=j[done]; act[idx[done]]=False
    frac=np.array([(end==j).sum()/N*m for j in range(n)])
    # merging levels: components of {U<t} just above each critical value, via single linkage: at each saddle join the two charges reached by descending from it on both sides
    par=list(range(n)); 
    def find(a):
        while par[a]!=a: a=par[a]
        return a
    J=np.full((n,n),-np.inf); order=np.argsort(lev); ok=True; cross=0
    for c in order:
        dF=-(q/(crit[c]-x)**2).sum(); dirs=[np.exp(1j*(np.pi-np.angle(dF))/2)*s for s in (1,-1)]; ends=[]
        for dd in dirs:
            zz=np.array([crit[c]+1e-3*dd])
            for _ in range(20000):
                d=np.abs(zz[0]-x); 
                if d.min()<1e-3: break
                h=.03*min(d.min(),max(np.abs(zz[0]-crit).min(),1e-3)); k1=f(zz);k2=f(zz+h/2*k1); zz=zz+h*k2
            ends.append(int(np.abs(zz[0]-x).argmin()))
        a,b=find(ends[0]),find(ends[1]); A=[i for i in range(n) if find(i)==a]; B=[i for i in range(n) if find(i)==b]
        for i in A:
            for k in B: J[i,k]=J[k,i]=lev[c]
        par[b]=a
        # (G5) at this level: blocks = classes just above lev[c]; circular word must be non-crossing
        lab=np.array([find(e) for e in end]); w=[lab[0]]
        for l in lab[1:]:
            if l!=w[-1]: w.append(l)
        if len(w)>1 and w[0]==w[-1]: w.pop()
        for i1 in range(len(w)):
            for i2 in range(i1+1,len(w)):
                for i3 in range(i2+1,len(w)):
                    for i4 in range(i3+1,len(w)):
                        if w[i1]==w[i3] and w[i2]==w[i4] and w[i1]!=w[i2]: cross+=1
    ultra=max([J[a,b]-max(J[a,c],J[c,b]) for a in range(n) for b in range(n) for c in range(n) if len({a,b,c})==3] or [0])
    return np.abs(frac-q).max()*N/m/ (2),cross,ultra<=1e-9,(end<0).sum()
for n in (3,4,5,6,7): print(n,"max |A_j| error in units of 2 grid cells: %.2f, crossings (G5): %d, ultrametric: %s, unfinished lines: %d"%test(n))
