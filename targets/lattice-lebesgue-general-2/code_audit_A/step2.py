# Section 5.1: (5.8) by brute force over all k near a scaled parabola-like arc; Step 3 covering; exact constants. Curated by Paata Ivanisvili
import numpy as np, math
A=(8/np.pi)**4; m=lambda x: np.minimum(1,A/np.maximum(np.abs(x),1e-9)**4)
rng=np.random.default_rng(1)
def test(g,gp,lam,Lam,j,d,N,z):
    L2=2.**d; L1=2.**(d+j)
    # xi_-, xi_+ by bisection
    def inv(v):
        a,b=0.,1.
        for _ in range(80): c=(a+b)/2; a,b=(c,b) if gp(c)<v else (a,c)
        return a
    xm,xp=inv(5/6*2.**-j),inv(6/5*2.**-j); U=5*2.**-j*N/12/Lam
    v1=np.arange(math.ceil(N*xm+z[0]),math.floor(N*xp+z[0])+1); Ar=lambda k: z[1]+N*g((k-z[0])/N); v2=np.floor(Ar(v1)+.5)
    sup=0; supA=0
    for k1 in np.unique(np.linspace(N*xm/2+z[0]+1,2*N*xp+z[0]-1,60).astype(int)):
        near=np.abs(k1-v1)<U
        if not near.any(): continue
        for D in np.concatenate([[0,1,3,7.9,8.1,9,12],np.geomspace(14,4000,25)])*L2:
            for s in (1,-1):
                k2=round(Ar(k1)+s*D); dk=abs(k2-Ar(k1))
                val=np.sum(m((k1-v1[near])/L1)*m((k2-v2[near])/L2))/(L1*min(1,(L2/max(dk,1e-9))**3)); sup=max(sup,val)
    return sup,len(v1)/(2.**-j*N/3/Lam)
cases=[("parabola x^2/2",lambda x:x*x/2,lambda x:x,1,1),("circle",lambda x:1-np.sqrt(1-x*x),lambda x:x/math.sqrt(1-x*x),1,1.54),("x^2/2+0.15x^2 sin(3 ln x)/10",lambda x:x*x/2*(1+.03*np.sin(3*np.log(np.maximum(x,1e-12)))),None,None,None)]
for name,g,gp,l,La in cases[:2]:
    for j,d,N in ((3,6,2.**17),(5,5,2.**19),(4,8,2.**20)):
        s,v=test(g,gp,l,La,j,d,N,rng.uniform(-3,3,2)); print(f"{name}: j={j} d={d} log2N={math.log2(N):.0f}: sup of the left side of (5.8)/(L1 min(1,(L2/|d_k|)^3)) = {s:.1f} (claimed <= 4000); |V|/(2^-j N/(3 Lam)) = {v:.3f} (>= 1)",flush=True)
# constants
tau=.035
print("7.2*2^-18 = %.3e <= tau^2/40 = %.3e; A = %.4f; 3.6^3 A = %.1f; 2.1*5.2*A = %.1f"%(7.2*2**-18,tau**2/40,A,3.6**3*A,2.1*5.2*A))
print("8*(96/5)^2 = %.1f <= 2950; (96/5)^2 = %.1f <= 400; 12/4*64/63 = %.4f <= 3.1; 4000*3.1*3*6/5 = %.0f <= 45000"%(8*(96/5)**2,(96/5)**2,3*64/63,4000*3.1*3.6))
print("sum of the densities / tau^2: %.4f < 0.25;  tau/32/ln(2)^2 = %.5f, (b): 0.017/8/ln(2)^2 = %.5f"%(1/40+1/20+1/40+.045,tau/32/math.log(2)**2,.017/8/math.log(2)**2))
for L in (8,8.5,10,20,100,1e4):
    J=np.arange(1,int(4000*L)+1.); s0=1+2*np.sum(m(J/L)); s2=2*np.sum(m(J/L)*J*J)+2*A*L**4/(4000*L); print("L=%g: sum m = %.3f L (7.2), sum m j^2 = %.2f L^3 (47)"%(L,s0/L,s2/L**3))
# Lemma Q: |Im g_L| on S_a
for L in (8,16,64,1024):
    J=np.arange(1,2000*L); s=np.linspace(.5/L,1/L,41); im=[np.sum(np.sinc(J/L/8)**2*np.sin(2*np.pi*J*x)) for x in s]; print("L=%d: min |Im g_L|/L on S_a = %.4f (0.1321)"%(L,min(im)/L))
