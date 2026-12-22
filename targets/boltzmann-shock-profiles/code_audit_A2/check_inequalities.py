# Curated by Paata Ivanisvili
# Hostile audit A2, evidence only: random tests of the elementary inequalities of constructor_A2.md (hard spheres, cut-off V_n={|v|<=n,|xi|>=1/n}).
# (1) (3.7): tau >= p_n >= tau-4/(n|g|), tau >= (d+d_*)/2          (2) (B), (3.4): law of xi' uniform with density 1/|g|; |v'|^2=S/2+Rz
# (3) (4.1): int_0^oo beta(t)dt <= 10 r/c                         (4) (4.3): size of the set Sigma' cap Sigma relative to tau, and |xi'|+|xi'_*|>=0.05 n on it
# (5) Lemma 5.1: |g|{...} <= -|g| tau phi/18 + 4 phi/n + C|g||v_*|^{5/2}, also for |v| close to n; and the integrated form with random densities
# (6) Step 5 of Prop. 6.3: b <= L a + L/((L-1)log L)(b-a)log(b/a)  (7) Lemma 6.5: 3(A-B)^2 <= (2A+4B)(A log(A/B)-A+B)
import numpy as np, math
rng=np.random.default_rng(183)
def sph(m): x=rng.normal(size=(m,3)); return x/np.linalg.norm(x,axis=1)[:,None]
def pick(n,near):                                                       # random velocity in V_n; near: |v| close to n
    while True:
        r=n*(1-10.0**(-rng.uniform(1,6)) if near else rng.random()**rng.choice([.2,1,4])); v=r*sph(1)[0]
        if rng.random()<.3: x=rng.choice([-1,1])*rng.uniform(1/n,3/n); p=v[1:]/np.linalg.norm(v[1:]); v=np.array([x,*(p*math.sqrt(max(r*r-x*x,0)))])
        if abs(v[0])>=1/n and v@v<=n*n: return v
def geom(v,w,n): g=np.linalg.norm(v-w); c=(v+w)/2; S=v@v+w@w; R=np.linalg.norm(c)*g; tau=1. if n*n-S/2>=R else (n*n-S/2)/R; return g,c,S,R,tau
def part12(T=3000,m=20000):
    lo=hi=dd=u=-9
    for _ in range(T):
        n=float(rng.choice([5,20,100])); v,w=pick(n,rng.random()<.5),pick(n,rng.random()<.5); g,c,S,R,tau=geom(v,w,n); s=sph(m); a=c+g/2*s; b=c-g/2*s
        p=np.mean((np.sum(a*a,1)<=n*n)&(np.sum(b*b,1)<=n*n)&(abs(a[:,0])>=1/n)&(abs(b[:,0])>=1/n)); e=4*math.sqrt(.25/m)
        lo=max(lo,tau-4/(n*max(g,1e-9))-p-e); hi=max(hi,p-tau-e); dd=max(dd,(2-(v@v+w@w)/n**2)/2-tau)
        x=np.sort((a[:,0]-c[0])/(g/2)); u=max(u,np.max(abs((x+1)/2-np.arange(m)/m)))
    print(f'(1),(2) violations must be <=0: {lo:.4f} {hi:.4f} {dd:.1e}; Kolmogorov distance of xi\' to the uniform law {u:.3f} (noise {1.9/math.sqrt(m):.3f})')
def part3():
    worst=0
    for r in (1.,.5,.1,.01):
        for c in (1.,.3,.01):
            t=np.exp(np.linspace(math.log(1e-7*r/c),math.log(200*r/c),3000)); x=np.exp(np.linspace(math.log(r*1e-6),math.log(r),1500))
            Y=1/x; ys=np.clip(2/(c*t[:,None]),1/r,Y[None,:]); f=(x[None,:]*ys**2*np.exp(-c*ys*t[:,None])); worst=max(worst,np.trapezoid(2*np.trapezoid(f,x,axis=1),t)/(10*r/c))
    print(f'(3) largest value of int beta dt/(10r/c): {worst:.3f} (<=1)')
