"""Numerical check (not part of the proof) of the Claim in Lemma 5: for z1 with dist(z1,star) >= 1.3 the open sector with
apex a=z1-0.15n, axis n, opening 120 degrees is disjoint from the 1.15-neighbourhood of the star (rays from 0)."""
import numpy as np
rng=np.random.default_rng(1)
def dstar(z,rays):
    d=np.full(np.shape(z),np.inf)
    for t in rays:
        w=z*np.exp(-1j*t); d=np.minimum(d,np.where(w.real>0,abs(w.imag),abs(w)))
    return d
stars={'Y':[np.pi,np.pi/3,-np.pi/3],'bend':[np.pi,np.pi/6],'end':[np.pi]}
for name,rays in stars.items():
    worst=np.inf; n=0; R=sorted(np.mod(rays,2*np.pi))
    while n<4000:
        z1=rng.choice([2,4,20,300])*(rng.normal()+1j*rng.normal())
        if dstar(z1,rays)<1.3: continue
        if n%2: # push z1 to distance exactly 1.3 (most critical) by scaling
            z1=z1*1.3/dstar(z1,rays)
            if abs(dstar(z1,rays)-1.3)>1e-9: continue
        n+=1; ph=np.mod(np.angle(z1),2*np.pi)
        if len(R)==1: gaps=[(R[0],R[0]+2*np.pi)]
        else: gaps=[(R[i],R[(i+1)%len(R)]+(2*np.pi if i==len(R)-1 else 0)) for i in range(len(R))]
        lo,hi=[g for g in gaps if g[0]<=ph<=g[1] or g[0]<=ph+2*np.pi<=g[1]][0]
        if hi-lo<=np.pi: nn=np.exp(1j*(lo+hi)/2)            # convex sector: bisector
        else:                                              # nearest point of the convex set on the other side
            c=[]
            for t in rays:
                w=z1*np.exp(-1j*t); c.append(max(w.real,0)*np.exp(1j*t))
            t1=min(c,key=lambda q:abs(z1-q)); nn=(z1-t1)/abs(z1-t1)
        a=z1-.15*nn; r=np.concatenate([[1e-9],np.geomspace(1e-3,5e3,120)]); th=np.linspace(-np.pi/3,np.pi/3,61)
        worst=min(worst,dstar(a+nn*np.outer(r,np.exp(1j*th)),rays).min())
    print(f"{name:5s} minimum of dist(sector, star) over {n} points z1: {worst:.9f}  (must be >= 1.15)"); assert worst>=1.15-1e-7
