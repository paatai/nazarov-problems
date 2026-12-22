# Curated by Paata Ivanisvili
# Evidence only (no proof uses it): variance of the number of nodal components on the flat torus for smooth multipliers.
# f_T = sum chi(|k|/T)(xi cos kx + eta sin kx); two cut-offs: (A) chi(0) != 0, (B) chi supported in [0.6,1].
import numpy as np, sys, time
from scipy import ndimage as nd
rng=np.random.default_rng(1)
def bump(x):
    y=np.zeros_like(x); m=np.abs(x)<1; y[m]=np.exp(1-1/(1-x[m]**2)); return y
chi={'A':lambda r:bump(r),'B':lambda r:bump((r-0.8)/0.2)}
def comps(s):
    # number of components of the zero set on the torus from the two sign classes: 4-neighbour labels for +, 8-neighbour for -
    n=0
    for sg,st in ((s,nd.generate_binary_structure(2,1)),(~s,np.ones((3,3)))):
        lab,k=nd.label(sg,structure=st)
        # periodic identification with union-find
        p=list(range(k+1))
        def find(a):
            while p[a]!=a: p[a]=p[p[a]]; a=p[a]
            return a
        shifts=[0] if st.sum()==5 else [-1,0,1]
        for d in shifts:
            for a,b in zip(lab[-1],np.roll(lab[0],d)):
                if a and b: p[find(a)]=find(b)
            for a,b in zip(lab[:,-1],np.roll(lab[:,0],d)):
                if a and b: p[find(a)]=find(b)
        n+=len({find(a) for a in range(1,k+1)})
    return n   # number of nodal domains (N or N+1)
t0=time.time()
for name in 'AB':
    for T,G,S in ((10,256,600),(20,512,400),(40,1024,240)):
        k=np.fft.fftfreq(G,1/G); r=np.hypot(k[:,None],k[None,:])/T
        w=chi[name](r); out=[]
        for i in range(S//2):
            z=(rng.standard_normal((G,G))+1j*rng.standard_normal((G,G)))*w
            f=np.fft.ifft2(z)
            out+= [comps(f.real>0),comps(f.imag>0)]
        x=np.array(out,float); v=x.var(ddof=1); c=x-x.mean()
        print(name,T,'mean/T^2 %.4f'%(x.mean()/T**2),'var/T^2 %.4f +- %.4f'%(v/T**2,v/T**2*np.sqrt(2/len(x))),'skew %.2f kurt %.2f'%((c**3).mean()/v**1.5,(c**4).mean()/v**2),'%.0fs'%(time.time()-t0),flush=True)
