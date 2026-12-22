# Lemma 4 and the volume inequality for concrete bodies: random planar bodies of constant width 2 (Reuleaux polygons and
# their sums with discs), embedded as they are (n=2).  Evidence only.
import numpy as np
rng=np.random.default_rng(5); M=7200; th=np.arange(M)*2*np.pi/M; U=np.stack([np.cos(th),np.sin(th)],1); dt=2*np.pi/M
def body():
    # radius of curvature rho(th) in {0,2} with rho(th)+rho(th+pi)=2 and int rho e^{i th}=0: an odd number of equal-type arcs
    while True:
        m=2*rng.integers(1,6)+1; w=rng.dirichlet(np.ones(m))*np.pi       # arcs of a Reuleaux m-gon: angles w_i, sum pi
        cuts=np.concatenate([[0],np.cumsum(w)])                            # on [0,pi) rho alternates 2,0,2,...  (m odd)
        r=np.zeros(M//2); 
        for i in range(m): r[(th[:M//2]>=cuts[i])&(th[:M//2]<cuts[i+1])]=2*((i+1)%2)
        rho=np.concatenate([r,2-r]); z=(rho*np.exp(1j*th)).sum()*dt
        # close the curve by moving two cut points (Newton on z)
        for _ in range(60):
            J=[]; 
            for j in (1,2):
                s=2*(1 if j%2==1 else -1); J.append(s*np.exp(1j*cuts[j])*2)   # both opposite arcs change
            A=np.array([[J[0].real,J[1].real],[J[0].imag,J[1].imag]])
            z=sum((2 if i%2==0 else 0)*(np.exp(1j*cuts[i+1])-np.exp(1j*cuts[i]))/1j+(0 if i%2==0 else 2)*(-(np.exp(1j*cuts[i+1])-np.exp(1j*cuts[i])))/1j for i in range(m))
            if abs(z)<1e-13: break
            try: d=np.linalg.solve(A,[-z.real,-z.imag])
            except Exception: break
            cuts[1]+=np.clip(d[0],-.2,.2); cuts[2]+=np.clip(d[1],-.2,.2)
        if abs(z)<1e-12 and (np.diff(cuts)>1e-3).all(): break
    r=np.zeros(M//2)
    for i in range(m): r+=2*((i+1)%2)*np.clip((np.minimum(th[:M//2]+dt,cuts[i+1])-np.maximum(th[:M//2],cuts[i]))/dt,0,1)
    rho=np.concatenate([r,2-r]); tau=rng.choice([0,0,.2,.5]); rho=(1-tau)*rho+tau
    T=np.stack([-np.sin(th+dt/2),np.cos(th+dt/2)],1); p=np.cumsum(rho[:,None]*T*dt,0); p=np.concatenate([[p[-1]*0],p[:-1]]); return p,rho,m,tau
def circumcentre(p):
    c=p.mean(0)
    for k in range(20000): q=p[((p-c)**2).sum(1).argmax()]; c=c+(q-c)/(k+2)
    return c
al,be=14/25,7/25; worst=-9
for t in range(60):
    p,rho,m,tau=body(); p=p-circumcentre(p); h=(p*U).sum(1); S=al*U+be*p; E=abs(h-1)<=.01
    d=np.array([np.sqrt(((p-s)**2).sum(1)).max() for s in S[E][::max(1,E.sum()//150)]]); worst=max(worst,d.max())
    assert abs(h+np.roll(h,M//2)-2).max()<2e-3
print('60 random bodies: largest F_K(S(u)) over |h(u)-1|<=0.01: %.4f (must be < 2)'%worst)
