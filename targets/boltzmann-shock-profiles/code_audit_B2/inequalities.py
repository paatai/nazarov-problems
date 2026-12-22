# Curated by Paata Ivanisvili
# Random tests of the explicit inequalities in constructor_A2.md: (3.7), (4.1), (4.3), the inequality in Lemma 5.1, (B) in 3.2,
# the density bound used in Lemma 6.6, and 3(A-B)^2 <= (2A+4B)(A log(A/B)-A+B).
import numpy as np
rng=np.random.default_rng(1)
def sph(k):
    s=rng.standard_normal((k,3)); return s/np.linalg.norm(s,axis=1)[:,None]
def inV(v,n): return (np.linalg.norm(v,axis=-1)<=n)&(abs(v[...,0])>=1/n)
def sampleV(n,mode):
    while True:
        if mode==0: v=rng.uniform(-n,n,3)
        elif mode==1: v=sph(1)[0]*n*np.sqrt(1-rng.random()**4*0.3)            # close to |v|=n
        elif mode==2: v=sph(1)[0]*n*rng.random()**3                            # slow
        else: v=np.array([rng.uniform(-2/n,2/n),*(sph(1)[0][1:]*n*rng.random())]) # near xi=0
        if inV(v,n): return v
# (B): first component of v' uniform with density 1/|g|; (3.7)
print("--- (3.7): max of p_n - tau, max of tau - 4/(n|g|) - p_n, max of (d+d*)/2 - tau (all must be <= 0 up to Monte Carlo error)")
for n in (5,20,100):
    a=b=c=-9
    for t in range(1500):
        v,w=sampleV(n,rng.integers(4)),sampleV(n,rng.integers(4)); g=np.linalg.norm(v-w); cc=(v+w)/2; C=np.linalg.norm(cc)
        S=v@v+w@w; R=C*g; tau=min(1,(n*n-S/2)/R) if R>0 else 1
        s=sph(4000); p=np.mean(inV(cc+g/2*s,n)&inV(cc-g/2*s,n))
        se=3.5*np.sqrt(max(p*(1-p),1/4000)/4000)
        a=max(a,p-tau-se); b=max(b,tau-4/(n*g)-p-se); d=(1-v@v/n**2+1-w@w/n**2)/2; c=max(c,d-tau)
    print(f"n={n}: {a:.2e} {b:.2e} {c:.2e}")
# (4.1): int beta dt <= 10 r / c
print("--- (4.1): (c/r) int_0^infty beta(t) dt  (claim <= 10)")
for c in (1.0,0.3,0.05):
    for r in (0.25,0.05,0.005):
        x=np.geomspace(r*1e-7,r,1500); t=np.geomspace(1e-9,1e4*r/c+1,3000)
        Y=1/x[:,None]; T=t[None,:]; y=np.clip(2/(c*T),1/r,Y); sup=np.where(Y>=1/r,y*y*np.exp(-c*y*T),0)
        I=np.trapezoid(sup,t,axis=1); val=2*np.trapezoid(x*I,x)
        print(f"c={c} r={r}: {val*c/r:.3f}",end="  ")
    print()
