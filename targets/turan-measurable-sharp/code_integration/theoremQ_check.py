# Curated by Paata Ivanisvili
# integrator's own test of Theorem Q (products with arbitrary real steps, constant 4) of the blind reconstruction, Section 5.5:
# (A) eta + X <= log 4 with X = int max_j log+(K_j/|v-v_j|) d omega, maximised over the points v_j; (B) Lemma 7 identity and Lemma 8; (C) Theorem Q itself, E = worst sublevel set
import numpy as np
rng=np.random.default_rng(31); n=6000; th=(np.arange(n)+.5)/n*np.pi; v=np.sin(th/2)**2; s=.36
def X(K,vj): return np.mean(np.max(np.log(np.maximum(1,np.array(K)[:,None]/np.maximum(1e-12,np.abs(v[None,:]-np.array(vj)[:,None])))),axis=0))
best=(0,)
for m in (2,3,4,5,7):
    for z in np.concatenate([np.linspace(.02,.36,8),np.linspace(.37,.5,10)]):
        eta=max(0,np.log(np.sin(np.pi*z)/np.sin(np.pi*s)))
        for pf in (0,.3,.7,.99):
            # largest d with d(m-1+z)=1+p0, p0=pf*z*d
            d=1/(m-1+z-pf*z); p0=pf*z*d; c=min(z,s)*d; K=[c]*m
            if p0>0: K[0]=max(c-p0,0)
            for r in range(3):
                vj=rng.random(m); 
                if p0>0: vj[0]=0
                x=X(K,vj); st=.3
                for k in range(120):
                    w=np.clip(vj+rng.normal(size=m)*st,0,1); 
                    if p0>0: w[0]=0
                    y=X(K,w)
                    if y>x: x,vj=y,w
                    elif k%15==14: st*=.6
                if eta+x>best[0]: best=(eta+x,m,round(float(z),3),pf,np.round(np.sort(vj),3))
print('(A) max of eta+X found:',best,' log 4 =',np.log(4))
e=0; l8=9
for k in range(3000):
    tau=rng.random(); R=10**rng.uniform(-2,1.5); e=max(e,abs(np.mean(np.abs(v-tau)<R*np.sqrt(v*(1-v)))-2/np.pi*np.arctan(R)))
    K=rng.random()*.9+.001; P=np.mean(np.log(np.maximum(1,K/v))); l8=min(l8,P-X([K],[tau]),4*np.sqrt(K)/np.pi*(1+((1-K)**-.5-1)/9)-P)
print('(B) identity error',e,' Lemma 8 min slack',l8)
G=8001; t=(np.arange(G)+.5)/G; w=0
def q(x0,im,h):
    lg=np.zeros(G)
    for a,b,k in zip(x0,im,h): lg+=.5*np.log(np.sin(k*(t-a)/2)**2+np.sinh(k*b/2)**2+1e-300)
    o=np.sort(lg); d=(np.arange(G)+1)/G; N=len(h); r=o[-1]-o-N*np.log(4/d); j=np.argmax(r[80:])+80; return r[j]/N,d[j]
for N in (1,2,3,5,8):
    b=(-9,)
    for r in range(6):
        h=2*np.pi*10**rng.uniform(-1,1.3,N); x=rng.random(N); im=np.zeros(N) if r%2 else abs(rng.normal(size=N))*.02; y=q(x,im,h); st=.3
        for k in range(500):
            h2=np.clip(h*np.exp(rng.normal(size=N)*st*(rng.random(N)<.5)),.3 if r%3 else 2*np.pi,300); x2=x+rng.normal(size=N)*st*.3; y2=q(x2,im,h2)
            if y2[0]>y[0]: h,x,y=h2,x2,y2
            elif k%40==39: st*=.75
        if y[0]>b[0]: b=(y[0],y[1],np.round(h,2))
    print('(C) N',N,'max of (1/N) log(ratio/(4/|E|)^N) =',round(b[0],4),'|E|',round(b[1],3),'h',b[2],flush=True)
