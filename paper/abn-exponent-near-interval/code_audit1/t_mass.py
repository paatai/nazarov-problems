# Curated by Paata Ivanisvili
# Lemma 2.6: smallest quotient d(S)*10*log(q/G)/q for sets S with d(S)<=1/10, q>=200G; plus the numbers in the proof.
import numpy as np
from martin import Martin
rng=np.random.default_rng(7); best=1e9; cnt=tried=0
while cnt<3000:
    tried+=1
    k=rng.integers(2,6); l=rng.dirichlet(np.ones(k)*rng.choice([.3,1,3])); 
    if l.min()<1e-6: continue
    g=10**rng.uniform(-10,-2.3,k-1); x=0; comps=[]
    for i in range(k):
        comps.append((x,x+l[i])); x+=l[i]+(g[i] if i<k-1 else 0)
    try: m=Martin(comps,80)
    except Exception: continue
    d=1-2*m.max()
    if d>.1 or d<=0: continue
    cnt+=1
    i0=int(np.argmax([u.max() for u in m.U]))
    for side in (1,-1):
        gd=0; i=i0
        while 0<=i+side<k:
            gd+=g[i] if side>0 else g[i-1]; i+=side
            q=sum(l[i:]) if side>0 else sum(l[:i+1])
            G=min(gd,q/200)      # any G <= gap distance is allowed
            for GG in (G,G/10,G/1000): 
                r=d*10*np.log(q/GG)/q
                if r<best: best=r; arg=(comps,q,GG,d)
print("sets that satisfy the hypothesis:",cnt,"of",tried,"random sets; smallest d(S)*10 log(q/G)/q =",best,"(must be >=1)",arg[1:])
R=.5025
print("2R^2<=",2*R*R," .88*.45/.5051=",.88*.45/.5051," arsinh 1=",np.arcsinh(1)," x1>=",-np.sqrt(R*R-.2025)," R-x1<=",R+np.sqrt(R*R-.2025))
L=5.29; print("value at L=5.29:",np.exp(L)*(.22*L-.484)/(L*(2*L+4.84)),"log200=",np.log(200)," log(1.08+1/200)=",np.log(1.085)," 14/3+2*.082=",14/3+.164)
s=np.linspace(1e-6,50,200001); print("min arsinh/(min(s,1)):",(np.arcsinh(s)/np.minimum(s,1)).min())