# (4.3)
print("--- (4.3): min over pairs of |g| int_Sigma |xi'| exp(-3n/|xi'|) / (n^2 max(d(v*),tau/1)) (must stay positive, uniformly in n)")
for n in (20,100,1000):
    m1=m2=9
    for t in range(3000):
        while True:
            v=sph(1)[0]*n*np.sqrt(rng.uniform(0.5,1))
            if rng.random()<0.5: v=sph(1)[0]*n*np.sqrt(1-10**rng.uniform(-6,-1))
            if abs(v[0])<n/4 and inV(v,n): break
        w=sampleV(n,rng.integers(4))
        if rng.random()<0.5:
            w=sph(1)[0]*n*np.sqrt(1-10**rng.uniform(-6,-1))
        if not inV(w,n): continue
        # rotate w about the axis to an admissible angle
        phi=np.arctan2(v[2],v[1])+rng.uniform(np.pi/3,2*np.pi/3); q=np.hypot(w[1],w[2]); w=np.array([w[0],q*np.cos(phi),q*np.sin(phi)])
        g=np.linalg.norm(v-w); cc=(v+w)/2; C=np.linalg.norm(cc); S=v@v+w@w; tau=min(1,(n*n-S/2)/(C*g)); ch=cc/C
        z=rng.uniform(-tau,tau,2000); th=rng.uniform(0,2*np.pi,2000); p=np.array([1,0,0])-ch[0]*ch; p/=np.linalg.norm(p); qv=np.cross(ch,p)
        s=z[:,None]*ch+np.sqrt(1-z*z)[:,None]*(np.cos(th)[:,None]*p+np.sin(th)[:,None]*qv)
        v1=cc+g/2*s; v2=cc-g/2*s; ok=(abs(v1[:,0])>=1/n)&(abs(v2[:,0])>=1/n)
        J=g*np.mean(ok*abs(v1[:,0])*np.exp(-3*n/np.maximum(abs(v1[:,0]),1e-300)))   # divided by tau already (sampling |z|<=tau)
        m1=min(m1,J/n**2); m2=min(m2,g*np.mean(ok*abs(v1[:,0]))/n**2)
    print(f"n={n}: with the exponential {m1:.2e}; without it {m2:.3f}")
# Lemma 5.1
print("--- Lemma 5.1: max of [ |g|{...} + |g| tau phi(v)/18 - 4 phi(v)/n ] / (|g| |v*|^{5/2} 1{|v|^2>=b/2}) over pairs |v*|<=|v|")
for n in (30,200):
    for b in (17.0,100.0):
        Phi=lambda y: np.maximum(y-b,0)**1.25
        M=-9; bad=0
        for t in range(3000):
            v,w=sampleV(n,rng.integers(4)),sampleV(n,rng.integers(4))
            if rng.random()<0.5: v=sph(1)[0]*np.sqrt(b)*rng.uniform(0.5,3); w=sph(1)[0]*np.sqrt(b)*rng.uniform(0,3)
            if not(inV(v,n) and inV(w,n)): continue
            if w@w>v@v: v,w=w,v
            g=np.linalg.norm(v-w); cc=(v+w)/2; S=v@v+w@w; R=np.linalg.norm(cc)*g; tau=min(1,(n*n-S/2)/R)
            s=sph(3000); v1=cc+g/2*s; v2=cc-g/2*s; ok=inV(v1,n)&inV(v2,n); p=ok.mean()
            G=np.mean(ok*(Phi((v1**2).sum(1))+Phi((v2**2).sum(1))))
            X=g*(G-p*(Phi(v@v)+Phi(w@w)))+g*tau*Phi(v@v)/18-4*Phi(v@v)/n
            se=g*3*np.std(ok*(Phi((v1**2).sum(1))+Phi((v2**2).sum(1))))/np.sqrt(3000)+g*3*np.sqrt(max(p*(1-p),1/3000)/3000)*(Phi(v@v)+Phi(w@w))
            X-=se
            if v@v<b/2: bad+= X>1e-9
            else: M=max(M,X/(g*(w@w)**1.25+1e-12) if (w@w)>1e-3 else (-9 if X<=1e-6 else 99))
        print(f"n={n} b={b}: {M:.3f} (finite constant C), violations with |v|^2<b/2: {bad}")
A=10**rng.uniform(-6,6,10**6); B=10**rng.uniform(-6,6,10**6)
print("--- min of (2A+4B)(A log(A/B)-A+B)/(3(A-B)^2):",np.min((2*A+4*B)*(A*np.log(A/B)-A+B)/(3*(A-B)**2)))
# density of v' for fixed v, v* uniform in B(0,1/2): claim <= C r/|v-y|, r=1
v=np.array([0.3,0.2,0.0]); N=4*10**6
w=rng.uniform(-.5,.5,(N,3)); w=w[(w**2).sum(1)<.25]; s=sph(len(w)); g=np.linalg.norm(v-w,axis=1); y=(v+w)/2+g[:,None]/2*s; rr=np.linalg.norm(y-v,axis=1)
h,e=np.histogram(rr,bins=np.linspace(0,1,21)); dens=h/len(w)/(4/3*np.pi*(e[1:]**3-e[:-1]**3)); print("--- |v-y| * density of v' (spherical mean about v):",np.round(dens*(e[1:]+e[:-1])/2,3))
