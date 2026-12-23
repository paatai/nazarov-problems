# Necessity in Theorem 8.2: the sum of D_n - (G_n - G_{n+1}) = sum (P_n + R_n) should be >= c * sum M_n for small sequences,
# also for sequences that cross zero linearly (where single terms can be bad).
import numpy as np
rng=np.random.default_rng(12)
def parts(y,q):
    # y[i]=y_{i+1}, q[i]=q_i, i=0..L-1 ; index n=1..L-2
    n=np.arange(1,len(q)-1)
    return y[n],(y[n-1]+y[n])/2,(y[n-1]+2*y[n]+y[n+1])/4,q[n],(q[n-1]+q[n])/2,(q[n-1]+2*q[n]+q[n+1])/4
def P6(Y,W,V,Q,S,Z): return (4*Y**2+Q**2)**3/16+32*(V+Q*S/4)**2+8*(Z-Y*S)**2+80*Y**2*W**2+16*Y*Q*W*S+12*Q**2*W**2+12*Y**2*S**2+5*Q**2*S**2
def Mn(Y,W,V,Q,S,Z): return V**2+Z**2+(Y**2+Q**2)**3+(Y**2+Q**2)*(W**2+S**2)
def G(Y,W,Q,S): return (4*Y-12*W-Q**2/2+4/3*Y**3+Y*Q**2/2-4*Y*W+Q*S+3*Y**4+1.5*Y**2*Q**2-Q**4/8+1.5*Q**2*W-Y*Q*S+12*W**2-S**2-1.6*Y**5-1.5*Y**3*Q**2-11/16*Y*Q**4-16*Y**3*W-4*Y*Q**2*W-4*Y**2*Q*S+11/8*Q**3*S-16*Y*W**2-3*Y*S**2-2*Q*W*S
   +12*Y**4*W+6*Y**2*Q**2*W+Q**4*W+4*Y**3*Q*S+5*Y*Q**3*S+32*W**3+14*W*S**2)
def D(Y,W,V,Q,S,Z):
    L=np.longdouble; Y,W,V,Q,S,Z=[np.asarray(t,L) for t in (Y,W,V,Q,S,Z)]
    q0,q1,q2=2*S-Q,Q,4*Z-2*S-Q; u=[(1+a-b*b/8)**2 for a,b in ((2*W-Y,q0),(Y,q1),(4*V-2*W-Y,q2))]
    h2=lambda *z: sum(z[i]*z[j] for i in range(len(z)) for j in range(i,len(z))); h4=lambda a,b: sum(a**i*b**(4-i) for i in range(5))
    J6=2*u[0]**3+6*u[0]**2*u[1]+6*u[0]*u[1]**2+6*u[0]*u[1]*u[2]+3*u[0]**2*h2(q0,q0,q1,q1)+6*u[0]*u[1]*h2(q0,q1,q1,q2)+6*u[0]*h4(q0,q1)+q0**6
    J4=2*u[0]**2+4*u[0]*u[1]+4*u[0]*h2(q0,q1)+q0**4; J2=2*u[0]+q0**2
    return J6/6-J4/2-J2-2*np.log(u[0])+L(5)/3
def ratio(z):   # z: complex sequence zeta^1+i zeta^2, y_{n+1}=(-1)^n z.real, q_n=(-1)^n z.imag
    n=np.arange(len(z)); s=(-1.0)**n; y=s*z.real; q=s*z.imag
    a=parts(y,q); Y,W,V,Q,S,Z=a; g=G(*[np.asarray(t,np.longdouble) for t in (Y,W,Q,S)]); tot=np.sum(D(*a)[:-1])-(g[0]-g[-1]); m=Mn(*a)[:-1].sum()
    loc=(D(*a)[:-1]-(g[:-1]-g[1:]))/np.maximum(Mn(*a)[:-1],1e-300)
    return float(tot/m), float(loc.min()), float(np.sum(P6(*a)[:-1])/m)
for rho in (.1,.05,.02):
    out={}
    for name in ('linear crossing','random slow','rough','complex rotation'):
        r=[]
        for t in range(200):
            L=int(rng.integers(12,120)); x=np.linspace(-1,1,L)
            if name=='linear crossing': z=rho*(x*np.exp(2j*np.pi*rng.random())+0.3*rng.random()*np.exp(2j*np.pi*rng.random()))
            elif name=='random slow': z=sum(rng.normal()*np.exp(2j*np.pi*rng.random())*np.cos(k*np.pi*x*rng.random()*1.5+6.3*rng.random()) for k in range(1,5))
            elif name=='rough': z=rng.normal(size=L)+1j*rng.normal(size=L)
            else: z=np.exp(1j*rng.uniform(-2,2)*np.arange(L)*rng.random()**3)*(1+.2*x)
            z=rho*z/np.abs(z).max(); r.append(ratio(z))
        r=np.array(r); out[name]=(r[:,0].min(),r[:,0].max(),r[:,1].min(),r[:,2].min())
    print(f'rho={rho}:'); 
    for k,v in out.items(): print(f'   {k:18s} sum(P+R)/sum M in [{v[0]:.3f},{v[1]:.3f}];  worst single term {v[2]:.3f};  min sum P/sum M {v[3]:.3f}')
