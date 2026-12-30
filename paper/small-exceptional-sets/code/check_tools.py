# Curated by Paata Ivanisvili
# Numerical sanity checks of the tools (Lemma 2.1, Lemma 2.3, kernels of Section 2.3). Evidence only; the paper does not depend on this program. Run with OMP_NUM_THREADS=1 (about 30 s).
import numpy as np, math
rng=np.random.default_rng(7)
# (1) L1 norm of the trapezoid kernel against (Q+2)/(Q-3)
for Q in [8,16,64]:
    a=2.5; b=Q-0.5
    def Fej(b,t):
        x=b*t/2; s=np.where(np.abs(x)<1e-9,1.0,np.sin(x)/np.where(x==0,1,x)); return b/(2*np.pi)*s**2
    T=4000.0; N=8_000_001; t=np.linspace(-T/Q,T/Q,N); dt=t[1]-t[0]
    phi=(b*Fej(b,t)-a*Fej(a,t))/(b-a)
    print("Q",Q,"L1 norm (truncated integral)",round(float(np.sum(np.abs(phi))*dt),5),"bound",round((Q+2)/(Q-3),5),"integral",round(float(np.sum(phi)*dt),5))
# (2) decay of b(v)
i=np.arange(1,200001); ai=1/(8*i**2)
mx=-1e9
for v in np.concatenate([np.linspace(0.1,200,2000),np.logspace(2.3,6,2000)]):
    x=ai*v; lg=np.sum(np.log(np.abs(np.sin(x)/x)+1e-300)); mx=max(mx,lg-(1-math.sqrt(v/(8*math.e))))
print("max of log|b(v)| - (1-(v/8e)^(1/2)):",round(mx,4),"(must be <=0)")
# (3) Lemma 2.1 for random sums: |f(0)| <= C* n^{3/2} e^{C* n sqrt a} ||f||_{L2[a,a+1]}; smallest constant needed, by a generalized eigenvalue problem
worst=0
for trial in range(300):
    n=int(rng.integers(1,7)); a=float(rng.choice([0,0.01,0.05,0.2,0.5,1.0])); W=float(rng.choice([1,5,30,200]))
    om=np.sort(rng.uniform(-W,W,n)); y,w=np.polynomial.legendre.leggauss(400); y=a+(y+1)/2; w=w/2
    G=np.exp(1j*np.outer(y,om)); Gr=(G.conj().T*w)@G
    U,S,Vh=np.linalg.svd(np.sqrt(w)[:,None]*G,full_matrices=False); keep=S>S[0]*1e-11
    e0=np.ones(n)
    val=np.linalg.norm((Vh[keep]@e0)/S[keep])      # sup |f(0)|/||f||
    # solve for C: val = C n^{1.5} e^{C n sqrt a}
    lo,hi=0,50
    for _ in range(80):
        m=(lo+hi)/2
        if m*n**1.5*math.exp(m*n*math.sqrt(a))<val: lo=m
        else: hi=m
    worst=max(worst,hi)
print("largest constant needed in Lemma 2.1 for the tested sums:",round(worst,3)," (constant of the proof for A=316: %.2f)"%(2*math.sqrt(2*math.log(632)+4)))
# (4) Lemma 2.3: the bounds for the kernel k_R
def kR(R,v,m=400):
    th=(np.arange(m)+0.5)*np.pi/m
    # k_R(v)=(1/(pi R^2)) int_{disc} P_|y|(v-x) dx dy
    r=(np.arange(m)+0.5)*R/m
    rr,tt=np.meshgrid(r,2*th); x=rr*np.cos(tt); yy=np.abs(rr*np.sin(tt))
    return np.sum(rr*yy/(np.pi*(yy**2+(v-x)**2)))*(R/m)*(2*np.pi/m)/(np.pi*R**2)
for v in [0,0.5,1,1.5,2,3,5,10]:
    print("v/R",v,"k_R*R",round(kR(1.0,v),4),"bound",1.0 if v<2 else round(1/v**2,4))