def part4(T=4000,m=20000):
    out=[]
    for n in (30.,100.,1000.):
        q=9.; h=9.
        for _ in range(T//3):
            while True:
                v=pick(n,rng.random()<.7)
                if v@v>=n*n/2 and abs(v[0])<n/4: break
            while True:
                w=pick(n,rng.random()<.5); cs=v[1:]@w[1:]/np.linalg.norm(v[1:])/np.linalg.norm(w[1:])
                if abs(cs)<=.5: break
            g,c,S,R,tau=geom(v,w,n); t0=min(tau,.5); z=rng.uniform(-t0,t0,m); th=rng.uniform(0,2*math.pi,m); ch=c/np.linalg.norm(c); p=np.array([1.,0,0])-ch[0]*ch; p/=np.linalg.norm(p); k=np.cross(ch,p)
            s=z[:,None]*ch+np.sqrt(1-z*z)[:,None]*(np.cos(th)[:,None]*p+np.sin(th)[:,None]*k); a=c+g/2*s; b=c-g/2*s
            ok=(abs(s[:,0])>=.1)&(abs(a[:,0])>=1/n)&(abs(b[:,0])>=1/n); assert np.all(np.sum(a*a,1)<=n*n*(1+1e-9)) and np.all(np.sum(b*b,1)<=n*n*(1+1e-9))
            q=min(q,ok.mean()*t0/tau); h=min(h,((abs(a[:,0])+abs(b[:,0]))[ok]).min()/n)
        out.append((n,round(q,3),round(h,3)))
    print('(4) n, min |Sigma\' cap Sigma|/tau, min (|xi\'|+|xi\'_*|)/n (>=0.05):',out)
def phi(y,b): return np.maximum(y-b,0)**1.25
def part5(T=20000,m=4000):
    C=0; w1=-9
    for _ in range(T):
        n=float(rng.choice([20,100,1000])); B2=10.0**rng.uniform(0,min(4,2*math.log10(n)-1)); v,w=pick(n,rng.random()<.6),pick(n,rng.random()<.3)
        if w@w>v@v: v,w=w,v
        g,c,S,R,tau=geom(v,w,n); z=(np.arange(m)+.5)/m*tau; gain=tau*np.mean(phi(S/2+R*z,B2)+phi(S/2-R*z,B2)); pv=phi(v@v,B2)                                                       # upper bound of the gain (without the condition on xi')
        w1=max(w1,gain-8/9*tau*phi(S,B2)*(1+1e-9)); need=gain-17/18*tau*pv
        if need>0: assert v@v>=B2/2; C=max(C,need/(w@w)**1.25)
    print(f'(5) gain <= 8/9 tau Phi(S): largest excess {w1:.1e}; constant C needed in the last term {C:.2f} (finite)')
def part5b():
    r=-9
    for _ in range(40):                                                  # Psi'/L for random two-component densities, partners slow: must be <= -c + small
        n=100.; M=3000; sl=rng.normal(size=(M,3))*rng.uniform(.2,1.); fa=np.array([pick(n,True) for _ in range(300)]); ws=np.concatenate([np.full(M,1/M),np.full(300,1e-7/300)]); V=np.concatenate([sl,fa]); keep=abs(V[:,0])>=1/n; V=V[keep]; ws=ws[keep]
        Lam=(ws*(V**2).sum(1)).sum(); B2=16*Lam+1; num=den=0
        for i in rng.integers(0,len(V),4000):
            pass
        idx=np.arange(len(V)-300,len(V)); 
        for i in idx[idx<len(V)][:150]:
            j=rng.choice(len(V),60,p=ws/ws.sum())
            for q in j:
                v,w=V[i],V[q]; g,c,S,R,tau=geom(v,w,n); s=sph(200); a=c+g/2*s; b=c-g/2*s; ok=(np.sum(a*a,1)<=n*n)&(np.sum(b*b,1)<=n*n)&(abs(a[:,0])>=1/n)&(abs(b[:,0])>=1/n)
                num+=g*(np.mean(ok*(phi(np.sum(a*a,1),B2)+phi(np.sum(b*b,1),B2)))-ok.mean()*(phi(v@v,B2)+phi(w@w,B2))); den+=np.linalg.norm(v)*phi(v@v,B2)
        r=max(r,num/den)
    print(f'(5b) fast particles with |v| near n in a slow gas: largest value of (production of the 7/2-moment)/L = {r:.3f} (must be negative)')
def part67():
    a=10.0**rng.uniform(-6,6,400000); b=10.0**rng.uniform(-6,6,400000); L=1+10.0**rng.uniform(-3,3,400000); r=np.max((b-L*a-L/((L-1)*np.log(L))*(b-a)*np.log(b/a))/(a+b)); k=np.max((3*(a-b)**2-(2*a+4*b)*(a*np.log(a/b)-a+b))/(a+b)**2)
    x=np.exp(rng.normal(0,.2,400000)); k2=np.max(3*(x-1)**2-(2*x+4)*(x*np.log(x)-x+1)); print(f'(6),(7) largest violation {r:.1e} {k:.1e} {k2:.1e} (<= rounding)')
part12(); part3(); part4(); part5(); part5b(); part67()
